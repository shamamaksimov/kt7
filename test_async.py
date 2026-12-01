import asyncio
import pytest
import aiohttp
import aiosqlite

# 1. Тест на успешное разрешение Promise

async def get_success_value():
    return "success"

@pytest.mark.asyncio
async def test_promise_resolves():
    # Вызываем функцию и ждем результата
    result = await get_success_value()
    # Проверяем, что результат совпадает с ожидаемым
    assert result == "success"

# 2. Тест на отклонение Promise с исключением

async def get_failed_value():
    raise ValueError("Ожидаемая ошибка")

@pytest.mark.asyncio
async def test_promise_rejects():
    # Используем pytest.raises для проверки того, что вызовет ошибку
    with pytest.raises(ValueError, match="Ожидаемая ошибка"):
        await get_failed_value()

# 3. Тест HTTP-запроса (aiohttp)

@pytest.mark.asyncio
async def test_http_request():
    # Используем публичный API для теста (JSONPlaceholder)
    url = "https://jsonplaceholder.typicode.com/todos/1"
    
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            # Проверяем, что статус ответа 200 (OK)
            assert response.status == 200
            # Получаем JSON и проверяем ключи
            data = await response.json()
            assert "id" in data
            assert data["id"] == 1


# 4. Тест работы с БД (aiosqlite)

@pytest.mark.asyncio
async def test_database_insert():
    # Создаем подключение к базе данных в памяти (она удалится после теста)
    async with aiosqlite.connect(":memory:") as db:
        # Создаем таблицу
        await db.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
        await db.commit()

        # Добавляем запись
        await db.execute("INSERT INTO users (name) VALUES (?)", ("Alice",))
        await db.commit()

        # Проверяем, что запись добавилась
        async with db.execute("SELECT name FROM users WHERE id = 1") as cursor:
            row = await cursor.fetchone()
            assert row[0] == "Alice"


# 5. Тест запуска в отдельном потоке (asyncio.to_thread)

def blocking_function(x):
    # Имитация тяжелой синхронной работы
    return x * 2

@pytest.mark.asyncio
async def test_run_in_thread():
    # Запускаем синхронную функцию в отдельном потоке
    result = await asyncio.to_thread(blocking_function, 10)
    
    # Проверяем результат
    assert result == 20
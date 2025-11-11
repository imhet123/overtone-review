import os
from motor.motor_asyncio import AsyncIOMotorClient

# Получение переменных окружения, необходимых для подключения
# Render будет использовать MONGO_URI, который вы установите в настройках сервиса
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "music_db_local")

# Инициализация клиента и базы данных
client = None
db = None

def get_mongo_client():
    """Возвращает асинхронный клиент MongoDB."""
    return client

def get_database():
    """Возвращает базу данных."""
    return db

async def connect_to_mongo():
    """Устанавливает соединение с MongoDB Atlas."""
    global client, db
    print("Подключение к MongoDB...")
    
    # Использование AsyncIOMotorClient для асинхронной работы
    try:
        # Убедитесь, что строка URI передается правильно.
        # Motor автоматически включает SSL/TLS, если в URI указано "mongodb+srv"
        client = AsyncIOMotorClient(MONGO_URI)
        client.get_io_loop() # Обеспечение работы в асинхронном контексте

        # Выбор базы данных по имени из переменной окружения
        db = client[DB_NAME]
        
        # Проверка соединения путем выполнения простой команды (опционально, но полезно)
        await client.admin.command('ping')
        print("Успешное подключение к MongoDB!")
    except Exception as e:
        print(f"Ошибка подключения к MongoDB: {e}")
        # В реальном приложении здесь стоит добавить обработку ошибок или выход
        # (в данном случае мы позволим приложению запуститься, но health check упадет)
        raise

async def close_mongo_connection():
    """Закрывает соединение с MongoDB."""
    global client
    if client:
        print("Закрытие соединения с MongoDB.")
        client.close()
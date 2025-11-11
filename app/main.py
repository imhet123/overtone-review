import os
from fastapi import FastAPI, Depends, HTTPException, status
from motor.motor_asyncio import AsyncIOMotorClient

# Импорт функций для управления соединением с базой данных
from .db import connect_to_mongo, close_mongo_connection, get_mongo_client, get_database

# Импорт маршрутов для ваших CRUD-операций (вам нужно будет добавить это!)
# from .routers import music

# Инициализация FastAPI приложения
app = FastAPI(
    title="Music Service Microservice",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# === Хуки жизненного цикла приложения ===

@app.on_event("startup")
async def startup_db_client():
    """Подключение к базе данных при старте приложения."""
    await connect_to_mongo()

@app.on_event("shutdown")
async def shutdown_db_client():
    """Закрытие соединения при остановке приложения."""
    await close_mongo_connection()

# === Эндпоинты Health Check ===

@app.get("/health/db", tags=["Health"], summary="Проверка соединения с MongoDB Atlas")
async def check_db_health(db_client: AsyncIOMotorClient = Depends(get_mongo_client)):
    """
    Проверяет, активно ли соединение с MongoDB Atlas, выполняя простую команду.
    Требование задания: работающий "/health/db", возвращающий корректный ответ.
    """
    if db_client is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="MongoDB Client is not initialized"
        )
        
    try:
        # Пытаемся выполнить простую команду 'ping' на административной базе данных
        # Это не требует доступа к вашим коллекциям, но проверяет живое соединение.
        ping_result = await db_client.admin.command('ping')
        
        if ping_result.get('ok') == 1:
            return {
                "status": "ok",
                "database": "MongoDB Atlas",
                "message": "Connection successful",
                "ping_result": ping_result
            }
        else:
            raise Exception("Ping command did not return status 'ok'")

    except Exception as e:
        print(f"Health check failed: {e}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Database connection failed: {e.__class__.__name__}"
        )

# === Добавление маршрутов CRUD ===

# Здесь вы должны добавить ваши маршруты (эндпоинты) для CRUD операций
# app.include_router(music.router, prefix="/api/v1/music", tags=["Music"])

@app.get("/", tags=["Root"])
async def read_root():
    """Базовый эндпоинт для проверки, что FastAPI запущен."""
    return {"message": "Welcome to the Music Service API. Check /docs for endpoints."}
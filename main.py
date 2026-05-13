"""FastAPI приложение для проверки URL"""
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
import logging

# Импорт чекера
from checker import checker

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Создание приложения
app = FastAPI(title="URL Security Checker", description="Проверка ссылок на вредоносность и подлинность")

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Настройка шаблонов
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Главная страница"""
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/check", response_class=JSONResponse)
async def check_url(url: str = Form(...)):
    """API endpoint для проверки URL"""
    try:
        logger.info(f"Проверка URL: {url}")
        result = await checker.check_url(url)
        return {"success": True, "result": result}
    except Exception as e:
        logger.error(f"Ошибка при проверке: {e}")
        return {"success": False, "error": str(e)}


@app.get("/api/check")
async def api_check(url: str):
    """REST API endpoint для проверки URL"""
    try:
        result = await checker.check_url(url)
        return {"success": True, "result": result}
    except Exception as e:
        return {"success": False, "error": str(e)}


@app.get("/health")
async def health_check():
    """Проверка работоспособности"""
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
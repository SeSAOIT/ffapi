import asyncio
from app import app, startup

# Инициализация при запуске
@app.before_first_request
def initialize():
    asyncio.run(startup())

# Экспорт для Vercel
app.debug = False
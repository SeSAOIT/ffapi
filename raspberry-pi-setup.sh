#!/bin/bash

# Обновление системы
echo "🔄 Обновление системы..."
sudo apt update && sudo apt upgrade -y

# Установка необходимых пакетов
echo "📦 Установка пакетов..."
sudo apt install -y python3 python3-pip python3-venv git curl wget

# Создание директории
echo "📁 Создание директории..."
mkdir -p ~/ff-api-bot
cd ~/ff-api-bot

# Клонирование проекта
echo "📥 Клонирование проекта..."
git clone https://github.com/ваш-username/ff-api-bot.git .

# Создание виртуального окружения
echo "🐍 Создание виртуального окружения..."
python3 -m venv venv
source venv/bin/activate

# Установка зависимостей
echo "📦 Установка зависимостей..."
pip install -r requirements.txt

# Создание systemd сервиса
echo "⚙️ Создание systemd сервиса..."
sudo tee /etc/systemd/system/ff-api-bot.service > /dev/null << 'EOF'
[Unit]
Description=Free Fire API Bot
After=network.target

[Service]
Type=exec
User=pi
WorkingDirectory=/home/pi/ff-api-bot
Environment=PATH=/home/pi/ff-api-bot/venv/bin
ExecStart=/home/pi/ff-api-bot/venv/bin/gunicorn --bind 0.0.0.0:8000 --workers 1 wsgi:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
EOF

# Включение и запуск сервиса
echo "🚀 Запуск сервиса..."
sudo systemctl daemon-reload
sudo systemctl enable ff-api-bot
sudo systemctl start ff-api-bot

# Настройка автозапуска
echo "📋 Настройка автозапуска..."
sudo systemctl enable ff-api-bot

echo "🎉 Настройка завершена!"
echo "🌐 Приложение доступно на: http://raspberry-pi-ip:8000"
echo "📊 Статус: sudo systemctl status ff-api-bot"
echo "📝 Логи: sudo journalctl -u ff-api-bot -f"

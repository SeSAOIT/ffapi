#!/bin/bash

# Обновление системы
echo "🔄 Обновление системы..."
apt update && apt upgrade -y

# Установка необходимых пакетов
echo "📦 Установка пакетов..."
apt install -y python3 python3-pip python3-venv nginx git curl wget

# Создание пользователя для приложения
echo "👤 Создание пользователя..."
useradd -m -s /bin/bash ffapi
usermod -aG sudo ffapi

# Создание директории для приложения
echo "📁 Создание директории..."
mkdir -p /opt/ff-api-bot
chown ffapi:ffapi /opt/ff-api-bot

# Переключение на пользователя приложения
su - ffapi << 'EOF'
cd /opt/ff-api-bot

# Клонирование репозитория (замените на ваш URL)
git clone https://github.com/ваш-username/ff-api-bot.git .

# Создание виртуального окружения
python3 -m venv venv
source venv/bin/activate

# Установка зависимостей
pip install -r requirements.txt

# Создание systemd сервиса
sudo tee /etc/systemd/system/ff-api-bot.service > /dev/null << 'SERVICEEOF'
[Unit]
Description=Free Fire API Bot
After=network.target

[Service]
Type=exec
User=ffapi
WorkingDirectory=/opt/ff-api-bot
Environment=PATH=/opt/ff-api-bot/venv/bin
ExecStart=/opt/ff-api-bot/venv/bin/gunicorn --bind 127.0.0.1:8000 --workers 2 wsgi:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
SERVICEEOF

# Включение и запуск сервиса
sudo systemctl daemon-reload
sudo systemctl enable ff-api-bot
sudo systemctl start ff-api-bot

echo "✅ Сервис запущен!"
EOF

# Настройка Nginx
echo "🌐 Настройка Nginx..."
cat > /etc/nginx/sites-available/ff-api-bot << 'NGINXEOF'
server {
    listen 80;
    server_name ваш-домен.com;  # Замените на ваш домен

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
NGINXEOF

# Активация сайта
ln -s /etc/nginx/sites-available/ff-api-bot /etc/nginx/sites-enabled/
rm /etc/nginx/sites-enabled/default
nginx -t && systemctl reload nginx

# Настройка firewall
echo "🔥 Настройка firewall..."
ufw allow ssh
ufw allow 'Nginx Full'
ufw --force enable

echo "🎉 Настройка завершена!"
echo "📊 Проверьте статус: systemctl status ff-api-bot"
echo "🌐 Сайт будет доступен на: http://ваш-домен.com"

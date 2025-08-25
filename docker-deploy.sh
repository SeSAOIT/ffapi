#!/bin/bash

# Обновление системы
echo "🔄 Обновление системы..."
apt update && apt upgrade -y

# Установка Docker
echo "🐳 Установка Docker..."
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh
usermod -aG docker $USER

# Установка Docker Compose
echo "📦 Установка Docker Compose..."
curl -L "https://github.com/docker/compose/releases/download/v2.20.0/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
chmod +x /usr/local/bin/docker-compose

# Создание директории
mkdir -p /opt/ff-api-bot
cd /opt/ff-api-bot

# Клонирование проекта
git clone https://github.com/ваш-username/ff-api-bot.git .

# Создание docker-compose.prod.yml
cat > docker-compose.prod.yml << 'EOF'
version: '3.8'

services:
  ff-api-bot:
    build: .
    ports:
      - "8000:8000"
    environment:
      - FLASK_ENV=production
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/player-info?uid=123456789&region=IND"]
      interval: 30s
      timeout: 10s
      retries: 3
    volumes:
      - ./logs:/app/logs

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - ff-api-bot
    restart: unless-stopped
EOF

# Создание конфигурации Nginx
cat > nginx.conf << 'EOF'
events {
    worker_connections 1024;
}

http {
    upstream ff_api {
        server ff-api-bot:8000;
    }

    server {
        listen 80;
        server_name ваш-домен.com;

        location / {
            proxy_pass http://ff_api;
            proxy_set_header Host $host;
            proxy_set_header X-Real-IP $remote_addr;
            proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
            proxy_set_header X-Forwarded-Proto $scheme;
        }
    }
}
EOF

# Запуск приложения
echo "🚀 Запуск приложения..."
docker-compose -f docker-compose.prod.yml up -d

# Настройка автозапуска
echo "📋 Настройка автозапуска..."
systemctl enable docker

echo "🎉 Деплой завершен!"
echo "🌐 Приложение доступно на: http://ваш-ip-адрес"
echo "📊 Статус: docker-compose -f docker-compose.prod.yml ps"

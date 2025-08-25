# 🖥️ Команды управления сервером

## 📊 **Проверка статуса**

### Systemd (стандартный способ)
```bash
# Статус сервиса
sudo systemctl status ff-api-bot

# Запуск сервиса
sudo systemctl start ff-api-bot

# Остановка сервиса
sudo systemctl stop ff-api-bot

# Перезапуск сервиса
sudo systemctl restart ff-api-bot

# Включение автозапуска
sudo systemctl enable ff-api-bot

# Отключение автозапуска
sudo systemctl disable ff-api-bot
```

### Docker
```bash
# Статус контейнеров
docker-compose -f docker-compose.prod.yml ps

# Запуск
docker-compose -f docker-compose.prod.yml up -d

# Остановка
docker-compose -f docker-compose.prod.yml down

# Перезапуск
docker-compose -f docker-compose.prod.yml restart

# Обновление и перезапуск
docker-compose -f docker-compose.prod.yml pull
docker-compose -f docker-compose.prod.yml up -d
```

## 📝 **Просмотр логов**

### Systemd
```bash
# Логи в реальном времени
sudo journalctl -u ff-api-bot -f

# Последние 100 строк
sudo journalctl -u ff-api-bot -n 100

# Логи за последний час
sudo journalctl -u ff-api-bot --since "1 hour ago"
```

### Docker
```bash
# Логи приложения
docker-compose -f docker-compose.prod.yml logs ff-api-bot

# Логи в реальном времени
docker-compose -f docker-compose.prod.yml logs -f ff-api-bot

# Логи Nginx
docker-compose -f docker-compose.prod.yml logs nginx
```

## 🔄 **Обновление приложения**

### Systemd
```bash
# Переход в директорию
cd /opt/ff-api-bot

# Остановка сервиса
sudo systemctl stop ff-api-bot

# Обновление кода
git pull origin main

# Активация виртуального окружения
source venv/bin/activate

# Обновление зависимостей
pip install -r requirements.txt

# Запуск сервиса
sudo systemctl start ff-api-bot
```

### Docker
```bash
# Обновление кода
git pull origin main

# Пересборка и перезапуск
docker-compose -f docker-compose.prod.yml down
docker-compose -f docker-compose.prod.yml build --no-cache
docker-compose -f docker-compose.prod.yml up -d
```

## 🔧 **Настройка Nginx**

```bash
# Проверка конфигурации
sudo nginx -t

# Перезагрузка Nginx
sudo systemctl reload nginx

# Перезапуск Nginx
sudo systemctl restart nginx

# Статус Nginx
sudo systemctl status nginx
```

## 🔒 **SSL сертификат (Let's Encrypt)**

```bash
# Установка Certbot
sudo apt install certbot python3-certbot-nginx

# Получение сертификата
sudo certbot --nginx -d ваш-домен.com

# Автоматическое обновление
sudo crontab -e
# Добавить: 0 12 * * * /usr/bin/certbot renew --quiet
```

## 📈 **Мониторинг**

```bash
# Использование CPU и памяти
htop

# Дисковое пространство
df -h

# Сетевые соединения
netstat -tulpn

# Процессы Python
ps aux | grep python
```

## 🚨 **Устранение неполадок**

```bash
# Проверка портов
sudo netstat -tulpn | grep :8000

# Проверка firewall
sudo ufw status

# Проверка логов системы
sudo dmesg | tail

# Проверка доступности API
curl http://localhost:8000/player-info?uid=123456789&region=IND
```

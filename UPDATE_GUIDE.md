# 🔄 Руководство по обновлению Free Fire API Bot

## 🎯 **Ключевые компоненты для обновления**

### **1. Версия релиза (RELEASEVERSION)**
```python
RELEASEVERSION = "OB48"  # Текущая версия
```

**Что это:** Версия обновления Free Fire (OB = Official Build)  
**Когда обновлять:** При каждом крупном обновлении игры  
**Где найти:** В официальных анонсах Free Fire или в игре

### **2. Ключи шифрования**
```python
MAIN_KEY = base64.b64decode('WWcmdGMlREV1aDYlWmNeOA==')
MAIN_IV = base64.b64decode('Nm95WkRyMjJFM3ljaGpNJQ==')
```

**Что это:** AES ключи для шифрования запросов  
**Когда обновлять:** При изменении протокола безопасности  
**Где найти:** Анализ обновленного клиента игры

### **3. User-Agent**
```python
USERAGENT = "Dalvik/2.1.0 (Linux; U; Android 13; CPH2095 Build/RKQ1.211119.001)"
```

**Что это:** Имитация Android устройства  
**Когда обновлять:** При изменении требований сервера  
**Где найти:** В сетевых запросах обновленного клиента

### **4. Protocol Buffer схемы**
```
proto/
├── FreeFire_pb2.py
├── main_pb2.py
└── AccountPersonalShow_pb2.py
```

**Что это:** Схемы данных для сериализации  
**Когда обновлять:** При изменении структуры данных  
**Где найти:** В обновленном APK файле игры

### **5. Учетные данные по регионам**
```python
def get_account_credentials(region: str) -> str:
    if r == "IND":
        return "uid=3128851125&password=..."
    elif r in {"BR", "US", "SAC", "NA"}:
        return "uid=3301387397&password=..."
    else:
        return "uid=3301239795&password=..."
```

**Что это:** Тестовые аккаунты для каждого региона  
**Когда обновлять:** При блокировке старых аккаунтов  
**Где найти:** Создание новых тестовых аккаунтов

## 🔍 **Как определить необходимость обновления**

### **Признаки устаревшей версии:**

1. **Ошибки аутентификации:**
   ```
   {"error": "Invalid UID or Region"}
   {"error": "Authentication failed"}
   ```

2. **Изменение структуры ответов:**
   ```json
   // Старый формат
   {"player": {"name": "Player1"}}
   
   // Новый формат  
   {"playerInfo": {"nickname": "Player1"}}
   ```

3. **Ошибки Protocol Buffer:**
   ```
   ParseError: Message type mismatch
   ```

4. **Блокировка по версии:**
   ```
   {"error": "Update required"}
   ```

## 📋 **Пошаговый процесс обновления**

### **Шаг 1: Мониторинг обновлений**
```bash
# Проверка статуса API
curl "http://your-api.com/player-info?uid=123456789&region=IND"

# Мониторинг логов
sudo journalctl -u ff-api-bot -f
```

### **Шаг 2: Получение новой версии**
```bash
# Скачивание обновленного APK
wget https://ff.garena.com/download/latest

# Извлечение файлов
unzip FreeFire.apk
```

### **Шаг 3: Анализ изменений**
```bash
# Извлечение Protocol Buffer схем
protoc --python_out=. *.proto

# Анализ сетевых запросов
# Использовать инструменты типа Fiddler или Wireshark
```

### **Шаг 4: Обновление кода**
```python
# Обновление версии
RELEASEVERSION = "OB49"  # Новая версия

# Обновление ключей (если изменились)
MAIN_KEY = base64.b64decode('новый_ключ')
MAIN_IV = base64.b64decode('новый_iv')

# Обновление User-Agent (если нужно)
USERAGENT = "новый_user_agent"
```

### **Шаг 5: Тестирование**
```bash
# Локальное тестирование
python app.py

# Тест API
curl "http://localhost:5000/player-info?uid=123456789&region=IND"

# Проверка всех регионов
for region in IND BR US SAC NA SG RU ID TW VN TH ME PK CIS BD EUROPE; do
    curl "http://localhost:5000/player-info?uid=123456789&region=$region"
done
```

### **Шаг 6: Деплой обновления**
```bash
# Остановка сервиса
sudo systemctl stop ff-api-bot

# Обновление кода
cd /opt/ff-api-bot
git pull origin main

# Обновление зависимостей
source venv/bin/activate
pip install -r requirements.txt

# Запуск сервиса
sudo systemctl start ff-api-bot

# Проверка статуса
sudo systemctl status ff-api-bot
```

## 🛠️ **Инструменты для анализа**

### **1. Анализ APK**
```bash
# Извлечение APK
apktool d FreeFire.apk

# Поиск Protocol Buffer файлов
find . -name "*.proto"

# Поиск ключей шифрования
grep -r "base64" .
```

### **2. Сетевой анализ**
```bash
# Fiddler для Windows
# Wireshark для Linux
# Charles Proxy для macOS

# Анализ HTTPS трафика
# Настройка SSL прокси
```

### **3. Дизассемблирование**
```bash
# IDA Pro
# Ghidra
# Radare2

# Поиск строк и констант
# Анализ алгоритмов шифрования
```

## 📊 **Мониторинг и алерты**

### **Автоматический мониторинг**
```python
# Добавить в app.py
def health_check():
    try:
        # Тест API для каждого региона
        for region in SUPPORTED_REGIONS:
            result = asyncio.run(GetAccountInformation("123456789", "7", region, "/GetPlayerPersonalShow"))
            if "error" in result:
                send_alert(f"API error in region {region}: {result}")
    except Exception as e:
        send_alert(f"Critical API error: {e}")

# Запуск каждые 6 часов
schedule.every(6).hours.do(health_check)
```

### **Логирование изменений**
```python
import logging

logging.basicConfig(
    filename='ff_api_updates.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_api_changes(old_version, new_version, changes):
    logging.info(f"API updated from {old_version} to {new_version}")
    logging.info(f"Changes: {changes}")
```

## 🚨 **Критические моменты**

### **1. Время обновления**
- **Лучшее время:** Через 24-48 часов после релиза
- **Избегать:** Первые часы после обновления (нестабильность)

### **2. Резервное копирование**
```bash
# Создание бэкапа
cp -r /opt/ff-api-bot /opt/ff-api-bot-backup-$(date +%Y%m%d)

# Откат при проблемах
sudo systemctl stop ff-api-bot
cp -r /opt/ff-api-bot-backup-20231201 /opt/ff-api-bot
sudo systemctl start ff-api-bot
```

### **3. Постепенное развертывание**
```bash
# Тестирование на подмножестве регионов
SUPPORTED_REGIONS = {"IND", "BR"}  # Только 2 региона для теста

# После успешного тестирования
SUPPORTED_REGIONS = {"IND", "BR", "US", "SAC", "NA", "SG", "RU", "ID", "TW", "VN", "TH", "ME", "PK", "CIS", "BD", "EUROPE"}
```

## 📈 **Метрики успешности**

### **KPI для мониторинга:**
- **Успешность запросов:** >95%
- **Время ответа:** <2 секунды
- **Доступность:** >99.9%
- **Ошибки аутентификации:** <1%

### **Автоматические отчеты:**
```python
def generate_health_report():
    report = {
        "timestamp": time.time(),
        "success_rate": calculate_success_rate(),
        "avg_response_time": calculate_avg_response_time(),
        "errors": get_recent_errors(),
        "regions_status": check_all_regions()
    }
    return report
```

## 🔗 **Полезные ресурсы**

- **Официальные анонсы:** [Free Fire Official](https://ff.garena.com)
- **APK файлы:** [APKMirror](https://apkmirror.com)
- **Protocol Buffer:** [Google Protocol Buffers](https://developers.google.com/protocol-buffers)
- **Сетевой анализ:** [Fiddler](https://www.telerik.com/fiddler)

## ⚠️ **Важные предупреждения**

1. **Правовые аспекты:** Убедитесь в соответствии местному законодательству
2. **Условия использования:** Проверьте ToS Free Fire
3. **Этичность:** Используйте только для легитимных целей
4. **Безопасность:** Не передавайте ключи третьим лицам

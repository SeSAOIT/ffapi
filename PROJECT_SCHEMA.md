# 🏗️ Схема проекта Free Fire API Bot (RU/CIS)

## 📋 Общая архитектура

```
┌─────────────────────────────────────────────────────────────────┐
│                        Free Fire API Bot                        │
├─────────────────────────────────────────────────────────────────┤
│  🌐 Vercel Serverless Environment                              │
│  ├── index.py (Entry Point)                                    │
│  ├── app.py (Main Application)                                 │
│  ├── proto/ (Protocol Buffers)                                 │
│  └── vercel.json (Configuration)                               │
└─────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Free Fire Official Servers                   │
│  ├── ffmconnect.live.gop.garenanow.com (Auth)                  │
│  ├── loginbp.ggblueshark.com (Login)                           │
│  └── [Regional Servers] (Player Data)                          │
└─────────────────────────────────────────────────────────────────┘
```

## 📁 Структура файлов

```
xp-info/
├── 📄 app.py                    # Основное приложение Flask
├── 📄 index.py                  # Точка входа для Vercel
├── 📄 requirements.txt          # Python зависимости
├── 📄 vercel.json              # Конфигурация Vercel
├── 📄 README.md                # Документация проекта
├── 📄 API_DATA_ANALYSIS.md     # Анализ данных API
└── 📁 proto/                   # Protocol Buffer файлы
    ├── 📄 __init__.py
    ├── 📄 FreeFire_pb2.py      # Логин/аутентификация
    ├── 📄 main_pb2.py          # Основные запросы
    └── 📄 AccountPersonalShow_pb2.py  # Данные профиля
```

## 🔧 Детальная схема компонентов

### 1. 🚀 Точка входа (index.py)

```python
# index.py - Адаптер для Vercel Serverless
import asyncio
from app import app, startup

@app.before_first_request
def initialize():
    asyncio.run(startup())  # Инициализация при первом запросе

app.debug = False  # Отключение debug для production
```

**Назначение:**
- Адаптирует Flask приложение для Vercel serverless
- Инициализирует токены при первом запросе
- Отключает debug режим для production

### 2. 🏗️ Основное приложение (app.py)

#### 2.1 Конфигурация и настройки
```python
# === Settings ===
MAIN_KEY = base64.b64decode('WWcmdGMlREV1aDYlWmNeOA==')      # Ключ шифрования
MAIN_IV = base64.b64decode('Nm95WkRyMjJFM3ljaGpNJQ==')       # Вектор инициализации
RELEASEVERSION = "OB48"                                       # Версия Free Fire
USERAGENT = "Dalvik/2.1.0..."                                # User-Agent для запросов
SUPPORTED_REGIONS = {"RU", "CIS"}                            # Поддерживаемые регионы
```

#### 2.2 Инициализация Flask
```python
# === Flask App Setup ===
app = Flask(__name__)
CORS(app)                                    # Cross-Origin Resource Sharing
cache = TTLCache(maxsize=100, ttl=300)      # Кэш на 5 минут
cached_tokens = defaultdict(dict)           # Кэш токенов по регионам
```

### 3. 🔐 Система аутентификации

#### 3.1 Получение учетных данных
```python
def get_account_credentials(region: str) -> str:
    # Возвращает учетные данные для RU/CIS регионов
    return "uid=3301239795&password=DD40EE772FCBD61409BB15033E3DE1B1C54EDA83B75DF0CDD24C34C7C8798475"
```

#### 3.2 Процесс аутентификации
```
1. Получение access_token
   └── POST https://ffmconnect.live.gop.garenanow.com/oauth/guest/token/grant
       ├── account credentials
       ├── client_secret
       └── client_id

2. Создание JWT токена
   └── POST https://loginbp.ggblueshark.com/MajorLogin
       ├── Зашифрованный protobuf с login данными
       ├── User-Agent
       └── Headers (Unity Version, GA, Release Version)

3. Кэширование токена
   └── Сохранение в cached_tokens[region]
       ├── token (Bearer ...)
       ├── region (lockRegion)
       ├── server_url
       └── expires_at (7 часов)
```

### 4. 🔒 Система шифрования

#### 4.1 AES-CBC шифрование
```python
def aes_cbc_encrypt(key: bytes, iv: bytes, plaintext: bytes) -> bytes:
    aes = AES.new(key, AES.MODE_CBC, iv)
    return aes.encrypt(pad(plaintext))  # Автоматическое дополнение
```

#### 4.2 Процесс шифрования данных
```
1. Сериализация данных в protobuf
2. Дополнение до размера блока AES (padding)
3. Шифрование AES-CBC с ключом и IV
4. Отправка зашифрованных данных на сервер
```

### 5. 📡 API Endpoints

#### 5.1 Получение информации об игроке
```
GET /player-info?uid=123456789&region=RU

Процесс:
1. Валидация параметров (uid, region)
2. Проверка поддержки региона
3. Получение токена для региона
4. Создание protobuf запроса
5. Шифрование данных
6. Отправка на региональный сервер
7. Расшифровка ответа
8. Десериализация в JSON
9. Кэширование результата
10. Возврат данных клиенту
```

#### 5.2 Обновление токенов
```
GET/POST /refresh

Процесс:
1. Инициализация токенов для всех регионов (RU, CIS)
2. Параллельное создание JWT токенов
3. Сохранение в кэш
4. Возврат статуса обновления
```

### 6. 🗄️ Система кэширования

#### 6.1 Кэш API ответов
```python
cache = TTLCache(maxsize=100, ttl=300)  # 100 записей, 5 минут
```

#### 6.2 Кэш токенов
```python
cached_tokens = defaultdict(dict)
# Структура:
{
    'RU': {
        'token': 'Bearer ...',
        'region': 'RU',
        'server_url': 'https://...',
        'expires_at': 1640995200
    },
    'CIS': { ... }
}
```

### 7. 📊 Protocol Buffers

#### 7.1 Структура protobuf файлов
```
proto/
├── FreeFire_pb2.py              # Аутентификация
│   ├── LoginReq                 # Запрос на вход
│   └── LoginRes                 # Ответ на вход
├── main_pb2.py                  # Основные запросы
│   └── GetPlayerPersonalShow    # Запрос данных игрока
└── AccountPersonalShow_pb2.py   # Данные профиля
    └── AccountPersonalShowInfo  # Полная информация профиля
```

#### 7.2 Процесс работы с protobuf
```
1. JSON → Protobuf (сериализация)
   json_format.ParseDict(json_data, proto_message)

2. Protobuf → Bytes (сериализация)
   proto_message.SerializeToString()

3. Bytes → Protobuf (десериализация)
   message.ParseFromString(encoded_data)

4. Protobuf → JSON (десериализация)
   json_format.MessageToJson(message)
```

### 8. 🌐 Vercel конфигурация

#### 8.1 vercel.json
```json
{
    "version": 2,
    "builds": [
        {
            "src": "index.py",
            "use": "@vercel/python",
            "config": {
                "runtime": "python3.9",
                "maxLambdaSize": "15mb"
            }
        }
    ],
    "routes": [
        {
            "src": "/player-info",
            "dest": "index.py"
        },
        {
            "src": "/refresh",
            "dest": "index.py"
        }
    ],
    "functions": {
        "index.py": {
            "maxDuration": 30
        }
    }
}
```

## 🔄 Поток данных

### 1. Запрос информации об игроке
```
Клиент → Vercel → Flask App → Free Fire Servers → Response → Client
   │        │         │              │              │         │
   │        │         │              │              │         └── JSON Response
   │        │         │              │              └── Decrypt & Parse
   │        │         │              └── Encrypted Request
   │        │         └── Validate & Cache Check
   │        └── Route to index.py
   └── GET /player-info?uid=123&region=RU
```

### 2. Инициализация токенов
```
Startup → Initialize Tokens → Parallel JWT Creation → Cache Storage
   │              │                    │                    │
   │              │                    │                    └── cached_tokens[region]
   │              │                    └── create_jwt(region)
   │              └── for region in SUPPORTED_REGIONS
   └── asyncio.run(startup())
```

## ⚡ Оптимизации

### 1. Кэширование
- **API ответы**: 5 минут TTL
- **Токены**: 7 часов TTL
- **Региональные серверы**: Кэшируются в токенах

### 2. Параллельная обработка
- Инициализация токенов для всех регионов одновременно
- Асинхронные HTTP запросы

### 3. Serverless оптимизации
- Отключение периодического обновления токенов
- Инициализация при первом запросе
- Ограничение времени выполнения (30 секунд)

## 🛡️ Безопасность

### 1. Шифрование
- AES-CBC для всех запросов к Free Fire
- Безопасные ключи и векторы инициализации

### 2. Валидация
- Проверка поддерживаемых регионов
- Валидация обязательных параметров
- Обработка ошибок и исключений

### 3. Rate Limiting
- Кэширование предотвращает повторные запросы
- TTL ограничивает время жизни данных

## 📈 Мониторинг и логирование

### 1. Обработка ошибок
```python
try:
    # API call
    return_data = asyncio.run(GetAccountInformation(uid, "7", region, "/GetPlayerPersonalShow"))
except Exception as e:
    return jsonify({"error": "Invalid UID or Region. Please check and try again."}), 500
```

### 2. Валидация входных данных
```python
if not uid:
    return jsonify({"error": "Please provide UID."}), 400
if not region:
    return jsonify({"error": "Please provide REGION."}), 400
```

## 🎯 Ключевые особенности архитектуры

1. **Serverless-first**: Оптимизировано для Vercel
2. **Асинхронность**: Использует asyncio для эффективности
3. **Кэширование**: Многоуровневое кэширование
4. **Безопасность**: Шифрование и валидация
5. **Масштабируемость**: Поддержка множественных регионов
6. **Производительность**: Protocol Buffers и оптимизации
7. **Надежность**: Обработка ошибок и fallback механизмы

Эта архитектура обеспечивает высокую производительность, безопасность и масштабируемость API для получения информации об игроках Free Fire в регионах RU и CIS.

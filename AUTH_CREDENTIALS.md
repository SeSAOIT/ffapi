# 🔐 Учетные данные для авторизации Free Fire API

## 🎯 **Аккаунты для авторизации**

В проекте используется **один общий аккаунт** для регионов RU и CIS:

### 📋 **Основной аккаунт (RU/CIS)**
```python
def get_account_credentials(region: str) -> str:
    # Для RU и CIS регионов используется общий аккаунт
    return "uid=3611296902&password=1132C938F3FC7E842B252699A3EE54A178F4F9F748001166E64316C8931D4DFB"
```

**Данные аккаунта:**
- **UID**: `3611296902`
- **Password**: `1132C938F3FC7E842B252699A3EE54A178F4F9F748001166E64316C8931D4DFB`
- **Регионы**: RU, CIS

## 🔄 **Процесс авторизации**

### 1. Получение access_token
```
POST https://ffmconnect.live.gop.garenanow.com/oauth/guest/token/grant

Payload:
uid=3611296902&password=1132C938F3FC7E842B252699A3EE54A178F4F9F748001166E64316C8931D4DFB&response_type=token&client_type=2&client_secret=2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3&client_id=100067

Headers:
User-Agent: Dalvik/2.1.0 (Linux; U; Android 13; CPH2095 Build/RKQ1.211119.001)
Connection: Keep-Alive
Accept-Encoding: gzip
Content-Type: application/x-www-form-urlencoded
```

### 2. Создание JWT токена
```
POST https://loginbp.ggblueshark.com/MajorLogin

Payload: [Зашифрованный protobuf с login данными]
Headers:
User-Agent: Dalvik/2.1.0 (Linux; U; Android 13; CPH2095 Build/RKQ1.211119.001)
Connection: Keep-Alive
Accept-Encoding: gzip
Content-Type: application/octet-stream
Expect: 100-continue
X-Unity-Version: 2018.4.11f1
X-GA: v1 1
ReleaseVersion: OB48
```

## 🔑 **Ключи шифрования**

```python
# Ключи для AES-CBC шифрования
MAIN_KEY = base64.b64decode('WWcmdGMlREV1aDYlWmNeOA==')
MAIN_IV = base64.b64decode('Nm95WkRyMjJFM3ljaGpNJQ==')
```

**Расшифрованные значения:**
- **MAIN_KEY**: `Y\x9c\x9d\x19\xc8\xd1\x15\xd5\xa0\xd8\x95i\x8d\x78\xe0`
- **MAIN_IV**: `6\x9f\x79Z\xd2r"E3\x8c\xa6\xa6\xa6N`

## 📡 **Константы API**

```python
RELEASEVERSION = "OB48"
USERAGENT = "Dalvik/2.1.0 (Linux; U; Android 13; CPH2095 Build/RKQ1.211119.001)"
SUPPORTED_REGIONS = {"RU", "CIS"}

# Client credentials
CLIENT_SECRET = "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3"
CLIENT_ID = "100067"
```

## 🗄️ **Кэширование токенов**

```python
cached_tokens = defaultdict(dict)

# Структура кэша токенов:
{
    'RU': {
        'token': 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...',
        'region': 'RU',
        'server_url': 'https://ffm-ru.ggblueshark.com',
        'expires_at': 1640995200  # 7 часов от создания
    },
    'CIS': {
        'token': 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...',
        'region': 'CIS',
        'server_url': 'https://ffm-cis.ggblueshark.com',
        'expires_at': 1640995200
    }
}
```

## ⚡ **Оптимизация авторизации**

### Параллельная инициализация
```python
async def initialize_tokens():
    tasks = [create_jwt(r) for r in SUPPORTED_REGIONS]  # RU, CIS
    await asyncio.gather(*tasks)  # Параллельное создание токенов
```

### Автоматическое обновление
```python
async def get_token_info(region: str) -> Tuple[str,str,str]:
    info = cached_tokens.get(region)
    if info and time.time() < info['expires_at']:
        return info['token'], info['region'], info['server_url']
    await create_jwt(region)  # Создание нового токена при истечении
    info = cached_tokens[region]
    return info['token'], info['region'], info['server_url']
```

## 🔒 **Безопасность**

### 1. Шифрование данных
- Все запросы к Free Fire серверам шифруются AES-CBC
- Ключи и векторы инициализации закодированы в base64

### 2. Валидация токенов
- Проверка времени истечения токенов
- Автоматическое обновление при истечении
- Кэширование для оптимизации производительности

### 3. Обработка ошибок
```python
try:
    token_val, open_id = await get_access_token(account)
except Exception as e:
    # Обработка ошибок авторизации
    print(f"Auth error: {e}")
```

## 📊 **Мониторинг авторизации**

### Логирование
- Отслеживание успешных/неуспешных авторизаций
- Мониторинг времени создания токенов
- Логирование ошибок авторизации

### Метрики
- Время жизни токенов
- Частота обновления токенов
- Успешность авторизации по регионам

## ⚠️ **Важные замечания**

1. **Один аккаунт для двух регионов** - RU и CIS используют общие учетные данные
2. **Время жизни токенов** - 7 часов (25200 секунд)
3. **Автоматическое обновление** - токены обновляются при истечении
4. **Параллельная обработка** - токены для RU и CIS создаются одновременно
5. **Кэширование** - токены сохраняются в памяти для быстрого доступа

## 🎯 **Использование в API**

```python
# Пример получения токена для региона
token, region, server_url = await get_token_info('RU')

# Использование в запросах
headers = {
    'Authorization': token,
    'X-Unity-Version': '2018.4.11f1',
    'X-GA': 'v1 1',
    'ReleaseVersion': 'OB48'
}
```

Эта система авторизации обеспечивает надежный и эффективный доступ к API Free Fire для регионов RU и CIS.

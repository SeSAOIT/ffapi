# 🔄 Детальная диаграмма рабочего процесса

## 📊 Схема потока данных

```mermaid
graph TD
    A[Клиент] -->|GET /player-info?uid=123&region=RU| B[Vercel Edge]
    B --> C[index.py]
    C -->|@before_first_request| D[startup()]
    D --> E[initialize_tokens()]
    E --> F[create_jwt('RU')]
    E --> G[create_jwt('CIS')]
    
    F --> H[get_account_credentials('RU')]
    G --> I[get_account_credentials('CIS')]
    
    H --> J[POST /oauth/guest/token/grant]
    I --> K[POST /oauth/guest/token/grant]
    
    J --> L[access_token + open_id]
    K --> M[access_token + open_id]
    
    L --> N[LoginReq protobuf]
    M --> O[LoginReq protobuf]
    
    N --> P[AES-CBC Encrypt]
    O --> Q[AES-CBC Encrypt]
    
    P --> R[POST /MajorLogin]
    Q --> S[POST /MajorLogin]
    
    R --> T[JWT Token + Server URL]
    S --> U[JWT Token + Server URL]
    
    T --> V[cached_tokens['RU']]
    U --> W[cached_tokens['CIS']]
    
    V --> X[GetAccountInformation]
    W --> X
    
    X --> Y[GetPlayerPersonalShow protobuf]
    Y --> Z[AES-CBC Encrypt]
    Z --> AA[POST Regional Server]
    AA --> BB[AccountPersonalShowInfo]
    BB --> CC[AES-CBC Decrypt]
    CC --> DD[Protobuf to JSON]
    DD --> EE[Cache Response]
    EE --> FF[Return to Client]
    
    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#e8f5e8
    style FF fill:#fff3e0
```

## 🔐 Процесс аутентификации

```mermaid
sequenceDiagram
    participant Client as Клиент
    participant Vercel as Vercel
    participant Flask as Flask App
    participant Auth as Auth Server
    participant Login as Login Server
    participant Cache as Token Cache

    Client->>Vercel: GET /player-info?uid=123&region=RU
    Vercel->>Flask: Route to index.py
    Flask->>Flask: @before_first_request
    Flask->>Flask: startup()
    Flask->>Flask: initialize_tokens()
    
    loop For each region (RU, CIS)
        Flask->>Auth: POST /oauth/guest/token/grant
        Note over Auth: Account credentials + client_secret
        Auth-->>Flask: access_token + open_id
        
        Flask->>Flask: Create LoginReq protobuf
        Flask->>Flask: AES-CBC encrypt
        Flask->>Login: POST /MajorLogin
        Note over Login: Encrypted protobuf + headers
        Login-->>Flask: JWT token + server_url
        
        Flask->>Cache: Store token info
        Note over Cache: token, region, server_url, expires_at
    end
    
    Flask->>Flask: GetAccountInformation()
    Flask->>Flask: Create GetPlayerPersonalShow protobuf
    Flask->>Flask: AES-CBC encrypt
    Flask->>Login: POST /GetPlayerPersonalShow
    Login-->>Flask: Encrypted AccountPersonalShowInfo
    Flask->>Flask: AES-CBC decrypt
    Flask->>Flask: Protobuf to JSON
    Flask-->>Client: Player information JSON
```

## 🗄️ Система кэширования

```mermaid
graph LR
    A[API Request] --> B{Cache Hit?}
    B -->|Yes| C[Return Cached Data]
    B -->|No| D[Process Request]
    D --> E[Free Fire API]
    E --> F[Cache Response]
    F --> G[Return Data]
    
    H[Token Request] --> I{Token Valid?}
    I -->|Yes| J[Use Cached Token]
    I -->|No| K[Create New Token]
    K --> L[Cache Token]
    L --> J
    
    style B fill:#ffeb3b
    style I fill:#ffeb3b
    style C fill:#4caf50
    style G fill:#4caf50
    style J fill:#4caf50
```

## 🔒 Процесс шифрования

```mermaid
graph TD
    A[JSON Data] --> B[Protobuf Serialization]
    B --> C[Bytes Data]
    C --> D[Padding to AES Block Size]
    D --> E[AES-CBC Encryption]
    E --> F[Encrypted Data]
    F --> G[HTTP Request]
    
    H[Encrypted Response] --> I[AES-CBC Decryption]
    I --> J[Remove Padding]
    J --> K[Protobuf Deserialization]
    K --> L[JSON Response]
    
    style E fill:#ff5722
    style I fill:#ff5722
    style G fill:#2196f3
    style H fill:#2196f3
```

## 📡 API Endpoints Flow

### 1. /player-info Endpoint

```mermaid
graph TD
    A[GET /player-info] --> B{Validate Parameters}
    B -->|Missing UID| C[Error: Please provide UID]
    B -->|Missing Region| D[Error: Please provide REGION]
    B -->|Valid| E{Region Supported?}
    E -->|No| F[Error: Unsupported region]
    E -->|Yes| G{Check Cache}
    G -->|Hit| H[Return Cached Data]
    G -->|Miss| I[Get Token for Region]
    I --> J[Create Protobuf Request]
    J --> K[Encrypt Data]
    K --> L[Send to Free Fire Server]
    L --> M[Decrypt Response]
    M --> N[Parse Protobuf]
    N --> O[Cache Result]
    O --> P[Return JSON]
    
    style C fill:#f44336
    style D fill:#f44336
    style F fill:#f44336
    style H fill:#4caf50
    style P fill:#4caf50
```

### 2. /refresh Endpoint

```mermaid
graph TD
    A[GET/POST /refresh] --> B[initialize_tokens()]
    B --> C[Create JWT for RU]
    B --> D[Create JWT for CIS]
    C --> E[Cache RU Token]
    D --> F[Cache CIS Token]
    E --> G[Return Success Message]
    F --> G
    
    style G fill:#4caf50
```

## ⚡ Оптимизации производительности

### 1. Параллельная обработка

```mermaid
graph TD
    A[Startup] --> B[Parallel Token Creation]
    B --> C[create_jwt('RU')]
    B --> D[create_jwt('CIS')]
    C --> E[Auth Server RU]
    D --> F[Auth Server CIS]
    E --> G[Login Server RU]
    F --> H[Login Server CIS]
    G --> I[Cache RU Token]
    H --> J[Cache CIS Token]
    I --> K[Ready for Requests]
    J --> K
    
    style B fill:#ff9800
    style K fill:#4caf50
```

### 2. Кэширование стратегия

```mermaid
graph LR
    A[Request] --> B{API Cache Hit?}
    B -->|Yes| C[Return Cached]
    B -->|No| D{Token Cache Hit?}
    D -->|Yes| E[Use Cached Token]
    D -->|No| F[Create New Token]
    E --> G[API Call]
    F --> G
    G --> H[Cache API Response]
    H --> I[Return Data]
    
    style B fill:#ffeb3b
    style D fill:#ffeb3b
    style C fill:#4caf50
    style I fill:#4caf50
```

## 🛡️ Система безопасности

```mermaid
graph TD
    A[Incoming Request] --> B[Input Validation]
    B --> C{Valid Parameters?}
    C -->|No| D[Return 400 Error]
    C -->|Yes| E[Region Validation]
    E --> F{Supported Region?}
    F -->|No| G[Return 400 Error]
    F -->|Yes| H[AES-CBC Encryption]
    H --> I[Secure Request]
    I --> J[Free Fire Server]
    J --> K[AES-CBC Decryption]
    K --> L[Response Validation]
    L --> M{Valid Response?}
    M -->|No| N[Return 500 Error]
    M -->|Yes| O[Return Data]
    
    style D fill:#f44336
    style G fill:#f44336
    style N fill:#f44336
    style O fill:#4caf50
```

## 📊 Мониторинг и метрики

```mermaid
graph TD
    A[Request Start] --> B[Log Request]
    B --> C[Start Timer]
    C --> D[Process Request]
    D --> E[Log Response Time]
    E --> F{Success?}
    F -->|Yes| G[Log Success]
    F -->|No| H[Log Error]
    G --> I[Update Metrics]
    H --> I
    I --> J[Cache Hit Rate]
    I --> K[Response Time]
    I --> L[Error Rate]
    
    style G fill:#4caf50
    style H fill:#f44336
```

Эта детальная диаграмма показывает все аспекты работы системы, от входящих запросов до возврата данных клиенту, включая процессы аутентификации, шифрования, кэширования и обработки ошибок.

# 📊 Анализ данных Free Fire API

## 🎯 **Основная информация, получаемая API**

API получает **полную информацию об игроке** через эндпоинт `/player-info`. Вот детальный анализ всех данных:

## 👤 **1. Базовая информация игрока (AccountInfoBasic)**

### **Основные данные:**
```json
{
  "account_id": "1234567890",           // Уникальный ID аккаунта
  "nickname": "PlayerName",             // Никнейм игрока
  "level": 50,                          // Уровень игрока
  "exp": 125000,                        // Опыт
  "region": "IND",                      // Регион
  "external_id": "garena_123",          // Внешний ID (Garena, Facebook и т.д.)
  "external_type": 1,                   // Тип внешнего аккаунта
  "external_name": "Garena",            // Название внешнего аккаунта
  "external_icon": "garena_icon.png"    // Иконка внешнего аккаунта
}
```

### **Визуальные элементы:**
```json
{
  "banner_id": 1001,                    // ID баннера профиля
  "head_pic": 2001,                     // ID аватара
  "title": 3001,                        // ID титула
  "external_icon_info": {
    "external_icon": "custom_icon.png",
    "status": "IN_USE",
    "show_type": "ALL"
  }
}
```

### **Клановая информация:**
```json
{
  "clan_name": "EliteWarriors",         // Название клана
  "clan_id": 987654321,                 // ID клана
  "clan_badge_id": 4001,                // ID значка клана
  "custom_clan_badge": "custom.png",    // Кастомный значок клана
  "use_custom_clan_badge": true,        // Использование кастомного значка
  "clan_frame_id": 5001,                // ID рамки клана
  "membership_state": true              // Статус членства
}
```

## 🏆 **2. Ранговая система**

### **Battle Royale (BR):**
```json
{
  "rank": 15,                           // Текущий ранг BR
  "ranking_points": 2500,               // Очки ранга BR
  "max_rank": 10,                       // Максимальный достигнутый ранг
  "max_ranking_points": 3000,           // Максимальные очки
  "peak_rank_pos": 5,                   // Лучшая позиция в топе
  "show_br_rank": true,                 // Показывать ли ранг BR
  "periodic_rank": 12,                  // Периодический ранг
  "periodic_ranking_points": 2200       // Периодические очки
}
```

### **Clash Squad (CS):**
```json
{
  "cs_rank": 8,                         // Текущий ранг CS
  "cs_ranking_points": 1800,            // Очки ранга CS
  "cs_max_rank": 5,                     // Максимальный ранг CS
  "cs_peak_rank_pos": 3,                // Лучшая позиция в CS
  "show_cs_rank": true,                 // Показывать ли ранг CS
  "is_cs_ranking_ban": false            // Бан в рейтинге CS
}
```

### **Чемпионат:**
```json
{
  "championship_team_name": "TeamAlpha",
  "championship_team_member_num": 4,
  "championship_team_id": 555666777
}
```

## 🎮 **3. Игровые достижения и статистика**

### **Боевые теги:**
```json
{
  "battle_tag": [
    "DOMINATION",                       // Доминация
    "SNIPER",                           // Снайпер
    "LEADER",                           // Лидер
    "RAMPAGE"                           // Буйство
  ],
  "battle_tag_count": [10, 25, 5, 15]   // Количество каждого тега
}
```

### **Социальные теги:**
```json
{
  "social_tag": [
    "VETERAN",                          // Ветеран
    "PLAYFORWIN",                       // Играю для победы
    "VOICEON"                           // Голосовой чат включен
  ]
}
```

### **Достижения:**
```json
{
  "equipped_ach": [
    {
      "ach_id": 1001,                   // ID достижения
      "level": 3                        // Уровень достижения
    }
  ]
}
```

## 🐕 **4. Питомцы (Pets)**

```json
{
  "pet_info": {
    "id": 1001,                         // ID питомца
    "name": "Dragon",                   // Имя питомца
    "level": 25,                        // Уровень питомца
    "exp": 50000,                       // Опыт питомца
    "is_selected": true,                // Выбран ли питомец
    "skin_id": 2001,                    // ID скина питомца
    "actions": [1, 2, 3],               // Действия питомца
    "skills": [
      {
        "pet_id": 1001,
        "skill_id": 3001,
        "skill_level": 5
      }
    ],
    "selected_skill_id": 3001,          // Выбранный навык
    "is_marked_star": true,             // Отмечен звездой
    "end_time": 1640995200              // Время окончания
  }
}
```

## 🎭 **5. Аватар и профиль**

```json
{
  "profile_info": {
    "avatar_id": 1001,                  // ID аватара
    "skin_color": 1,                    // Цвет кожи
    "clothes": [2001, 2002, 2003],      // Одежда
    "equiped_skills": [3001, 3002],     // Экипированные навыки
    "is_selected": true,                // Выбран ли аватар
    "pve_primary_weapon": 4001,         // Основное оружие PvE
    "is_selected_awaken": false,        // Выбран ли пробужденный
    "unlock_type": "LINK",              // Тип разблокировки
    "unlock_time": 1640995200,          // Время разблокировки
    "is_marked_star": true,             // Отмечен звездой
    "clothes_tailor_effects": [5001]    // Эффекты одежды
  }
}
```

## 🏛️ **6. Клановая информация**

```json
{
  "clan_basic_info": {
    "clan_id": 987654321,               // ID клана
    "clan_name": "EliteWarriors",       // Название клана
    "captain_id": 123456789,            // ID капитана
    "clan_level": 15,                   // Уровень клана
    "capacity": 50,                     // Вместимость клана
    "member_num": 35,                   // Количество участников
    "honor_point": 25000                // Очки чести клана
  }
}
```

## 📰 **7. Новости и события**

```json
{
  "news": [
    {
      "type": "RANK",                   // Тип новости
      "content": {
        "rank": 5,                      // Ранг
        "match_mode": 1,                // Режим матча
        "map_id": 1001,                 // ID карты
        "game_mode": 1,                 // Игровой режим
        "group_mode": 1,                // Групповой режим
        "item_ids": [1001, 1002]        // ID предметов
      },
      "update_time": 1640995200         // Время обновления
    }
  ]
}
```

## 🎯 **8. Профессии (Occupations)**

```json
{
  "select_occupations": [
    {
      "season_id": 1,                   // ID сезона
      "game_mode": 1,                   // Игровой режим
      "info": {
        "occupation_id": 1001,          // ID профессии
        "scores": 50000,                // Очки
        "proficients": 25000,           // Мастерство
        "proficient_lv": 10             // Уровень мастерства
      }
    }
  ]
}
```

## 💎 **9. Экономика и ресурсы**

```json
{
  "diamond_cost_res": {
    "diamond_cost": 100                 // Стоимость в алмазах
  }
}
```

## ⭐ **10. Социальная информация**

```json
{
  "social_info": {
    "account_id": 1234567890,           // ID аккаунта
    "gender": "MALE",                   // Пол
    "language": "EN",                   // Язык
    "time_online": "WEEKEND",           // Время онлайн
    "time_active": "NIGHT",             // Активное время
    "mode_prefer": "BR",                // Предпочитаемый режим
    "signature": "Best player ever!",   // Подпись
    "rank_show": "BR",                  // Показываемый ранг
    "signature_ban_expire_time": 0      // Время бана подписи
  }
}
```

## 🏅 **11. Достижения и титулы**

### **Титулы лидерборда:**
```json
{
  "leaderboard_titles": {
    "weapon_power_title_info": [
      {
        "region": "IND",
        "title_cfg_id": 1001,
        "leaderboard_id": 987654321,
        "weapon_id": 2001,
        "rank": 1,
        "expire_time": 1640995200,
        "reward_time": 1640995200,
        "RegionName": "India",
        "RegionType": "Country",
        "IsBr": true
      }
    ],
    "guild_war_title_info": [
      {
        "region": "IND",
        "clan_id": 987654321,
        "title_cfg_id": 1002,
        "leaderboard_id": 123456789,
        "rank": 3,
        "expire_time": 1640995200,
        "reward_time": 1640995200,
        "clan_name": "EliteWarriors"
      }
    ]
  }
}
```

## 🔒 **12. Настройки приватности**

```json
{
  "account_prefers": {
    "hide_my_lobby": false,             // Скрыть лобби
    "pregame_show_choices": [1, 2, 3],  // Показывать выборы перед игрой
    "br_pregame_show_choices": [1, 2],  // BR выборы перед игрой
    "hide_personal_info": false,        // Скрыть личную информацию
    "disable_friend_spectate": false,   // Отключить наблюдение друзей
    "hide_occupation": false            // Скрыть профессию
  }
}
```

## 📊 **13. Кредитный рейтинг**

```json
{
  "credit_score_info": {
    "credit_score": 850,                // Кредитный рейтинг
    "is_init": false,                   // Инициализирован ли
    "reward_state": "CLAIMED",          // Состояние награды
    "periodic_summary_like_cnt": 50,    // Количество лайков
    "periodic_summary_illegal_cnt": 0,  // Количество нарушений
    "weekly_match_cnt": 25,             // Количество матчей за неделю
    "periodic_summary_start_time": 1640995200,
    "periodic_summary_end_time": 1641600000
  }
}
```

## 🎖️ **14. Ветеранская система**

```json
{
  "veteran_leave_days_tag": "LONG",     // Дни отсутствия ветерана
  "pre_veteran_type": "ACTIVITY",       // Тип пред-ветерана
  "veteran_expire_time": 1640995200     // Время истечения ветерана
}
```

## 📈 **15. Статистика и метрики**

```json
{
  "ranking_leaderboard_pos": 150,       // Позиция в лидерборде
  "history_ep_info": [                  // История событий
    {
      "ep_event_id": 1001,
      "owned_pass": true,
      "ep_badge": 2001,
      "badge_cnt": 5,
      "bp_icon": "icon.png",
      "max_level": 100,
      "event_name": "Season 1"
    }
  ],
  "create_at": 1609459200,              // Дата создания аккаунта
  "last_login_at": 1640995200,          // Последний вход
  "return_at": 1640995200,              // Время возвращения
  "liked": 150                          // Количество лайков
}
```

## 🔧 **16. Техническая информация**

```json
{
  "account_type": 1,                    // Тип аккаунта
  "role": 1,                            // Роль
  "has_elite_pass": true,               // Есть ли Elite Pass
  "badge_cnt": 10,                      // Количество значков
  "badge_id": 1001,                     // ID значка
  "season_id": 1,                       // ID сезона
  "is_deleted": false,                  // Удален ли аккаунт
  "show_rank": true,                    // Показывать ли ранг
  "external_uid": 987654321,            // Внешний UID
  "weapon_skin_shows": [1001, 1002],    // Показываемые скины оружия
  "pin_id": 2001,                       // ID пин-кода
  "game_bag_show": 1,                   // Показ игрового мешка
  "selected_item_slots": [1, 2, 3],     // Выбранные слоты предметов
  "release_version": "OB48"             // Версия релиза
}
```

## 📋 **Структура полного ответа API**

```json
{
  "basic_info": { /* AccountInfoBasic */ },
  "profile_info": { /* AvatarProfile */ },
  "ranking_leaderboard_pos": 150,
  "news": [ /* AccountNews[] */ ],
  "history_ep_info": [ /* BasicEPInfo[] */ ],
  "clan_basic_info": { /* ClanInfoBasic */ },
  "captain_basic_info": { /* AccountInfoBasic */ },
  "pet_info": { /* PetInfo */ },
  "social_info": { /* SocialBasicInfo */ },
  "diamond_cost_res": { /* DiamondCostRes */ },
  "credit_score_info": { /* CreditScoreInfoBasic */ },
  "pre_veteran_type": "ACTIVITY",
  "equipped_ach": [ /* EquipAchInfo[] */ ]
}
```

## 🎯 **Ключевые особенности данных**

1. **Полнота информации** - API предоставляет практически все данные профиля игрока
2. **Структурированность** - Данные организованы в логические блоки
3. **Временные метки** - Большинство событий имеют временные метки
4. **Многоязычность** - Поддержка различных языков
5. **Региональность** - Данные адаптированы под разные регионы
6. **Приватность** - Настройки приватности для каждого игрока
7. **Социальность** - Интеграция с социальными функциями
8. **Геймификация** - Система достижений, титулов и рейтингов

## ⚠️ **Важные замечания**

- **Приватность**: Некоторые данные могут быть скрыты настройками игрока
- **Региональность**: Данные могут отличаться между регионами
- **Временность**: Многие данные имеют ограниченное время действия
- **Зависимости**: Некоторые данные зависят от других (например, клановая информация)

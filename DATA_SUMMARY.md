# 📊 Данные аккаунтов Free Fire - Полный список

## 🎯 **Что возвращает API для каждого аккаунта**

API `/player-info` возвращает **полную информацию** об игроке Free Fire. Вот полный список всех данных:

## 👤 **1. Базовая информация игрока**
- **account_id** - Уникальный ID аккаунта
- **nickname** - Никнейм игрока
- **level** - Уровень игрока
- **exp** - Опыт
- **region** - Регион (RU/CIS)
- **external_id** - Внешний ID (Garena, Facebook)
- **external_type** - Тип внешнего аккаунта
- **external_name** - Название внешнего аккаунта
- **external_icon** - Иконка внешнего аккаунта

## 🎨 **2. Визуальные элементы**
- **banner_id** - ID баннера профиля
- **head_pic** - ID аватара
- **title** - ID титула
- **external_icon_info** - Кастомная иконка

## 🏛️ **3. Клановая информация**
- **clan_name** - Название клана
- **clan_id** - ID клана
- **clan_badge_id** - ID значка клана
- **custom_clan_badge** - Кастомный значок клана
- **use_custom_clan_badge** - Использование кастомного значка
- **clan_frame_id** - ID рамки клана
- **membership_state** - Статус членства
- **clan_level** - Уровень клана
- **capacity** - Вместимость клана
- **member_num** - Количество участников
- **honor_point** - Очки чести клана
- **captain_id** - ID капитана клана

## 🏆 **4. Ранговая система**

### Battle Royale (BR):
- **rank** - Текущий ранг BR
- **ranking_points** - Очки ранга BR
- **max_rank** - Максимальный достигнутый ранг
- **max_ranking_points** - Максимальные очки
- **peak_rank_pos** - Лучшая позиция в топе
- **show_br_rank** - Показывать ли ранг BR
- **periodic_rank** - Периодический ранг
- **periodic_ranking_points** - Периодические очки

### Clash Squad (CS):
- **cs_rank** - Текущий ранг CS
- **cs_ranking_points** - Очки ранга CS
- **cs_max_rank** - Максимальный ранг CS
- **cs_peak_rank_pos** - Лучшая позиция в CS
- **show_cs_rank** - Показывать ли ранг CS
- **is_cs_ranking_ban** - Бан в рейтинге CS

### Чемпионат:
- **championship_team_name** - Название команды
- **championship_team_member_num** - Количество участников команды
- **championship_team_id** - ID команды

## 🎮 **5. Игровые достижения**
- **battle_tag** - Боевые теги (Доминация, Снайпер, Лидер, Буйство)
- **battle_tag_count** - Количество каждого тега
- **social_tag** - Социальные теги (Ветеран, Играю для победы, Голосовой чат)
- **equipped_ach** - Экипированные достижения с уровнями

## 🐕 **6. Питомцы**
- **pet_info.id** - ID питомца
- **pet_info.name** - Имя питомца
- **pet_info.level** - Уровень питомца
- **pet_info.exp** - Опыт питомца
- **pet_info.is_selected** - Выбран ли питомец
- **pet_info.skin_id** - ID скина питомца
- **pet_info.actions** - Действия питомца
- **pet_info.skills** - Навыки питомца
- **pet_info.selected_skill_id** - Выбранный навык
- **pet_info.is_marked_star** - Отмечен звездой
- **pet_info.end_time** - Время окончания

## 🎭 **7. Аватар и профиль**
- **profile_info.avatar_id** - ID аватара
- **profile_info.skin_color** - Цвет кожи
- **profile_info.clothes** - Одежда
- **profile_info.equiped_skills** - Экипированные навыки
- **profile_info.is_selected** - Выбран ли аватар
- **profile_info.pve_primary_weapon** - Основное оружие PvE
- **profile_info.is_selected_awaken** - Выбран ли пробужденный
- **profile_info.unlock_type** - Тип разблокировки
- **profile_info.unlock_time** - Время разблокировки
- **profile_info.is_marked_star** - Отмечен звездой
- **profile_info.clothes_tailor_effects** - Эффекты одежды

## 📰 **8. Новости и события**
- **news** - Массив новостей с типами, контентом и временем обновления

## 🎯 **9. Профессии**
- **select_occupations** - Выбранные профессии с очками, мастерством и уровнем

## 💎 **10. Экономика**
- **diamond_cost_res.diamond_cost** - Стоимость в алмазах

## ⭐ **11. Социальная информация**
- **social_info.gender** - Пол
- **social_info.language** - Язык
- **social_info.time_online** - Время онлайн
- **social_info.time_active** - Активное время
- **social_info.mode_prefer** - Предпочитаемый режим
- **social_info.signature** - Подпись
- **social_info.rank_show** - Показываемый ранг
- **social_info.signature_ban_expire_time** - Время бана подписи

## 🏅 **12. Достижения и титулы**
- **leaderboard_titles.weapon_power_title_info** - Титулы по оружию
- **leaderboard_titles.guild_war_title_info** - Титулы клановых войн

## 🔒 **13. Настройки приватности**
- **account_prefers.hide_my_lobby** - Скрыть лобби
- **account_prefers.pregame_show_choices** - Показывать выборы перед игрой
- **account_prefers.br_pregame_show_choices** - BR выборы перед игрой
- **account_prefers.hide_personal_info** - Скрыть личную информацию
- **account_prefers.disable_friend_spectate** - Отключить наблюдение друзей
- **account_prefers.hide_occupation** - Скрыть профессию

## 📊 **14. Кредитный рейтинг**
- **credit_score_info.credit_score** - Кредитный рейтинг
- **credit_score_info.is_init** - Инициализирован ли
- **credit_score_info.reward_state** - Состояние награды
- **credit_score_info.periodic_summary_like_cnt** - Количество лайков
- **credit_score_info.periodic_summary_illegal_cnt** - Количество нарушений
- **credit_score_info.weekly_match_cnt** - Количество матчей за неделю
- **credit_score_info.periodic_summary_start_time** - Время начала периода
- **credit_score_info.periodic_summary_end_time** - Время окончания периода

## 🎖️ **15. Ветеранская система**
- **veteran_leave_days_tag** - Дни отсутствия ветерана
- **pre_veteran_type** - Тип пред-ветерана
- **veteran_expire_time** - Время истечения ветерана

## 📈 **16. Статистика и метрики**
- **ranking_leaderboard_pos** - Позиция в лидерборде
- **history_ep_info** - История событий
- **create_at** - Дата создания аккаунта
- **last_login_at** - Последний вход
- **return_at** - Время возвращения
- **liked** - Количество лайков

## 🔧 **17. Техническая информация**
- **account_type** - Тип аккаунта
- **role** - Роль
- **has_elite_pass** - Есть ли Elite Pass
- **badge_cnt** - Количество значков
- **badge_id** - ID значка
- **season_id** - ID сезона
- **is_deleted** - Удален ли аккаунт
- **show_rank** - Показывать ли ранг
- **external_uid** - Внешний UID
- **weapon_skin_shows** - Показываемые скины оружия
- **pin_id** - ID пин-кода
- **game_bag_show** - Показ игрового мешка
- **selected_item_slots** - Выбранные слоты предметов
- **release_version** - Версия релиза

## 📋 **Пример полного ответа API**

```json
{
  "basic_info": {
    "account_id": "1234567890",
    "nickname": "PlayerName",
    "level": 50,
    "exp": 125000,
    "region": "RU",
    "clan_name": "EliteWarriors",
    "clan_id": 987654321
  },
  "profile_info": {
    "avatar_id": 1001,
    "skin_color": 1,
    "clothes": [2001, 2002, 2003]
  },
  "rank": 15,
  "ranking_points": 2500,
  "cs_rank": 8,
  "cs_ranking_points": 1800,
  "pet_info": {
    "id": 1001,
    "name": "Dragon",
    "level": 25
  },
  "social_info": {
    "gender": "MALE",
    "language": "RU",
    "signature": "Best player ever!"
  },
  "credit_score_info": {
    "credit_score": 850,
    "weekly_match_cnt": 25
  },
  "create_at": 1609459200,
  "last_login_at": 1640995200,
  "liked": 150
}
```

## 🎯 **Ключевые особенности данных**

1. **Полнота** - API возвращает практически всю информацию профиля
2. **Структурированность** - Данные организованы в логические блоки
3. **Временные метки** - Большинство событий имеют временные метки
4. **Региональность** - Данные адаптированы под RU/CIS регионы
5. **Приватность** - Учитываются настройки приватности игрока
6. **Социальность** - Интеграция с социальными функциями
7. **Геймификация** - Система достижений, титулов и рейтингов

## ⚠️ **Важные замечания**

- Некоторые данные могут быть скрыты настройками приватности игрока
- Данные обновляются в реальном времени
- Кэширование API ответов на 5 минут
- Поддержка только RU и CIS регионов

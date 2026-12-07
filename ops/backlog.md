# Бэклог

Статусы: backlog, spec_ready, in_dev, in_review, deployed, measuring, closed
Обновлено: 2026-12-07 (Claude, первичный аудит при настройке, TASK-0001).
Приоритет: 1 = делать первым, 2 = после задач приоритета 1, 3 = когда будет время.

## Состояние на 07.12 (аудит `tools/seo-audit/audit.py` + `tools/qa/browser_check.py`)
- Сайт — одна страница `index.html`. Весь контент рисуется React + Babel прямо в браузере. В HTML без JS остаётся около 120 символов: только два title. **Google частично, а Bing и краулеры нейронок (GPTBot, PerplexityBot, ClaudeBot) почти ничего не видят.**
- В `<head>` два `<title>` и два `meta description`, canonical нет, JSON-LD нет.
- В `sitemap.xml` вместо адреса заглушка `https://ваш-домен.com/`, lastmod 2026-03-08.
- В `robots.txt` в адресе sitemap двойной слэш (`.vercel.app//sitemap.xml`).
- `llms.txt` нет (404).
- Тяжёлые картинки: `Skoda_Octavia...jpg` 2,7 МБ, всего ~9 МБ. Tailwind CDN и Babel standalone не предназначены для продакшена.
- Google Search Console: файл подтверждения `google4462e61760568065.html` есть. Подключён ли ресурс, данные есть? — ВОПРОС ВЛАДЕЛЬЦУ.
- Своего домена нет, только `*.vercel.app`.

## Активные

| ID | Задача | Тип | Приоритет | Статус | Владелец | Примечание |
|---|---|---|---|---|---|---|
| TASK-0002 | Контент в статическом HTML: текст, h1, услуги, автопарк, контакты есть в исходнике без JS. Один title и один description, canonical, JSON-LD (Organization/LocalBusiness + Service) | technical/geo | 1 | backlog | seo-geo -> developer | Главная проблема для поиска и нейронок. Варианты: пререндер текущего React в статику или переписать на HTML + немного JS. Выбор — в ТЗ |
| TASK-0003 | `sitemap.xml` с реальным адресом и датой; исправить двойной слэш в `robots.txt` | technical | 1 | backlog | developer | robots.txt — **ТРЕБУЕТ РАЗРЕШЕНИЯ ВЛАДЕЛЬЦА** (правило 5) |
| TASK-0004 | Подключение: Google Search Console (sitemap, запрос индексации), Bing Webmaster Tools (импорт из GSC, отправка URL) | process | 1 | backlog | владелец + Claude (Chrome) | После TASK-0002/0003 |
| TASK-0005 | `/llms.txt`: кто, что, для кого, контакты, ссылки | geo | 2 | backlog | seo-geo -> developer | Только факты от владельца |
| TASK-0006 | Контрольные вопросы для нейронок (EN/SR/RU) + первый замер D0 | research | 1 | backlog | seo-geo, замер Claude | По образцу GuidSchool TASK-0002: ChatGPT гость + Copilot (bing.com/copilotsearch). Perplexity без аккаунта не работает |
| TASK-0007 | Семантика: спрос на EXPO 2027 transport / Belgrade airport transfer / VIP chauffeur / long-term car rental Serbia (EN, SR, RU) | research | 2 | backlog | seo-geo | Trends + лексика, без копирования чужих текстов |
| TASK-0008 | Производительность: сжать картинки (WebP/AVIF, ≤300 КБ), убрать Babel standalone и Tailwind CDN | technical | 2 | backlog | developer | Можно объединить с TASK-0002, если выбран переписанный HTML |
| TASK-0009 | Структура: отдельные страницы услуг (airport transfers, delegations, long-term rental, fleet), FAQ | geo | 3 | backlog | seo-geo | После baseline. Новые URL — по решению владельца |
| TASK-0010 | Свой домен | decision | 2 | backlog | владелец | Влияет на canonical, sitemap и бренд в нейронках. Лучше решить до TASK-0004 |

## Закрыто
| ID | Задача | Итог |
|---|---|---|
| TASK-0001 | Настройка процесса: агенты (manager, seo-geo, developer, tester, analyst), `ops/`, `tools/qa`, `tools/seo-audit`, скиллы geo-* и webapp-testing, `.vercelignore` | PR TASK-0001 |

## Открытые вопросы владельцу
1. Подключён ли сайт в Google Search Console (файл подтверждения есть)? Есть ли данные?
2. Будет ли свой домен? Если да, то какой и когда.
3. Языки: только EN или ещё SR/RU?
4. Факты для сайта и llms.txt: автопарк (модели, количество), зоны работы, цены или «по запросу», контакты (сейчас WhatsApp +7…, Telegram, email info@belgradtransport.com — это актуально?), юрлицо.
5. Можно ли править `robots.txt` (только исправить адрес sitemap)?

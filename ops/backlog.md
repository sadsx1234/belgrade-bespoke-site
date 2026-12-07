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
- Google Search Console подключён (владелец, 07.12), файл подтверждения `google4462e61760568065.html`.
- Домен: **https://www.belgradetransport.com** (основной, Vercel Production). `belgradetransport.com` отдаёт 307 на www, а должен постоянный 308 — это настройка Vercel, нужно разрешение владельца. `belgrade-bespoke-site.vercel.app` — технический адрес.
- **КРИТИЧНО: в кнопках email указан несуществующий домен.** В `index.html:405,413,464` стоит `info@belgradtransport.com` (без «e»), у этого домена нет MX, письма не доходят. Верный адрес `info@belgradetransport.com` (MX privateemail.com) уже есть в строке 418.
- В `<head>`: второй `meta description` (строка 8) без закрывающей кавычки и `>`, поэтому JSON-LD за ним ломается. В JSON-LD `"url": "https://yourdomain.com"`. `meta charset` стоит не первым.

## Активные

| ID | Задача | Тип | Приоритет | Статус | Владелец | Примечание |
|---|---|---|---|---|---|---|
| TASK-0012 | Тексты: смягчить/подтвердить спорные утверждения (fleet, гарантии, «Commercial Partner», leader, 24/7, юр.статус), опечатки, карточка Phone → tel:, Viber-ссылка | content | 1 | measuring | владелец -> seo-geo -> developer | PR #5, 07.12 |
| TASK-0002 | Контент в статическом HTML: текст, h1, услуги, контакты есть в исходнике без JS. Один title и один description (исправить сломанный meta), canonical на https://www.belgradetransport.com/, JSON-LD LocalBusiness с реальным url, areaServed Serbia, «цены по запросу» | technical/geo | 1 | measuring | seo-geo -> developer | PR #3, 07.12. Главная проблема для поиска и нейронок. Варианты: пререндер текущего React в статику или переписать на HTML + немного JS. Выбор — в ТЗ |
| TASK-0003 | `sitemap.xml` и `robots.txt` на https://www.belgradetransport.com (сейчас заглушка `ваш-домен.com` и адрес vercel.app с двойным слэшем) | technical | 1 | measuring | developer | PR #4, 07.12; sitemap принят GSC и Bing 07.12 |
| TASK-0004 | Подключение: Google Search Console (sitemap, запрос индексации), Bing Webmaster Tools (импорт из GSC, отправка URL) | process | 1 | measuring | владелец + Claude (Chrome) | 07.12: GSC — ресурс https://www.belgradetransport.com/ (HTML-файл), sitemap «Успешно», индексация главной запрошена. Bing — импорт из GSC не сработал, подтверждён meta msvalidate.01 (TASK-0013, PR #6), sitemap Success, главная отправлена. GSC 01.12: Google выбрал canonical https://belgradetransport.com/ (был 307) — проверить D+14 (21.12), что выбран www |
| TASK-0005 | `/llms.txt`: кто, что, для кого, контакты, ссылки | geo | 2 | backlog | seo-geo -> developer | Только факты от владельца |
| TASK-0006 | Контрольные вопросы для нейронок (EN) + первый замер D0 | research | 1 | backlog | seo-geo, замер Claude | По образцу GuidSchool TASK-0002: ChatGPT гость + Copilot (bing.com/copilotsearch). Perplexity без аккаунта не работает |
| TASK-0007 | Семантика: спрос на EXPO 2027 transport / Belgrade airport transfer / VIP chauffeur / long-term car rental Serbia (EN) | research | 2 | backlog | seo-geo | Trends + лексика, без копирования чужих текстов |
| TASK-0008 | Производительность: сжать картинки (WebP/AVIF, ≤300 КБ), убрать Tailwind CDN | technical | 2 | backlog | developer | Можно объединить с TASK-0002, если выбран переписанный HTML |
| TASK-0009 | Структура: отдельные страницы услуг (airport transfers, delegations, long-term rental), FAQ | geo | 3 | backlog | seo-geo | После baseline. Новые URL — по решению владельца |

## Закрыто
| ID | Задача | Итог |
|---|---|---|
| TASK-0011 | Email в кнопках исправлен (belgradtransport → belgradetransport) | PR #1, 07.12; 308 на www включён 07.12 |
| TASK-0001 | Настройка процесса: агенты (manager, seo-geo, developer, tester, analyst), `ops/`, `tools/qa`, `tools/seo-audit`, скиллы geo-* и webapp-testing, `.vercelignore` | PR TASK-0001 |

## Решения владельца (2026-12-07)
- Search Console подключён.
- Домен www.belgradetransport.com уже настроен.
- Язык сайта только EN.
- Собственного автопарка нет: машины на сайте — классы и примеры, а не «наш парк». Работаем по всей Сербии, цены по запросу. Контакты актуальны: WhatsApp, Telegram, info@belgradetransport.com.
- Исправлять адрес sitemap в robots.txt можно.

## Открытые вопросы владельцу
- Ответы на вопросы 1–9 из `ops/specs/TASK-0002.md` (спорные утверждения о fleet, гарантиях, статусе, два телефона).

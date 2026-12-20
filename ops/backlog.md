# Бэклог

Статусы: backlog, spec_ready, in_dev, in_review, deployed, measuring, closed
Обновлено: 2026-12-19 (сверка с merge PR #7–#12; замер выдачи `ops/reports/search-visibility-2026-12-19.md`; новая TASK-0019).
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
| TASK-0017 | Бренд «Belgrade Bespoke Logistics» в title/description/og главной, единый name и @id в JSON-LD на 5 страницах, disambiguatingDescription, WebSite JSON-LD. Причина: по бренду сайт вне топ-20 Google, нейронки «unverified», Copilot путает с Bespoke Transfers | technical/brand | 1 | measuring | seo-geo -> developer | ТЗ `ops/specs/TASK-0017.md`, 07.12. Мержить первой. Замер: D+14/D+28 позиция по бренду + вопросы B16-B18, B24, B28 |
| TASK-0018 | Счётчик GA4 (G-VM4N3HE53J, ресурс belgradetransport.com в аккаунте GA владельца, создан 12.12) на 6 страницах. Причина: посещаемость сайта не видна нигде, кроме Search Console | analytics | 1 | measuring | developer -> tester | ветка agent/task-0018-ga4, 12.12. Замер: через 48 ч после merge в GA4 «В реальном времени» есть визиты |
| TASK-0005 | `/llms.txt` и новая страница `/about/` (кто мы, как работаем, что делаем и НЕ делаем, контакты; AboutPage + LocalBusiness + BreadcrumbList), ссылка из меню и подвала 5 страниц, sitemap 6 URL | geo | 1 | measuring | seo-geo -> developer | PR #10. ТЗ `ops/specs/TASK-0005.md`, 07.12. Новый URL одобрен владельцем. Только факты из company-facts.md; недостающее — в TASK-0016. Мержить второй |
| TASK-0019 | Дубль главной: Google выбрал canonical /index.html вместо / (GSC «копия, канонические не совпадают»). Редирект 308 /index.html → / (vercel.json), затем «Проверить исправление» в GSC | technical | 1 | in_review | developer | ТЗ `ops/specs/TASK-0019.md`, `vercel.json` (6 редиректов 308). Найдено 19.12, отчёт `ops/reports/search-visibility-2026-12-19.md` |
| TASK-0020 | Блок реальных отзывов на главной и /expo-2027-transport/ + ссылки на Google/Tripadvisor (без Review-разметки) | content/trust | 1 | spec_ready (ждёт отзывов владельца) | владелец -> developer | ТЗ `ops/specs/TASK-0020.md`, 20.12. Причина: нейронки и клиенты — «unverified» |
| TASK-0016 | Доверие: юрлицо, PIB/MB, год основания, условия отмены/изменения заказа, адрес/формулировка про офис — ждёт данных владельца | content/trust | 2 | backlog | владелец -> seo-geo | Пока владелец не даст данные, на сайте их не пишем. После получения — отдельное ТЗ (About, JSON-LD legalName/taxID/foundingDate, FAQ) |
| TASK-0007 | Семантика: спрос на EXPO 2027 transport / Belgrade airport transfer / VIP chauffeur / long-term car rental Serbia (EN) | research | 2 | backlog | seo-geo | Trends + лексика, без копирования чужих текстов |
| TASK-0008 | Производительность: картинки в WebP (используемые 7 локальных, ≤120–250 КБ, width/height, lazy кроме hero, fetchpriority=high), замена Tailwind CDN на собранный `assets/tailwind.css` (CLI в `tools/tailwind`), проверка скриншотами 375/1280 | technical | 2 | spec_ready | seo-geo -> developer | ТЗ `ops/specs/TASK-0008.md`, 07.12. Мержить последней (после 0017 и 0005). Оригиналы не удалять; 6 неиспользуемых файлов — список владельцу |
| TASK-0009 | Структура: отдельные страницы услуг (airport transfers, delegations, long-term rental), FAQ | geo | 3 | measuring | seo-geo | PR #7, #8: 4 страницы услуг в индексе Google (19.12). FAQ — позже. После baseline. Новые URL — по решению владельца |

## Закрыто
| ID | Задача | Итог |
|---|---|---|
| TASK-0006 | Контрольные вопросы для нейронок (31) + первый замер D0 | 07.12: ChatGPT + Copilot, 62 ответа и скриншота, `ops/data/llm-answers/2026-12-07/`, отчёт `ops/reports/llm-baseline-2026-12-07.md`. Небрендовые 0/26 на обеих; Copilot цитирует сайт по бренду 4/5; риск путаницы с Bespoke Transfers. Повтор D+28 ≈ 04.01.2027 |
| TASK-0011 | Email в кнопках исправлен (belgradtransport → belgradetransport) | PR #1, 07.12; 308 на www включён 07.12 |
| TASK-0001 | Настройка процесса: агенты (manager, seo-geo, developer, tester, analyst), `ops/`, `tools/qa`, `tools/seo-audit`, скиллы geo-* и webapp-testing, `.vercelignore` | PR TASK-0001 |

## Решения владельца (2026-12-07)
- Search Console подключён.
- Домен www.belgradetransport.com уже настроен.
- Язык сайта только EN.
- Собственного автопарка нет: машины на сайте — классы и примеры, а не «наш парк». Работаем по всей Сербии, цены по запросу. Контакты актуальны: WhatsApp, Telegram, info@belgradetransport.com.
- Исправлять адрес sitemap в robots.txt можно.
- Одобрены три задачи: TASK-0017 (бренд в title/сниппете), TASK-0005 (llms.txt и страница About, новый URL /about/), TASK-0008 (производительность).

## Регулярно
- TASK-0021 (contact_click) на сайте с 20.12. В GA4 создан параметр «Способ связи» (method). **Осталось:** когда contact_click появится в «Администратор → События → Недавние» (после первого реального клика, до 24–48 ч), нажать звёздочку — ключевое событие. Проверять в воскресной сводке.
- Каждое воскресенье (с 20.12, решение владельца): короткая панель нейронок, 10 вопросов × ChatGPT + Copilot → `ops/data/llm-answers/ГГГГ-ММ-ДД/`. Полный замер (31 вопрос) раз в месяц, следующий ~04.01.

## Открытые вопросы владельцу
- Ответы на вопросы 1–9 из `ops/specs/TASK-0002.md` (спорные утверждения о fleet, гарантиях, статусе, два телефона).
- Вопросы к TASK-0017, TASK-0005, TASK-0008 перечислены в разделах «Риски и вопросы к владельцу» своих ТЗ.

## На 08.12.2026 (решение владельца 07.12: «сегодня выпускаем, остальное завтра»)
- TASK-0008 производительность (ТЗ готово, решения владельца в конце ТЗ).
- Мелкие правки: cookie-баннер «best experience»; статус в подвале «Registered Commercial Entity» vs «Registered Business Entity» — спросить владельца; rel="noopener" у WhatsApp на главной; About в меню подстраниц на 1280/1440 (сейчас только от 1536).
- «SPECIALISED EXPO BELGRADE 2027» в видимом тексте главной — ждёт решения владельца.
- Проверка индексации 4+1 новых страниц (GSC/Bing), llms.txt Content-Type и /about редирект на проде.
- Google Business Profile создан, не подтверждён — нужен реальный адрес (юр. адрес из APR или фактический); фейковый адрес не используем.

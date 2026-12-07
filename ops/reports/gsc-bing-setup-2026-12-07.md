# TASK-0004: подключение Google Search Console и Bing Webmaster (2026-12-07, Claude через Chrome владельца)

## Google Search Console
- Добавлен ресурс «префикс URL» https://www.belgradetransport.com/, подтверждён автоматически HTML-файлом google4462e61760568065.html (не удалять).
- Ранее был только ресурс https://belgrade-bespoke-site.vercel.app/.
- Sitemap https://www.belgradetransport.com/sitemap.xml — «Успешно».
- Проверка URL главной (данные обхода 01.12.2026, до TASK-0002/0003): «URL нет в индексе: Страница является копией. Канонический вариант не выбран пользователем»; canonical Google = https://belgradetransport.com/ (тогда отдавался 307). Найдена ссылка с suurkaupungit.blogspot.com.
- Запрос индексации: 2 ошибки «повторите позже», с третьей попытки «Отправлен запрос на индексирование».

## Bing Webmaster Tools
- Импорт из GSC (OAuth выдавал владелец) не добавил сайт — 2 попытки.
- Добавлен вручную, подтверждён meta msvalidate.01 (TASK-0013, PR #6). Не удалять.
- Sitemap — Success, 1 URL. URL Submission: главная отправлена.

## Замер
- D+14 (21.12): GSC Проверка URL — проиндексирована, выбранный Google canonical = https://www.belgradetransport.com/. Bing — URL Inspection.
- D+28 (04.01.2027): показы в GSC/Bing, нейронки (TASK-0006).

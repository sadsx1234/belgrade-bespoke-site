# Журнал изменений сайта

Формат строки: дата публикации | TASK | PR | URL | тип правки | гипотеза | окно наблюдения (дней)


- 2026-12-07 | TASK-0002 | PR #3 | https://www.belgradetransport.com/ | техническое: статический HTML вместо React/Babel/Lucide (3 сегмента в HTML, vanilla JS), чистый `<head>` (один title/description, canonical, og:url/og:site_name, twitter:card), JSON-LD LocalBusiness, один h1 | краулеры без JS (Bing, GPTBot, PerplexityBot, ClaudeBot) читают текст и JSON-LD; Google индексирует без рендеринга | 14 / 28
- (дата публикации: уточнит владелец после merge; ветка готова 2026-12-07) | TASK-0003 | PR: номер после создания владельцем | https://www.belgradetransport.com/robots.txt, https://www.belgradetransport.com/sitemap.xml | техническое: sitemap.xml с заглушки `ваш-домен.com` на https://www.belgradetransport.com/ (lastmod 2026-12-07, без changefreq/priority); в robots.txt адрес Sitemap на www-домен без двойного слэша, правила доступа не менялись | корректный sitemap на канонический www-домен ускорит индексацию главной в Google и Bing (GSC «Страницы», Bing URL inspection) | 14

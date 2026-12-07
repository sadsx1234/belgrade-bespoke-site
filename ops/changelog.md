# Журнал изменений сайта

Формат строки: дата публикации | TASK | PR | URL | тип правки | гипотеза | окно наблюдения (дней)


- (дата публикации: уточнит владелец после merge; ветка готова 2026-12-07) | TASK-0002 | PR: номер после создания владельцем | https://www.belgradetransport.com/ | техническое: статический HTML вместо React/Babel/Lucide (3 сегмента в HTML, vanilla JS), чистый `<head>` (один title/description, canonical, og:url/og:site_name, twitter:card), JSON-LD LocalBusiness, один h1 | краулеры без JS (Bing, GPTBot, PerplexityBot, ClaudeBot) читают текст и JSON-LD; Google индексирует без рендеринга | 14 / 28

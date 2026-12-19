# Видимость belgradetransport.com в поиске (2026-12-19)

Проверка: Chrome владельца, google.com `hl=en&gl=rs`, топ-20, считаются только органические результаты (без рекламы и карт), позиция = место среди уникальных доменов. Выдача может быть персонализирована. После 7 запросов Google показал капчу (429), Bing — тоже; капчи не проходим, остальное — по Search Console.

## Индекс
- Google `site:` — **6 из 6** страниц (07.12 была 1). GSC «Индексирование»: 6 проиндексировано, 1 не проиндексирована: «Страница является копией, канонические версии, выбранные Google и пользователем, не совпадают».
- **Проблема:** Google показывает главную как `https://www.belgradetransport.com/index.html` (в GSC все 30 показов главной идут на /index.html, строки «/» нет). На сайте canonical везде `/`, внутренних ссылок на /index.html нет, но /index.html отдаёт 200 без редиректа. Скорее всего, «копия» — это `/`, а Google выбрал /index.html.
- Сниппет главной в `site:` ещё старый («EXPO 2027 Belgrade Logistics | VIP & Business Transport»), хотя на сайте title уже с брендом (TASK-0017) — Google не перечитал.

## Позиции в Google (19.12, сравнение с 07.12)
| Запрос | 07.12 | 19.12 | Страница |
|---|---|---|---|
| Belgrade Bespoke Logistics (бренд) | нет в топ-20 | **1** | /about/ |
| EXPO 2027 Belgrade transport | 5 | **1–6** (два прогона: 1 и 6) | /index.html |
| EXPO 2027 Belgrade chauffeur service | нет в топ-20 | **3** | /index.html, /about/ |
| VIP delegation transport Belgrade | нет в топ-10 | **7** | /index.html |
| belgradetransport | нет в топ-10 | нет в топ-20 | — (выдача про городской транспорт) |
| Belgrade airport transfer | нет в топ-10 | нет в топ-20 | — (beg.aero, transfers.rs, trip.com) |
| private driver Belgrade airport | — | нет в топ-20 | — (privatedriver.rs, transfersinbelgrade.com) |
| chauffeur service Belgrade, day trips from Belgrade private tour, delegation transport Serbia, long term car rental with driver Serbia, Belgrade minivan transfer | — | не проверено (капча) | |

## Search Console, 28 дней (данные по 17.12)
- Клики 1, показы 78, CTR 1,3 %, средняя позиция 17,1.
- Страницы: /index.html 30 показов (поз. 16,6, 1 клик); /expo-2027-transport/ 14 (8,4); /airport-transfer-belgrade/ 13 (25,5); /about/ 9 (13,7); /delegation-transport/ 6 (14,3); /day-trips-from-belgrade/ 6 (30,2).
- Запросы (14): belgrade transport 7 показов (поз. 40), belgrade airport transfer 5 (27), business transfer belgrade 3 (17), day tours from belgrade 2 (30), expo transport 1 (6), expo logistic 1 (8), wef 2027 chauffeur 1 (39) и др.

## Выводы
1. Индексация решена: все страницы в Google, бренд и EXPO-запросы в топе. Это эффект TASK-0002/0003/0009/0017.
2. Трафика пока почти нет: коммерческие запросы (airport transfer, chauffeur Belgrade) — позиции 25–70, там сильные конкуренты.
3. Ближайший технический шаг — убрать дубль /index.html (предложение: TASK-0019, редирект 308 /index.html → / через `vercel.json` `cleanUrls` или `redirects`, затем «Проверить исправление» в GSC).
4. Следующий замер: D+28 вместе с нейронками (~04.01.2027), повторить непроверенные запросы.

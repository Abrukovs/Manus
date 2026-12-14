# Ежедневный спортивный отчёт V2.0

Основные варианты в актуальном окне: **Ottawa Senators 2-way ML** при коэффициенте не ниже **1.57** и **Colorado Avalanche 2-way ML** при коэффициенте не ниже **1.69**. Оба рынка относятся к победителю матча с учётом овертайма и буллитов. Ставки условны: перед началом нужно подтвердить актуальную цену, составы и статус стартовых вратарей.

## Фактические границы окна

**Окно анализа:** с **14.12.2026 18:18 MSK** до **15.12.2026 18:18 MSK**.

Матч включается во временной пул, если его фактическое начало попадает в этот интервал. События 14 декабря до 18:18 MSK исключены. События 15 декабря после 18:18 MSK исключены. Событие ровно в 15.12.2026 18:18 MSK относится к правой границе только при заранее принятом включительном правиле; в этом отчёте для практического отбора используется начало **не позже 18:18 MSK**.

Предыдущая ошибка состояла в использовании другого окна, заканчивавшегося 15.12.2026 в 05:00 MSK. В этой версии граница перенесена на **18:18 MSK**.

### Отдельное правило для Friedsam—Korpatsch

Матч **Anna-Lena Friedsam — Tamara Korpatsch** относится к **15 декабря**, а не к 14 декабря. Если начало действительно подтверждено на **15.12.2026 18:00 MSK**, оно формально попадает внутрь нового окна и должно быть классифицировано как событие следующего календарного дня внутри окна. Однако проверяемые источники противоречат друг другу:

- TennisLive указывает 15.12.2026 16:30 по местному времени Limoges. Это соответствует 15.12.2026 18:30 MSK и находится за правой границей окна на 12 минут.
- JohnnyBet указывает 15.12 в 03:00 без часового пояса.
- NB-Bet указывает 14.12 в 03:00.
- Доступный официальный WTA Order of Play не дал в извлечённом содержимом подтверждённого времени этой пары.

Поэтому матч **не включён в рекомендации и не используется как основной или альтернативный выбор**. Он перечислен ниже как рассмотренное, но исключённое событие. Если официальный WTA Scores или Order of Play позднее подтвердит именно 15.12.2026 18:00 MSK, его временная классификация изменится на «внутри окна, событие 15 декабря», но текущий отчёт всё равно не публикует ставку без согласованного времени и рынка.

## Правило отбора

В основные варианты допускаются не более двух рынков из разных матчей. Коэффициент должен быть не ниже 1.50. Приоритет получают независимая вероятность выше 50%, согласованное направление нескольких источников и подтверждённый рынок. Value не является обязательным условием.

Коэффициенты приведены как доступный срез и могут измениться. Если цена опустилась ниже указанного порога, выбор аннулируется.

## Основные варианты

| № | Матч | Рынок | Коэффициент | Независимая оценка | Решение |
|---:|---|---|---:|---:|---|
| 1 | Buffalo Sabres — Ottawa Senators | Ottawa 2-way ML, с ОТ/буллитами | 1.55–1.57 | около 59–60% по независимым оценкам | Брать только от 1.57 |
| 2 | Utah Mammoth — Colorado Avalanche | Colorado 2-way ML, с ОТ/буллитами | около 1.69 | 59.1% Dimers; направление поддерживают ещё два источника | Брать от 1.69 при подтверждённом составе |

### 1. Ottawa Senators 2-way ML

**Матч:** Buffalo Sabres — Ottawa Senators, NHL, 14.12.2026 22:00 MSK.

**Рынок:** победа Ottawa с учётом овертайма и буллитов. Доступный диапазон — Ottawa -175…-182, то есть примерно 1.55–1.57. Основной порог — **не ниже 1.57**.

Ottawa имеет баланс 22–9–4 против 14–13–5 у Buffalo. Action Network давал Ottawa около -180. Dimers также фиксировал небольшой перевес Ottawa. Sportsgambler оценивал вероятность победы Ottawa в основное время примерно в 60%, а Dimers — вероятность победы Ottawa в 2-way ML около 59%.[11] [12] [13] [14]

**Статус:** основной вариант при цене от 1.57. При цене 1.55–1.56 направление остаётся рабочим, но рынок переносится в альтернативы из-за короткой цены.

**Риск:** доступная ML-цена близка к уровню, который требует примерно 63.7% вероятности при коэффициенте 1.57. Это снижает запас по цене. У Buffalo есть кадровые потери Samuelsson, Ostlund и Grzelcyk. У Ottawa вне игры Eklund и Foegele. Ellis ожидался стартовым вратарём Buffalo.[11]

**Тотал:** Over 5.5 около 1.71, Under 5.5 около 2.16. Тотал не выбран, поскольку конкретное правило расчёта букмекерского рынка не было подтверждено. В отчёте NHL-тотал считается с учётом ОТ и буллитов только там, где это прямо подтверждено правилами букмекера.

**3-way:** рынок за 60 минут не включён. Полный набор подтверждённых цен на Ottawa, ничью и Buffalo не получен.

### 2. Colorado Avalanche 2-way ML

**Матч:** Utah Mammoth — Colorado Avalanche, NHL, 15.12.2026 05:00 MSK.

**Рынок:** победа Colorado с учётом овертайма и буллитов. Ориентир Colorado около -145, то есть примерно **1.69**.

Dimers оценивал Colorado в 59.1% против 40.9% у Utah и прогнозировал счёт 3.6–2.9. Squawka давал прогноз 4–2 и называл Colorado около -145 справедливой ценой. SportsGambler также выбирал Colorado.[15] [16] [17]

**Статус:** основной вариант при цене от 1.69. Рекомендация имеет среднюю уверенность и требует небольшого объёма.

**Риск:** актуальные стартовые вратари и полный свежий список составов не подтверждены в доступных материалах. Линии, относящиеся к матчу 18.11.2026, не переносятся на игру 15 декабря.[15] [16]

**Тотал:** актуальная подтверждённая цена не найдена. Ставка не рассматривается.

**3-way:** рынок за 60 минут не подтверждён. Ставка не рассматривается.

## Альтернативы после основного выбора

### Хорошая короткая цена

**Ottawa Senators 2-way ML — 1.55–1.56.** Направление поддерживают Action Network, Dimers и Sportsgambler. Цена проходит формальный минимум 1.50, но ниже рабочего порога 1.57. Вариант оставлен как короткая цена, а не как отдельный третий основной выбор.[11] [12] [13] [14]

### Коэффициент выше 1.50 и независимая оценка выше 50%, но вариант исключён из двух основных

**Florida Panthers 2-way ML — около 1.72–1.74.** Dimers моделировал Florida с вероятностью 54.4% против 45.6% у Philadelphia. Отдельная computer projection давала счёт 4–3 в пользу Florida. Источники согласуются по направлению, но преимущество небольшое. Статус Tkachuk требовал повторной проверки, поэтому вариант оставлен альтернативой.[18] [19] [20] [21]

**Montreal Canadiens Under 6.5 — около 1.78.** Рынок имеет цену выше 1.50, но независимая оценка total не была согласована. Вариант допустим только после подтверждения, что конкретный букмекер включает ОТ и буллиты в расчёт тотала. Без такого подтверждения — пропуск.[22] [23] [24]

**Ottawa Senators 3-way regulation-only — ориентир около 1.90.** Независимая оценка Ottawa в основное время около 60% выше 50%, а цена выше 1.50. Вариант исключён из двух основных, поскольку оценка относится к победе в regulation, а полный 3-way рынок и все три цены не были согласованы. В 3-way рынке итог после 60 минут является ничьёй, если победитель определяется в ОТ или буллитах.[11] [12] [13]

**South Dakota State ML.** ESPN Analytics давал South Dakota State 99.0%, но фактическая цена ML не была опубликована. Поэтому условие коэффициента выше 1.50 не подтверждено, и вариант не является ставкой.[34] [35] [36]

## Теннис: рассмотренные матчи

| Матч | Время и классификация | Рынки | Статус |
|---|---|---|---|
| Anna-Lena Friedsam — Tamara Korpatsch, WTA 125 Limoges | 15.12; источники расходятся между 18:00, 18:30 MSK, 03:00 и датой 14.12 | Korpatsch ML 1.68–1.79; total 21.0/21.5 | Исключён из ставок и рекомендаций |
| Остальные матчи WTA/ITF, найденные в предыдущем пуле | Время и полный OOP одновременно не подтверждены | Часть фаворитов ниже 1.50; по остальным нет согласованного рынка и модели | Исключены |

### Anna-Lena Friedsam — Tamara Korpatsch

Официальная страница WTA подтверждает турнир Limoges 125 и участие Korpatsch, но доступный Order of Play не показал в извлечённом содержимом подтверждённое время этой пары.[1] [2] [3]

NB-Bet указывал Korpatsch 1.68 и Friedsam 2.06. TonyBet в поисковом сниппете показывал Korpatsch 1.79 и Friedsam 1.89. Там же были Over 21.0 за 1.72, Under 21.0 за 2.00, Over 21.5 за 1.82 и Under 21.5 за 1.88.[5] [8]

Korpatsch ведёт очные встречи 2–0, а по геймам — 24–13. Последняя указанная встреча завершилась 6–3, 6–4 в пользу Korpatsch.[6]

Тотал не используется. Средние значения NB-Bet составляют 21.9 гейма для матчей Friedsam и 20.1 для Korpatsch, а две очные встречи завершились ниже 20 геймов. Это конфликтующее основание для выбора Over или Under.[5] [6]

**Итог:** матч исключён из нового отчёта как ставочный кандидат. Причины — неподтверждённое официальное время, расхождение даты и времени в источниках, возможный выход за правую границу окна на 12 минут по наиболее конкретному расписанию, а также неполное подтверждение линии. Профили WTA помечали обеих теннисисток как Inactive на момент проверки.[7] [8]

## Хоккей: полный рассмотренный пул

Для хоккея применены разные правила рынков:

- **2-way ML** — победитель матча с учётом овертайма и буллитов.
- **3-way regulation-only** — результат после 60 минут. Если победитель определяется в овертайме или буллитах, расчётный исход 3-way — ничья.
- **Total** — используется только при подтверждённом правиле конкретного букмекера. В большинстве NHL-линий full-game total включает овертайм; расчёт гола в буллитах может зависеть от правил оператора, поэтому неподтверждённые тоталы исключены.

| Матч | Время MSK | Рассмотренные рынки | Итог |
|---|---:|---|---|
| Buffalo Sabres — Ottawa Senators | 14.12 22:00 | Ottawa 2-way 1.55–1.57; Over 5.5 около 1.71; Under 5.5 около 2.16; 3-way неполный | Основной выбор Ottawa от 1.57 |
| Florida Panthers — Philadelphia Flyers | 15.12 03:00 | Florida 2-way 1.72–1.74; Philadelphia около 2.14; total не подтверждён | Альтернатива, небольшой lean Florida |
| Edmonton Oilers — Montreal Canadiens | 15.12 03:30 | Montreal 2-way около 1.87; Edmonton около 1.95; Under 6.5 около 1.78; 3-way неполный | ML пропуск; Under только после проверки правила |
| Utah Mammoth — Colorado Avalanche | 15.12 05:00 | Colorado 2-way около 1.69; Utah около 2.25–2.30; total не подтверждён | Основной выбор Colorado от 1.69 |
| Vancouver Canucks — San Jose Sharks | 15.12 06:00 | San Jose около 1.47; Over 6.5 около 1.76; Under около 2.08 | Исключён: начало после 18:18 MSK, фаворит ниже 1.50 |
| KHL | 14–15.12 | Официальный календарь не дал подходящего подтверждённого пула | Матчи не включены |
| Liiga | 14–15.12 | Динамическая страница не дала одновременно линию, модель и новости составов | Матчи не включены |

### Florida Panthers — Philadelphia Flyers

**Время:** 15.12.2026 03:00 MSK. Официальная карточка NHL подтверждена.[15] [18]

Dimers оценивал Florida в 54.4% против 45.6% у Philadelphia и прогнозировал 3.2–3.0. InsidetheRink фиксировал Florida около -135…-138, то есть примерно 1.72–1.74. Tkachuk имел статус day-to-day, а Eller был out.[18] [19] [20]

**Решение:** альтернатива, а не основной выбор. Florida ML можно рассматривать от 1.72 только после проверки статуса Tkachuk. Total и 3-way исключены.

### Edmonton Oilers — Montreal Canadiens

**Время:** 15.12.2026 03:30 MSK.[16] [22]

FanDuel показывал Montreal -115, Edmonton -105 и total 6.5 с Over 2.04 и Under 1.78. SportsGambler также склонялся к Montreal. У Edmonton упоминался Hyman IR, у Montreal — Kreider IR.[22] [23] [24]

**Решение:** ML пропуск из-за близкой линии и отсутствия подтверждённого преимущества. Under 6.5 остаётся условной альтернативой только при подтверждении расчёта ОТ и буллитов конкретным букмекером. 3-way исключён из-за неполного рынка.

### Buffalo Sabres — Ottawa Senators

Описание и решение приведены в разделе основных вариантов. В 2-way рынке учитываются ОТ и буллиты. В 3-way рынке учитываются только 60 минут. Тотал не используется без подтверждённого settlement.

### Utah Mammoth — Colorado Avalanche

Описание и решение приведены в разделе основных вариантов. Источники сходятся по направлению на Colorado, но актуальные вратари и составы требуют проверки перед началом.

### Vancouver Canucks — San Jose Sharks

Матч начинается 15.12.2026 в 06:00 MSK. Это на 11 часов 42 минуты позже начала окна и после его правой границы 18:18 MSK. Даже без временного исключения San Jose ML около 1.47 ниже минимального коэффициента. Матч не рассматривается.

## Баскетбол: полный рассмотренный пул

Для NBA и NCAA **ML** означает победителя с учётом овертайма. **Full-game total** обычно включает овертайм, но окончательное settlement проверяется по правилам конкретного букмекера. Для баскетбола не применяются хоккейные правила ничьей после 60 минут.

| Матч | Время MSK | Рынки и оценки | Итог |
|---|---:|---|---|
| Toronto Raptors — Charlotte Hornets | 15.12 00:00 | ESPN Predictor TOR 56.5%; DraftKings total 212.5; ML цена не показана | Условный lean TOR, без ставки без цены |
| Brooklyn Nets — Detroit Pistons | 15.12 00:00 | ESPN Predictor DET 78.8%; spread DET -8.5; total 213.5; ML цена не показана | Исключён из-за статуса Cade Cunningham и отсутствия ML цены |
| Philadelphia 76ers — Orlando Magic | 15.12 00:00 | PHI ML около 1.78 по цене -128; predictor PHI 60.1%; total 210.5 | Условная альтернатива только после проверки составов |
| Southern Illinois — Little Rock | 15.12 01:00 | SIU ML 1.60; Little Rock 2.37; total 153.5 | Исключён: нет открытой независимой модели |
| Kansas — UConn | 15.12 04:00 | Kansas 2.03; UConn 1.81; total 149.5 | Исключён: нет открытой модели и полного injury snapshot |
| Gonzaga — Creighton | 15.12 06:00 | Gonzaga 1.81; Creighton 2.02; total 158.5 | Исключён по времени: начало после 18:18 MSK |
| Buena Vista — South Dakota State | 15.12 04:00 | South Dakota State 99.0% ESPN Predictor; цена ML не показана | Направление сильное, ставка без подтверждённой цены невозможна |
| Stetson — Cincinnati | 15.12 03:00 | Полный подтверждённый ML/total и модель не получены | Исключён |
| Charleston — Belmont | 15.12 03:30 | Полный подтверждённый ML/total и модель не получены | Исключён |
| Northwestern State — UT Martin | 15.12 03:00 | Линия, составы и модель не согласованы | Исключён |
| Minnesota — Utah, NBA | 15.12 05:00 | Covers: MIN +2.5, UTA -2.5, total 134.5; ML не опубликован | Исключён из рекомендаций |
| New Orleans Pelicans — Los Angeles Lakers | 15.12 06:00 | Начало после правой границы окна | Исключён по времени |

### NBA-матчи

**Toronto Raptors — Charlotte Hornets, 15.12 00:00 MSK.** ESPN Predictor давал Toronto 56.5%. DraftKings показывал total 212.5, но числовая ML цена в извлечённой карточке не отображалась. Матч оставлен как условный lean на Toronto без ставки до появления цены и финальных составов.[25] [26] [27]

**Brooklyn Nets — Detroit Pistons, 15.12 00:00 MSK.** ESPN Predictor давал Detroit 78.8%, а DraftKings показывал spread Detroit -8.5 и total 213.5. В injury snapshot отсутствовал Cade Cunningham, а также был указан Jalen Duren; у Brooklyn были вне игры Moritz Wagner и Nolan Traore. Из-за состава и отсутствия ML цены матч исключён.[28] [29] [30]

**Philadelphia 76ers — Orlando Magic, 15.12 00:00 MSK.** Цена Philadelphia -128 соответствует примерно 1.78. ESPN Predictor оценивал Philadelphia в 60.1%. У Philadelphia были заявлены потери Jaylen Brown, Dean Wade и Ariel Hukporti, а у Orlando — Franz Wagner, Paolo Banchero, Jonathan Isaac, Noah Penda и Izaiyah Nelson. Вариант оставлен альтернативой из-за кадровой дисперсии.[31] [32] [33]

**Washington Wizards — Boston Celtics, 15.12 03:30 MSK.** В доступном injury report Boston имел статус NOT YET SUBMITTED. Проверенные текущие ML и total отсутствовали. Матч исключён.[25] [26]

### NCAA men

**Southern Illinois — Little Rock, 15.12 01:00 MSK.** Линия составляла SIU 1.60, Little Rock 2.37, total 153.5. Открытая страница BetIQ сообщала, что moneyline-прогнозы доступны по подписке. Матч исключён из-за отсутствия открытой независимой модели.[34] [35] [36]

**Kansas — UConn, 15.12 04:00 MSK.** Линия составляла Kansas 2.03, UConn 1.81, total 149.5. Независимая открытая ML-модель и подтверждённый injury snapshot не получены. Матч исключён.[35] [36]

**Gonzaga — Creighton, 15.12 06:00 MSK.** Линия составляла Gonzaga 1.81, Creighton 2.02, total 158.5. Начало находится после правой границы окна, поэтому матч исключён по времени.[35] [36]

**Buena Vista — South Dakota State, 15.12 04:00 MSK.** ESPN Predictor оценивал South Dakota State в 99.0%. Цена ML не была показана. При появлении цены выше 1.50 направление стало бы кандидатом на проверку, но текущий отчёт не публикует ставку без фактического коэффициента.[34] [35] [36]

**Stetson — Cincinnati, 15.12 03:00 MSK; Charleston — Belmont, 15.12 03:30 MSK; Northwestern State — UT Martin, 15.12 03:00 MSK.** Матчи присутствуют в NCAA slate, но одновременно подтверждённые линии, составы и независимые модели не получены. Все три события исключены.[35] [36]

## Итог без ставки

Основные варианты ограничены двумя хоккейными 2-way ML: Ottawa от 1.57 и Colorado от 1.69. В теннисе ставок нет. Friedsam—Korpatsch не включён: он относится к 15 декабря, а его фактическое время противоречиво и по наиболее конкретному расписанию выходит за окно. В баскетболе нет рынка, который одновременно подтверждает коэффициент, независимую оценку и составы на уровне основных вариантов.

## Контроль перед ставкой

1. Проверить цену Ottawa и Colorado непосредственно перед началом.
2. Подтвердить стартовых вратарей и поздние изменения составов NHL.
3. Не смешивать 2-way ML с 3-way regulation-only.
4. Для хоккейного total проверить, включены ли ОТ и буллиты в settlement букмекера.
5. Для NBA и NCAA проверить, что full-game total включает ОТ по правилам выбранного оператора.
6. Для Friedsam—Korpatsch не использовать линию до официального подтверждения времени и актуального Order of Play.
7. Не использовать рынки с коэффициентом ниже 1.50, старые линии для другой даты или prediction markets вместо букмекерской линии.

## References

[1]: https://www.wtatennis.com/tournaments/1072/limoges-125/2026 "Официальная страница WTA Limoges 125 2026"
[2]: https://www.wtatennis.com/tournaments/1072/limoges-125/2026/order-of-play "Официальный WTA Order of Play"
[3]: https://wtafiles.wtatennis.com/pdf/draws/2026/1072/OP.pdf "WTA PDF Order of Play"
[4]: https://www.tennislive.net/wta/match/anna-lena-friedsam-VS-tamara-korpatsch/open-bls-de-limoges-limoges-2026/ "TennisLive: Friedsam — Korpatsch, расписание"
[5]: https://nb-bet.com/en/tennis/events/772782-anna-lena-fridzam-tamara-korpach-prognoz-na-match "NB-Bet: Friedsam — Korpatsch, статистика и линия"
[6]: https://stevegtennis.com/head-to-head/women/Anna_Lena_Friedsam/Tamara_Korpatsch/ "SteveG Tennis: очные встречи Friedsam — Korpatsch"
[7]: https://www.wtatennis.com/players/319091/anna-lena-friedsam "Официальный профиль Anna-Lena Friedsam"
[8]: https://www.wtatennis.com/players/319571/tamara-korpatsch "Официальный профиль Tamara Korpatsch"
[9]: https://johnnybet.com/app/betting-events/anna-lena-friedsam-tamara-korpatsch "JohnnyBet: Friedsam — Korpatsch"
[10]: https://tonybet.com/prematch/tennis/1010004-wta-125k-limoges-france-women-singles/12726066-friedsam-anna-lena-korpatsch "TonyBet: Friedsam — Korpatsch"
[11]: https://www.nhl.com/schedule/2026-12-14 "Официальный календарь NHL на 14 декабря 2026"
[12]: https://www.nhl.com/gamecenter/buf-vs-ott/2026/12/14/2026020531 "NHL Gamecenter: Buffalo — Ottawa"
[13]: https://www.actionnetwork.com/nhl/buffalo-sabres-vs-ottawa-senators-prediction-pick-nhl-odds-monday-december-14 "Action Network: Buffalo — Ottawa"
[14]: https://www.dimers.com/nhl/news/buffalo-sabres-vs-ottawa-senators-prediction-12-14-2026-ac "Dimers: Buffalo — Ottawa prediction"
[15]: https://www.nhl.com/gamecenter/uta-vs-col/2026/12/14/2026020534 "NHL Gamecenter: Utah — Colorado"
[16]: https://www.dimers.com/nhl/predictions/2026_77_col_uta "Dimers: Utah — Colorado prediction"
[17]: https://www.sportsgambler.com/betting-tips/ice-hockey/utah-mammoth-vs-colorado-avalanche-prediction-odds-2026-12-14/ "SportsGambler: Utah — Colorado"
[18]: https://www.nhl.com/gamecenter/fla-vs-phi/2026/12/14/2026020532 "NHL Gamecenter: Florida — Philadelphia"
[19]: https://www.espn.com/nhl/game/_/gameId/401892927/panthers-flyers "ESPN: Florida — Philadelphia"
[20]: https://insidetherink.com/nhl-game-preview-florida-panthers-at-philadelphia-flyers-with-line-combinations-12-14-2026/ "Inside the Rink: Florida — Philadelphia"
[21]: https://www.dimers.com/nhl/predictions/2026_77_phi_fla "Dimers: Florida — Philadelphia prediction"
[22]: https://www.nhl.com/gamecenter/edm-vs-mtl/2026/12/14/2026020533 "NHL Gamecenter: Edmonton — Montreal"
[23]: https://sportsbook.fanduel.com/hockey/nhl/edmonton-oilers-@-montreal-canadiens-36420791 "FanDuel: Edmonton — Montreal"
[24]: https://www.sportsgambler.com/betting-tips/ice-hockey/edmonton-oilers-vs-montreal-canadiens-prediction-odds-2026-12-14/ "SportsGambler: Edmonton — Montreal"
[25]: https://www.espn.com/nba/schedule "ESPN NBA schedule"
[26]: https://www.espn.com/nba/game/_/gameId/401910104/raptors-hornets "ESPN: Toronto — Charlotte"
[27]: https://sportsbook.draftkings.com/event/35183906 "DraftKings: Toronto — Charlotte"
[28]: https://www.espn.com/nba/game/_/gameId/401910105/nets-pistons "ESPN: Brooklyn — Detroit"
[29]: https://sportsbook.draftkings.com/event/35183907 "DraftKings: Brooklyn — Detroit"
[30]: https://www.espn.com/nba/bpi "ESPN Analytics Matchup Predictor"
[31]: https://www.espn.com/nba/game/_/gameId/401910106/76ers-magic "ESPN: Philadelphia — Orlando"
[32]: https://sportsbook.draftkings.com/event/35183908 "DraftKings: Philadelphia — Orlando"
[33]: https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-13_09_45PM.pdf "NBA Injury Report 13 декабря 2026"
[34]: https://www.espn.com/mens-college-basketball/game/_/gameId/401929435/buena-vista-s-dakota-st "ESPN: Buena Vista — South Dakota State"
[35]: https://www.espn.com/mens-college-basketball/schedule "ESPN NCAA men's schedule"
[36]: https://www.espn.com/mens-college-basketball/odds "ESPN NCAA men's odds"
[37]: https://betiq.teamrankings.com/college-basketball/predictions/moneyline/ "BetIQ: NCAA moneyline predictions"
[38]: https://www.espn.com/mens-college-basketball/game/_/gameId/401920957/s-illinois-little-rock "ESPN: Southern Illinois — Little Rock"
[39]: https://www.espn.com/mens-college-basketball/game/_/gameId/401909792/kansas-uconn "ESPN: Kansas — UConn"
[40]: https://www.espn.com/mens-college-basketball/game/_/gameId/401909498/gonzaga-creighton "ESPN: Gonzaga — Creighton"
[41]: https://www.nhl.com/gamecenter/edm-vs-mtl/2026/12/14/2026020533 "NHL Gamecenter: Edmonton — Montreal"

**Автор:** Manus AI

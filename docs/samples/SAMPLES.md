# VERSO 样本合集（自动生成，勿直接编辑）

> **FICTIONAL SAMPLE CONTENT — NOT REAL NEWS.** 以下全部为虚构的排版测试样本，事件、数字与引述均为编造，仅用于验证规格书 v1.3 的排版与交互。

源文件：`docs/samples/*.json`；校验脚本：`tools/check_samples.py`。长度单位：标题按字符，正文按英文词。

## 样本 1 · 普通日（North America）

版别：`North America` · 设备当前时间：Wed Dec 09, 2026 18:30 · 首页显示 13 条（24 小时内 13 条）

覆盖：普通条目、跨日续报条 + Earlier updates（含已退场的首发）、带 Follow-up 的旧续报、轻微勘误（原地）、重大反转勘误（新条 + 原卡 Corrected）、45 与 70 字符标题混排、Yesterday 分隔。

### `na-01` Senate passes bill requiring app stores to verify users’ ages

`17:45`

The Senate voted 61 to 38 on Wednesday to require Apple and Google to confirm the age of every new account on their app stores. Users under 16 would need a parent’s approval to download apps rated for older teens. Companies that fail to comply face fines of up to $50,000 per violation. The House passed a similar bill in October, but the two versions differ on how age data must be stored.

*If lawmakers reconcile the bills, the rules would take effect 18 months after signing. Several states already have their own age-check laws, which the federal bill would override.*

<sub>Wire Service A · Wire Service B</sub>

<sub>校验：headline 61 ok；facts 73 ok；context 28 ok</sub>

### `na-02` Rail unions ratify four-year contract, ending strike threat

`16:40`

After reaching a tentative deal hours before a national strike set for Wednesday, members of the 12 largest rail unions voted to ratify the contract with freight carriers, with 71% in favor. The agreement raises wages 22% over four years and guarantees seven paid sick days. Carriers had warned that a strike would halt about 40% of U.S. long-distance freight. Trains that were held back since Monday will resume full service by Friday.

<sub>Wire Service A · Business Daily</sub>

**Earlier updates**

- `Dec 8, 21:15` Unions and the six largest freight carriers reached a tentative agreement two hours before the strike deadline, after the Labor Department brought both sides back to the table.
- `Dec 7, 10:00` Twelve rail unions set a Dec. 9 strike date after contract talks collapsed over sick leave, raising the risk of the first national rail stoppage since 1992.

<sub>校验：headline 59 ok；facts 73 ok；node 28 ok；node 27 ok</sub>

### `na-03` Blizzard shuts I-90 across three Midwest states

`15:20`

A storm that dropped up to 26 inches of snow closed Interstate 90 from eastern South Dakota to western Wisconsin on Wednesday afternoon. State police reported more than 300 stranded vehicles and two deaths. About 180,000 homes and businesses lost power. Forecasters expect winds above 50 miles per hour to keep roads closed until at least Thursday evening. Schools in 40 districts will stay closed.

<sub>Weather Service · Wire Service B</sub>

<sub>校验：headline 47 ok；facts 65 ok</sub>

### `na-04` Canada has no plan to tax U.S. steel, contrary to earlier report

`14:10 · Correction`

Earlier reports that Canada would impose 25% tariffs on U.S. steel from January were incorrect. Canada’s finance ministry said on Wednesday that the measure, described in a leaked draft, had been rejected by cabinet last week and was never adopted. No new tariffs on U.S. steel are planned. Shares of Canadian steelmakers, which rose this morning on the report, gave back most of their gains.

<sub>Government Statement · Business Daily</sub>

<sub>校验：headline 64 ok；facts 65 ok</sub>

### `na-05` Mortgage rates fall to 5.9%, lowest since early 2023

`13:05`

The average 30-year fixed mortgage rate fell to 5.9% this week from 6.1% a week earlier, according to Freddie Mac. It is the first time rates have been below 6% in nearly four years. Applications to refinance rose 18% from the previous week. Home sales remain about 15% below their 2021 peak, as many owners are reluctant to give up older, cheaper loans.

<sub>Lender Survey · Industry Group</sub>

<sub>校验：headline 52 ok；facts 63 ok</sub>

### `na-06` FDA approves first once-a-year injection to prevent HIV infection

`12:30`

The Food and Drug Administration approved a yearly injection that prevents HIV infection in adults and teenagers who weigh at least 77 pounds. In two clinical trials with about 5,000 participants, the shot cut new infections by 96% compared with daily pills. The drugmaker set a list price of $28,000 per dose. Current preventive options require a pill every day or a shot every two months.

*Public health officials say missed doses are the main reason prevention fails. A once-a-year shot could reach people who struggle to visit a clinic often.*

<sub>Regulator Statement · Health Journal</sub>

<sub>校验：headline 65 ok；facts 66 ok；context 25 ok</sub>

### `na-07` House committee advances federal data privacy bill in 34–20 vote

`11:05 · Correction`

The House Energy and Commerce Committee voted 34 to 20 to send a national data privacy bill to the full House. The bill would let consumers see, correct and delete data that companies hold about them, and would ban the sale of location data without consent. It would replace most state privacy laws. A floor vote is not expected before February.

This story was corrected to fix the committee vote count, which was 34 to 20, not 32 to 22.

<sub>Policy Journal · Wire Service B</sub>

<sub>校验：headline 64 ok；facts 61 ok</sub>

### `na-08` Mexico’s central bank cuts its key rate to 6.25%

`09:50`

Banco de México lowered its benchmark interest rate by a quarter point to 6.25% on Wednesday, its sixth cut this year. The bank said inflation had slowed to 3.4% in November, close to its 3% target. Two of five board members voted to hold rates steady, citing the peso’s 6% fall against the dollar since September. The next decision is due in February.

<sub>Central Bank Statement · Wire Service A</sub>

<sub>校验：headline 48 ok；facts 64 ok</sub>

### `na-09` Canada to impose 25% tariffs on U.S. steel from January

`08:20 · Corrected`

Canada plans to impose a 25% tariff on steel imported from the United States starting Jan. 1, according to a draft government document seen by reporters. The measure would cover about $9 billion of annual imports and is described as a response to U.S. duties on Canadian aluminum. The finance ministry declined to comment on the document. Shares of Canadian steelmakers rose about 4% in early trading.

<sub>Business Daily</sub>

<sub>校验：headline 55 ok；facts 67 ok</sub>

### `na-10` NASA delays crewed lunar flyby to 2027 after heat shield tests

`07:15`

NASA pushed back its next crewed mission around the moon from September 2026 to the spring of 2027. Engineers found that the capsule’s heat shield lost more material than expected in recent tests that simulated re-entry. The agency said the four astronauts assigned to the mission will remain the same. The delay also moves the planned lunar landing to no earlier than 2029.

<sub>Agency Statement · Science Journal</sub>

<sub>校验：headline 62 ok；facts 63 ok</sub>

**—— YESTERDAY ——**

### `na-11` Toronto transit workers approve contract, averting Friday walkout

`22:40`

Members of the union representing about 10,000 Toronto transit workers voted 64% in favor of a three-year contract on Tuesday night. The deal includes raises of 3.5% a year and limits on the use of contractors for maintenance work. A strike would have shut down the city’s subways, buses and streetcars, which carry about 1.6 million riders on a typical weekday.

<sub>Public Broadcaster · Metro Daily</sub>

<sub>校验：headline 65 ok；facts 61 ok</sub>

### `na-12` Rail unions and carriers reach tentative deal hours before strike

`21:15 · Follow-up`

Two days after talks collapsed, the 12 largest rail unions and six freight carriers reached a tentative agreement about two hours before a midnight strike deadline. Labor Department mediators brought both sides back on Monday. The deal adds seven paid sick days, the main sticking point. Union members still must vote on it, and carriers said they would keep holding back hazardous cargo until the vote.

<sub>Wire Service A · Wire Service B</sub>

**Earlier updates**

- `Dec 7, 10:00` Twelve rail unions set a Dec. 9 strike date after contract talks collapsed over sick leave, raising the risk of the first national rail stoppage since 1992.

<sub>校验：headline 65 ok；facts 66 ok；node 27 ok</sub>

### `na-13` Los Angeles approves $2.1 billion to bury 400 miles of its power lines

`19:30`

The Los Angeles City Council voted 13 to 2 on Tuesday to move about 400 miles of overhead power lines underground in neighborhoods at high risk of wildfire. The work will take 12 years and will be paid for through a monthly charge of about $4 on household electricity bills. Officials said downed lines caused three of the city’s ten most destructive fires since 2000.

<sub>Regional Daily</sub>

<sub>测试意图：长标题（恰好 70 字符硬上限，故意）</sub>

<sub>校验：headline 70 warn（故意）；facts 65 ok</sub>

■

---

## 样本 02 · 大事扎堆日（Global）

版别：`Global` · 设备当前时间：Wed Dec 09, 2026 18:30 · 首页显示 25 条（24 小时内 25 条）

覆盖：20+ 条（窗口内 25 条）；同一事件首报 + 四次续报（中间续报同时带 Follow-up 与 Earlier updates）；一张满载长卡（gl-04）；轻微勘误原地改；40 字符短标题与 70 字符长标题混排；长短占位信源混排；跨日 Yesterday；窗口外条目被排除。

### `gl-01` EU leaders agree on €90 billion joint defense fund

`18:10`

Leaders of the 27 European Union countries agreed early on Wednesday evening to borrow €90 billion jointly to buy air defense systems, ammunition and drones over four years. Hungary and Slovakia abstained but did not block the deal. The money will be raised through bonds backed by the EU budget, the second time the bloc has borrowed together at this scale after the pandemic recovery fund.

*Joint borrowing has been resisted for years by the Netherlands and Austria, which dropped their objections in October after the fund was limited to purchases from European producers.*

<sub>Council Statement · Wire Service A</sub>

<sub>校验：headline 50 ok；facts 66 ok；context 28 ok</sub>

### `gl-02` Oil falls 4% after OPEC+ agrees to raise output in February

`17:45`

Brent crude fell 4% to $61.80 a barrel on Wednesday after the OPEC+ group of oil producers agreed to add 400,000 barrels a day to supply from February. Saudi Arabia and the United Arab Emirates will provide most of the increase. Analysts said the decision signals that the group is prioritizing market share over prices, which have fallen about 15% since September.

<sub>Wire Service A · Energy Journal</sub>

<sub>校验：headline 59 ok；facts 62 ok</sub>

### `gl-03` Brazil’s Senate exempts workers under 5,000 reais from income tax

`17:20`

Brazil’s Senate voted 61 to 12 on Wednesday to exempt workers earning up to 5,000 reais a month from income tax, about two thirds of the formal workforce. The lost revenue, estimated at 26 billion reais a year, will be offset by a minimum tax of 10% on people earning more than 600,000 reais a year. The changes take effect in January.

<sub>Senate Record · Business Daily</sub>

<sub>校验：headline 65 ok；facts 62 ok</sub>

### `gl-04` Japan raises quake death toll to 14 as bullet trains resume service

`16:05`

After a magnitude 7.1 earthquake and tsunami hit northeastern Japan on Wednesday and halted bullet trains north of Tokyo, the government raised the death toll to 14 and said service had resumed at reduced speed. Rescuers recovered three more bodies from collapsed houses in Iwate prefecture, and officials said 11 people are still missing. About 9,000 people remain in evacuation centers and 31,000 homes are without water, down from 48,000 at midday. Engineers found cracks in two highway bridges near Kamaishi, which will stay closed for at least a week. The meteorological agency warned of strong aftershocks for several days and urged residents not to return to damaged homes. Schools across Iwate will stay closed until Monday.

*The quake was the strongest to hit the region since 2011, when a magnitude 9.0 earthquake and tsunami killed more than 18,000 people. Stricter building codes and higher seawalls built since then are widely credited with limiting damage along the coast this time.*

<sub>Government Statement · Public Broadcaster</sub>

**Earlier updates**

- `12:40` The government raised the death toll to 11 after rescuers found five bodies in two collapsed wooden houses in Iwate. About 12,000 people were in evacuation centers, and 48,000 homes were without running water.
- `09:15` Japan lifted all tsunami warnings for Iwate and Miyagi after the sea level returned to normal. The death toll rose to six, most of the 87 injured were hurt by falling objects, and the Onagawa nuclear plant reported no abnormalities after inspections of its cooling systems and spent fuel pools.
- `06:10` Tsunami waves of up to 1.3 meters reached the Iwate coast about 40 minutes after the quake, flooding low-lying streets in three fishing towns. The government confirmed the first two deaths, both in the city of Kamaishi, and said 23 people had been injured.
- `03:40` A magnitude 7.1 earthquake struck off northeastern Japan at 12:20 local time. A tsunami warning was issued for Iwate and Miyagi prefectures, and bullet trains north of Tokyo were halted while tracks were inspected.

<sub>测试意图：满载长卡：核心事实近 120 词 + 背景近 45 词 + 4 个时间线节点（其中两个 45–50 词），用于测试超一屏展开与视口上推</sub>

<sub>校验：headline 67 warn（故意）；facts 117 warn（故意）；context 43 ok；node 34 ok；node 50 ok；node 44 ok；node 35 ok</sub>

### `gl-05` UN climate talks run into overtime over wording on coal phase-out

`15:50`

Negotiators at the UN climate conference in Belém failed to agree on a final text by Wednesday’s scheduled close, with talks expected to continue through Thursday. A group of 80 countries wants the agreement to set a date for ending new coal power plants. India, Indonesia and several Gulf states have rejected any fixed date, and the current draft refers only to a transition “in line with national circumstances.”

<sub>Wire Service B · Climate Journal</sub>

<sub>校验：headline 65 ok；facts 70 ok</sub>

### `gl-06` Taiwan’s central bank holds rates steady

`15:30`

Taiwan’s central bank kept its benchmark rate at 2% on Wednesday, the sixth consecutive meeting without a change. The bank raised its growth forecast for next year to 3.4%, citing strong exports of servers and chips, and said inflation of about 1.8% left no reason to cut. It also extended limits on mortgage lending for second homes for another six months.

<sub>Central Bank Statement</sub>

<sub>测试意图：短标题（40 字符，低于 45 软下限，故意）</sub>

<sub>校验：headline 40 warn（故意）；facts 61 ok</sub>

### `gl-07` India passes law capping airfares on its busiest domestic routes

`14:55`

India’s parliament approved a bill on Wednesday allowing the aviation ministry to cap ticket prices on the 30 busiest domestic routes during festivals and emergencies. Airlines would have to keep at least half of seats on those routes below the cap. Carriers said the rule would reduce flights at peak times. Fares between Delhi and Mumbai tripled during October’s Diwali season.

<sub>Parliament Record · Business Daily</sub>

<sub>校验：headline 64 ok；facts 61 ok</sub>

### `gl-08` Kenya and Ethiopia sign deal to share power from new Nile dam

`14:20`

Kenya will buy up to 400 megawatts of electricity from Ethiopia’s Grand Renaissance Dam for 25 years under an agreement signed in Addis Ababa on Wednesday. Power will flow over a high-voltage line that opened in 2022 and is currently used at about half its capacity. Kenya said the deal would let it close two diesel plants and cut its electricity costs by about 8%.

<sub>Government Statement · Wire Service A</sub>

<sub>校验：headline 61 ok；facts 65 ok</sub>

### `gl-09` Global chip sales rise 18% in November, led by AI servers

`13:40`

Worldwide semiconductor sales reached $68 billion in November, 18% more than a year earlier, according to an industry association. Sales of memory chips used in AI data centers grew 41%, while chips for phones and personal computers rose 3%. The association raised its forecast for the full year to $760 billion and said demand from carmakers remained weak for a second year.

<sub>Industry Group · Business Daily</sub>

<sub>校验：headline 57 ok；facts 62 ok</sub>

### `gl-10` Spain’s government survives confidence vote by four seats

`13:05`

Spain’s minority government won a confidence vote 178 to 172 on Wednesday, with the support of Basque and Catalan regional parties. The prime minister called the vote after parliament rejected next year’s budget in November. The government will now extend this year’s budget into 2027. Opposition parties said they would file a censure motion in the spring if the budget is not passed by then.

<sub>Wire Service B · Policy Journal</sub>

<sub>校验：headline 57 ok；facts 65 ok</sub>

### `gl-25` Japan raises quake death toll to 11 as rescue work continues

`12:40 · Follow-up`

After Wednesday’s magnitude 7.1 earthquake off northeastern Japan, the government raised the death toll to 11 when rescuers found five bodies in two collapsed wooden houses in Iwate prefecture. About 12,000 people were in evacuation centers, and 48,000 homes were without running water. The defense ministry sent 3,000 troops to help with the search, and bullet trains north of Tokyo remained halted.

<sub>Government Statement · Wire A</sub>

**Earlier updates**

- `09:15` Japan lifted all tsunami warnings for Iwate and Miyagi after the sea level returned to normal. The death toll rose to six, most of the 87 injured were hurt by falling objects, and the Onagawa nuclear plant reported no abnormalities after inspections of its cooling systems and spent fuel pools.
- `06:10` Tsunami waves of up to 1.3 meters reached the Iwate coast about 40 minutes after the quake, flooding low-lying streets in three fishing towns. The government confirmed the first two deaths, both in the city of Kamaishi, and said 23 people had been injured.
- `03:40` A magnitude 7.1 earthquake struck off northeastern Japan at 12:20 local time. A tsunami warning was issued for Iwate and Miyagi prefectures, and bullet trains north of Tokyo were halted while tracks were inspected.

<sub>校验：headline 60 ok；facts 62 ok；node 50 ok；node 44 ok；node 35 ok</sub>

### `gl-11` South Korea’s exports grow for a 14th straight month

`12:30`

South Korea’s exports rose 9.6% in November from a year earlier to $63 billion, the trade ministry said, driven by semiconductors and ships. Chip exports alone grew 32%. Exports to the United States fell 4% as a 15% tariff on cars took effect, while shipments to Southeast Asia rose 12%. The trade surplus was $8.1 billion, the largest for November on record.

<sub>Trade Ministry Data · Wire A</sub>

<sub>校验：headline 52 ok；facts 62 ok</sub>

### `gl-12` Australia bans single-use plastic cutlery and bags from July

`11:50`

Australia will ban single-use plastic cutlery, plates, straws and lightweight shopping bags nationwide from July 1, the environment minister said on Wednesday. Most states already have partial bans, but rules differ and enforcement is uneven. Businesses that break the rules will face fines of up to A$50,000. Hospitals and care homes will be exempt from the ban on straws. Shops have until July to use up existing stock.

<sub>Wire A</sub>

<sub>校验：headline 60 ok；facts 68 ok</sub>

### `gl-13` Argentina’s monthly inflation slows to 1.9%, lowest in six years

`11:10 · Correction`

Consumer prices in Argentina rose 1.9% in November from October, the statistics agency said on Wednesday, the slowest monthly pace since 2020. Annual inflation fell to 27%, from 211% two years ago. Food prices rose 1.2%, while regulated prices for electricity and gas rose 4.5% as subsidies were reduced. The central bank kept its key rate unchanged at 29%. The figure was below the 2.2% forecast by economists.

This story was corrected to fix the monthly inflation figure, which was 1.9%, not 2.1%.

<sub>Statistics Agency · Wire Service A</sub>

<sub>校验：headline 64 ok；facts 68 ok</sub>

### `gl-14` Chile opens the world’s largest lithium refinery in Antofagasta

`10:20`

Chile’s state copper company and a South Korean battery maker opened a lithium refinery in the northern city of Antofagasta on Wednesday that can produce 120,000 tons of lithium carbonate a year, the largest such plant in operation. The $3.2 billion project gives Chile control of more of the processing that is now done mostly in China. Full production is expected by 2028.

<sub>Company Statement · Business Daily</sub>

<sub>校验：headline 63 ok；facts 63 ok</sub>

### `gl-15` Japan lifts tsunami warnings after quake off northeastern coast

`09:15 · Follow-up`

After Wednesday’s magnitude 7.1 earthquake sent tsunami waves onto the Iwate coast, Japan lifted all tsunami warnings in the morning as sea levels returned to normal. The government said six people had died and 87 were injured, most of them by falling objects. The Onagawa nuclear plant showed no abnormalities. Bullet trains north of Tokyo remain suspended while engineers inspect tracks and bridges. Around 40,000 people spent the night in evacuation centers.

<sub>Government Statement · Public Broadcaster</sub>

**Earlier updates**

- `06:10` Tsunami waves of up to 1.3 meters reached the Iwate coast about 40 minutes after the quake, flooding low-lying streets in three fishing towns. The government confirmed the first two deaths, both in the city of Kamaishi, and said 23 people had been injured.
- `03:40` A magnitude 7.1 earthquake struck off northeastern Japan at 12:20 local time. A tsunami warning was issued for Iwate and Miyagi prefectures, and bullet trains north of Tokyo were halted while tracks were inspected.

<sub>校验：headline 63 ok；facts 72 ok；node 44 ok；node 35 ok</sub>

### `gl-16` China’s factory prices fall for a 27th month as demand stays weak

`08:00`

Prices charged by Chinese factories fell 2.3% in November from a year earlier, the statistics bureau said, the 27th consecutive monthly decline. Consumer prices rose 0.2%. Economists said intense competition in cars, solar panels and steel continued to push prices down despite government calls to end price wars. The figures increase pressure on Beijing to announce more stimulus at its economic planning meeting next week.

<sub>Statistics Bureau · Wire Service A</sub>

<sub>校验：headline 65 ok；facts 65 ok</sub>

### `gl-17` Nigeria’s naira steadies after central bank sells $2 billion

`06:30`

Nigeria’s currency rose 3% against the dollar on Wednesday after the central bank sold $2 billion to banks in a special auction, its largest intervention this year. The naira had lost 11% since October as oil output fell and foreign investors withdrew. The bank said its reserves of $38 billion were sufficient and that it would hold further auctions if needed.

<sub>Central Bank Statement · Business Daily</sub>

<sub>校验：headline 60 ok；facts 61 ok</sub>

### `gl-26` Japan confirms first quake deaths as tsunami floods coastal towns

`06:10 · Follow-up`

Tsunami waves of up to 1.3 meters reached the coast of Iwate prefecture about 40 minutes after a magnitude 7.1 earthquake struck offshore on Wednesday, flooding low-lying streets in three fishing towns. The government confirmed two deaths in the city of Kamaishi and said 23 people had been injured. Tsunami warnings remain in place for Iwate and Miyagi, and bullet trains are still halted.

<sub>Government Statement · Public Broadcaster</sub>

**Earlier updates**

- `03:40` A magnitude 7.1 earthquake struck off northeastern Japan at 12:20 local time. A tsunami warning was issued for Iwate and Miyagi prefectures, and bullet trains north of Tokyo were halted while tracks were inspected.

<sub>校验：headline 65 ok；facts 64 ok；node 35 ok</sub>

### `gl-18` Magnitude 7.1 earthquake strikes off northeastern Japan

`03:40 · Follow-up`

A magnitude 7.1 earthquake struck off the coast of northeastern Japan at 12:20 local time on Wednesday, the Japan Meteorological Agency said. A tsunami warning was issued for Iwate and Miyagi prefectures, with waves of up to three meters expected. Bullet train service north of Tokyo was halted. There were no immediate reports of deaths or serious damage. The agency warned of strong aftershocks for a week.

<sub>Meteorological Agency · Public Broadcaster</sub>

<sub>校验：headline 55 ok；facts 68 ok</sub>

### `gl-19` Philippines evacuates 200,000 as typhoon nears Luzon

`01:30`

Authorities in the Philippines moved more than 200,000 people to evacuation centers on Wednesday as a typhoon with winds of 185 kilometers an hour approached the northern island of Luzon. The storm is expected to make landfall early Thursday. Schools and government offices in 14 provinces were closed, and 120 domestic flights were canceled. It is the 21st storm to hit the country this year.

<sub>Disaster Agency · Wire Service B</sub>

<sub>校验：headline 52 ok；facts 65 ok</sub>

### `gl-20` New Zealand will raise the pension age to 67 by 2040

`00:20`

New Zealand will gradually raise the age at which people can receive the state pension from 65 to 67, starting in 2032 and finishing in 2040, the finance minister said. The change will save about NZ$2.5 billion a year once complete. People born before 1967 will not be affected. The pension, paid to everyone regardless of income, costs about 5% of national output.

<sub>Government Statement</sub>

<sub>校验：headline 52 ok；facts 63 ok</sub>

**—— YESTERDAY ——**

### `gl-21` U.S. Supreme Court agrees to hear challenge to emergency tariff powers

`22:45`

The U.S. Supreme Court said on Tuesday it would decide whether a 1977 emergency powers law allows the president to impose tariffs without a vote in Congress. Lower courts have split on the question. Arguments will be heard in March, with a decision expected by the end of June. Tariffs imposed under the law currently cover about $900 billion of annual imports.

<sub>Court Order · Wire Service A</sub>

<sub>测试意图：长标题（恰好 70 字符硬上限，故意）</sub>

<sub>校验：headline 70 warn（故意）；facts 62 ok</sub>

### `gl-22` Mexico City water reserves fall to their lowest level on record

`21:00`

The reservoirs that supply about a quarter of Mexico City’s water fell to 27% of capacity on Tuesday, the lowest level since records began in 1994, the national water agency said. The agency will reduce pressure in 300 neighborhoods at night from next week. Rainfall in the region this year was 40% below average, the third dry year in a row.

<sub>Water Agency · Metro Daily</sub>

<sub>校验：headline 63 ok；facts 61 ok</sub>

### `gl-23` Germany approves €100 billion plan to renew its rail network

`19:20`

Germany’s parliament approved a plan on Tuesday to spend €100 billion over ten years repairing tracks, bridges and signals, funded by borrowing exempt from the country’s debt limit. The state railway says a third of its network is in poor condition, and only 62% of long-distance trains ran on time this year. Major lines will close for months at a time during repairs.

<sub>Parliament Record · Wire Service B</sub>

<sub>校验：headline 60 ok；facts 63 ok</sub>

■

---

## 样本 03 · 平淡日（Europe）

版别：`Europe` · 设备当前时间：Sun Dec 13, 2026 10:00 · 首页显示 5 条（24 小时内 3 条）

覆盖：24 小时内仅 3 条（周日上午，1 条今天 + 2 条 Yesterday）→ 在 72 小时回溯上限内补足到 5 条，出现第二个日期分隔 `Dec 11`；第 6 条不应出现；非数字类轻微勘误（名称写错，eu-01）；列表在 ■ 处安静结束。

### `eu-01` Swiss voters back plan to extend rail tunnel under the Alps

`08:20 · Correction`

Swiss voters approved a 4.6 billion franc expansion of the Lötschberg rail tunnel in a national referendum on Sunday, with 58% voting in favor according to early projections. The project will add a second track to a 14-kilometer section that is currently single-track, allowing twice as many trains between Bern and Milan. Construction is expected to start in 2028 and take nine years.

This story was corrected to fix the name of the tunnel, which is the Lötschberg, not the Gotthard.

<sub>Public Broadcaster</sub>

<sub>校验：headline 59 ok；facts 64 ok</sub>

**—— YESTERDAY ——**

### `eu-02` Portugal’s parliament approves 2027 budget with a small surplus

`21:40`

Portugal’s parliament passed next year’s budget on Saturday, with the main opposition party abstaining. The government forecasts a surplus of 0.3% of national output, the fourth in a row, and debt falling below 90% of output for the first time since 2009. The budget lowers income tax for people under 35 and raises the minimum pension by 3.2% from January.

<sub>Parliament Record · Wire Service A</sub>

<sub>校验：headline 63 ok；facts 60 ok</sub>

### `eu-03` Norway sets record for electric cars at 97% of November sales

`14:10`

Electric cars made up 97% of new passenger cars sold in Norway in November, a record, the road traffic information council said on Saturday. Only 214 new petrol or diesel cars were registered in the month. Norway aims to sell only zero-emission new cars from 2025 and has nearly reached that goal through tax exemptions that will be phased out gradually from next year.

<sub>Industry Data</sub>

<sub>校验：headline 61 ok；facts 64 ok</sub>

**—— DEC 11 ——**

### `eu-04` ECB keeps rates unchanged and signals no cut before spring

`18:00`

The European Central Bank kept its deposit rate at 2% on Thursday, the fifth meeting in a row without a change. The bank said inflation in the euro area, at 2.1% in November, was close to its target and that growth of about 1.2% next year did not call for lower rates. Its president said a cut before the spring was unlikely.

<sub>Central Bank Statement · Business Daily</sub>

<sub>校验：headline 58 ok；facts 62 ok</sub>

### `eu-05` Poland opens its first offshore wind farm in the Baltic Sea

`09:30`

Poland’s first offshore wind farm began supplying electricity on Thursday from 76 turbines about 23 kilometers off the coast near Łeba. At full output, the 1.1 gigawatt farm can supply about 1.5 million homes. Poland generates about 55% of its power from coal and plans to build 18 gigawatts of offshore wind by 2040 to cut its emissions and its reliance on imported gas.

<sub>Company Statement · Wire Service B</sub>

<sub>校验：headline 59 ok；facts 64 ok</sub>

■

---

# South America Redux roadmap

This page records the split edition through v0.8.0. For work specific to this branch, see [Vanilla-border design and verification](no-border-changes.md).

## 0.8.0 narrative and continuity update

The repository is the canonical source. Tag v0.7.1 records the imported local baseline, including its companion mod, validation fixtures, and release history. The launcher's existing mod name remains the save identity, and the metadata version marks the release.

The Central Railway now uses the train event art and names the applied rewards for Lima and Junín–Pasco. The Pastaza result notices use the affected state as their placement and show the original rewards as already applied. The Pacific Coast Dispute gives Chile a choice between Antofagasta and Tarapacá, taking the current territorial owner and political outcome into account. [Pacific dispute design and checks](pacific-dispute.md) · [1861 campaign audit](campaign-audit.md)

## 0.7.1 terrain adjustment

Potosí starts with the vanilla Andes terrain trait and drops the flat +4 Infrastructure from Routes to the Mining Highlands. The starting maize farm and the later railway reward remain part of the regional balance changes.

Serra do Mar applies −10% Infrastructure Construction Efficiency in Rio de Janeiro, São Paulo, Paraná, and Santa Catarina. These game states represent the main coastal escarpment between Rio and northern Santa Catarina. Victoria 3 applies the modifier to the whole state region. [IBGE terrain study](https://www.ibge.gov.br/biblioteca/visualizacao/livros/liv102023.pdf) · [Paraná geomorphology atlas](https://www.iat.pr.gov.br/sites/agua-terra/arquivos_restritos/files/documento/2020-04/atlas_geomorforlogico_parana_2006.pdf)

Victoria 3 1.15.2 confirmed all four Serra do Mar assignments and Andes-only terrain in Potosí on a fresh start. A copy of a 0.7.0 campaign advanced from 1 April to 1 May and received the same terrain assignments through a one-time monthly update. The package retains the launcher name South America Redux 0.7.0 so the game recognizes the mod in older saves. Its version field is 0.7.1. Geography validation covered 3,691 provinces and Tiger reported zero new findings against 0.7.0, with or without Regional Geography.

## 0.7.0 regional economy expansion

The existing South America Redux launcher entry was updated in place to 0.7.0 for Victoria 3 1.15.2. All 57 installed files match the staged package. The playset still selects Regional Geography and the original mod folder, and a verified 47-file copy of 0.6.0 is available for rollback. Use a fresh 1836 start for the new building history, and keep existing campaigns with their matching release if you want to preserve their original setup.

| Region | 1836 setup | Transport milestone |
| --- | --- | --- |
| Bolivia | Potosí converts one of its two tobacco levels to maize, keeps three gold mine levels, and gets +4 raw infrastructure. Antofagasta's port moves to Cobija. | Railways, a railway, and a gold mine in Potosí add 5 percentage points of market access price impact. |
| New Granada | Antioquia opens a gold mine with room for five levels. Cauca has two levels of gold potential as a proxy for the adjacent Chocó mining districts. Panama opens a port at Chagres. | Railways and a port are the prerequisites for Panama's +10% trade-capacity reward once the railway is built. Paddle Steamers and a level 2 Antioquia port grant +5 infrastructure to the Magdalena corridor. |
| Venezuela | Zulia opens a Maracaibo port and gets +10% coffee throughput. Miranda's main port moves to La Guaira. The Llanos ranching trait adds +10% throughput in the current broad Miranda state. Margarita uses its single arable slot for a livestock ranch. | Paddle Steamers and a trade center in Bolívar unlock +5 infrastructure for Lower Orinoco navigation. |
| Brazil | São Paulo starts with a level 1 port. Serra do Mar applies −10% construction efficiency to infrastructure buildings. Rio's main port moves to Guanabara and receives one coffee level from Bahia. Maranhão starts a cotton plantation alongside rice, and Grão-Pará opens a maize farm in its share of Amazonas. | The Santos–Jundiaí project requires Railways, a railway, and a level 2 port. It adds +10% state trade capacity. The Santa Catarina project requires Railways, a railway, a coal mine, and a port. It adds +10% coal mine throughput. |
| Pacific coast | The Humboldt Current adds +10% fishing-wharf throughput in ten coastal states. Los Ríos has a +5% transition trait, and Biobío starts with a wharf at Talcahuano. | Affected states retain their previous fishing caps. |

The placement of the river rewards follows the existing state boundaries. The construction, production, and trade multipliers are gameplay values. The fishing trait models the productive upwelling shared by the coastal fisheries. Santos has a modest 1836 port and earns its export gain when the rail crossing and port expansion are built. [Humboldt upwelling sites](https://www.cbd.int/decision/cop?id=13385) · [Santos Port Authority history](https://www.portodesantos.com.br/conheca-o-porto/historia-2/) · [Museo de Antofagasta on Cobija](https://www.museodeantofagasta.gob.cl/multimedia/sala-no-7-cobija-y-los-pioneros-del-desierto-de-atacama-1825-1866) · [Panama Canal Authority on the early routes](https://pancanal.com/en/early-plans/) · [Historical livestock on Margarita](https://bibliotecadigitalne.org/wp-content/uploads/2023/06/Jesus-Manuel-Subero_Origenes-de-la-Cultura-Margaritena-1999.pdf)

South America Redux now overrides the shared travel spline asset so Cobija, La Guaira, Rio, and Chagres have land anchors inside their working port provinces. A separate map overhaul that replaces this same file would need those four anchors merged.

### Windowless verification

The geography validator checked 3,691 provinces and 37 state regions differing from vanilla. The 1.15.2 engine accepted all six new journal definitions and the four port anchors. Tiger v1.19.0 reported 12 additions in each playset, all for the current engine's activation and outcome fields. The engine's automated test report contained only its header. The checks below use the actual saved campaign fields.

In the transport scenario, all six journals wrote their completion flags and added the named trait to the intended state. São Paulo had a railway and a level 1 port for the first two months. Its completion flag appeared only after the scenario expanded the port to level 2. Follow-up saves retained the rewards.

The table compares 1 April 1836 autosaves from separate observer runs with the same game version, Regional Geography order, and requested starting seed. Food percentages are the share below the mild-starvation threshold. The simulation can diverge once regional starting conditions differ.

| State | 0.6.0 | 0.7.0 |
| --- | --- | --- |
| Potosí | 80.1% mild starvation. 9.07 infrastructure available for 10.50 used. | 0% mild starvation. 11.09 infrastructure available for 10.50 used. The maize farm was essentially fully staffed. |
| Venezuelan West Indies | 74.5% mild starvation. | 1.4% mild starvation. The one-level ranch was fully staffed. |
| Grão-Pará's Amazonas | 68.8% mild starvation. | 0% mild starvation. The one-level maize farm was fully staffed. |
| Biobío | 16.4% mild starvation. | 0% mild starvation. The new wharf was fully staffed. |
| Antioquia | 6.6% mild starvation. | 16.0% mild starvation. The new gold mine was fully staffed. |
| Rio de Janeiro | 38.82 available infrastructure against 39.30 used. The port was fully staffed. | 37.55 available against 40.60 used. The port was about 91% staffed. |

The Santos port was at 5% staffing on 1 April in the final run, with much higher staffing in earlier attempts. Track port staffing alongside construction, local prices, and treasury costs before adjusting Santos or Rio again. Antioquia and mainland Venezuela showed enough April food-security variation to merit a longer campaign comparison. The displayed map paths, player tooltips, and late-campaign balance still need ordinary play. The engine continues to emit several 0.6.0 warnings, including the Buenos Aires port spline and four older Peru journal activation descriptions.

## Loreto–Pastaza acquisition verification in 0.7.0

A separate windowless test filed the claim while Loreto and Pastaza still had separate owners, then simulated the territorial transfers. The 1 February save had Peru's 22 provinces and Ecuador's 51 provinces with no acquisition reward. The transfer put all 73 provinces in one Peruvian state. The next monthly country check saved Peru's permanent +10 prestige modifier and one Amazon Administration modifier on the unified state. The state modifier gives +5 raw infrastructure and +10% Logging Camp throughput. Recorded state infrastructure moved from 12.54 on 1 March to 16.67 on 1 April as the award and normal monthly simulation took effect.

A subsequent Ecuadorian transfer produced one Ecuadorian state with all 73 provinces, Ecuador's own +10 prestige modifier, and one copy of the state modifier. The earlier test exposed two copies after the second transfer. The final event preserves the existing state modifier if it is already present. Defensive victory and white-peace handling still need a real diplomatic-play session.

## Loreto–Pastaza 0.6.0 checks

One state region starts with North Peru's 22 Loreto provinces and Ecuador's 51 Pastaza provinces. It retains the previous combined 39 arable land and the starting province ownership, populations, and maize farms.

The 1 January 1836 save `Actual SAR-060-opening` confirms both owners, both level 1 maize farms, and one Amazon River trait on the shared region. The saved arable land is 12 for North Peru and 27 for Ecuador. The 0.5.0 opening save had 17 and 22 respectively. The saved infrastructure field for the North Peruvian portion also drops from 14.28 to 3.78. Check its in-game infrastructure breakdown after the opening ticks to establish how the shared trait contributes.

At the same opening checkpoint, Ucayali has 28,000 people, 16 arable land, and a level 1 maize farm at roughly 67% staffing. Its saved food-security values put none of its population below the starvation threshold. About 82% are below the moderate food-security threshold. The 0.5.0 opening save has the same Ucayali food-security distribution.

The 1 April 1836 save `SAR-060 1 April` confirms the same 22/51 province split and 12/27 arable split. Saved infrastructure rose from 3.78 to 14.29 on North Peru's side and from 3.21 to 13.71 on Ecuador's side. Each increase is consistent with the river's +15 infrastructure reduced by the rainforest's 30% penalty.

Ucayali still has zero population in mild or severe starvation. Its maize farm reached 83% staffing, population-weighted food security rose from 52.4% to 53.5%, and the share below the moderate threshold fell from 82.0% to 80.7%. Infrastructure usage was 2.10 against 7.14 available. The saved records did not establish the local grain price or exact market-access percentage.

| Scenario | Expected result |
| --- | --- |
| Fresh North Peru or Ecuador start | January and April saves verified both portions, the regional Amazon River trait, and both starting maize farms. April infrastructure recovered on both sides. |
| Peru acquires the Ecuadorian portion after filing its claim | One Peruvian Loreto–Pastaza state, +10 prestige for Peru, and +5 infrastructure and +10% Logging Camp throughput in that state. The country and state modifiers are permanent. |
| Ecuador acquires the Peruvian portion after filing its counterclaim | One Ecuadorian Loreto–Pastaza state with the same acquisition rewards. |
| Ecuador defends its portion and neither side wins a territorial demand | Both portions retain their owners. A qualifying Ecuadorian status-quo victory grants +5 prestige and +5 infrastructure to its portion. |
| White peace after Peru presses the Return State demand | Both portions retain their owners and neither country receives a victory reward. |
| Lima and Junín–Pasco with Railways researched | One railway leaves the Journal Entry open. A railway in each state completes it and grants the trait to both states once. |
| Ucayali first year | January and April both show zero starvation, and April maize staffing reached 83%. The first-year checkpoint, local grain prices, and exact market access remain open. |

Save before the settlement and again after the following monthly check. After reopening the post-settlement save, check the country prestige contribution, the state infrastructure breakdown, and the logging camp throughput breakdown. The event description gives the intended numbers. The named contributions in the tooltips show what the engine applied.

The repeatable validator checks province ownership, population totals, connected land, sea edges at port hubs, opening buildings, and localization. It lists every retained vanilla file override and can run Tiger both alone and with Regional Geography. The available Tiger release predates 1.15.2, so compare its results with the 0.5.0 baseline and use the engine logs for patch-specific checks. [Validation commands](validation.md)

## Argentina 0.5.0 opening check

Buenos Aires, Santa Fe, and Mendoza are each split in two. All 220 reassigned provinces retain their 1836 owners. Argentina still starts with 813,812 people, with the same culture and free or enslaved totals. Cuyo is incorporated and has 47,096 people, including a balance redistribution of 34,000 from Córdoba. The six split regions have 510 arable land in total, up from 500.

| Region | Population under Argentina | Total arable land | What to look for on 1 January |
| --- | ---: | ---: | --- |
| Buenos Aires–Río de la Plata | 180,600 | 110 | The capital, trade center, shipyard, and tooling remain here. The starting port hub is at the Riachuelo. |
| Southern Buenos Aires | 62,000 | 190 across both owners | Argentina has a ranch in its portion and the available port site at Mar del Plata. Mapuche still owns its 56 provinces. |
| Santa Fe–Rosario | 54,008 | 48 across both owners | Paraná River infrastructure, one wheat farm, one logging camp, and the furniture manufactory. Guarani still owns its 17 provinces. |
| Entre Ríos | 42,000 | 42 | Paraná city hub, the level 1 Delta del Paraná port, +10 river infrastructure, +10% trade capacity, one ranch, and one logging camp. |
| Cuyo–Mendoza | 47,096 | 54 | Andes trait, one vineyard, one copper mine, 20 copper, 16 lead, 14 iron, 12 coal, and 18 sulfur potential. Throughput increases by 15% for vineyards and 10% for copper and lead mines. |
| Western Pampas | Mapuche territory | 66 | Pampas trait, contiguous terrain, and Argentina’s inherited claim, with no Andes construction penalty. |
| Tucumán | 79,008 | 60 | Andes trait, +10% sugar plantation throughput, one sugar plantation, one iron mine, and the existing gold mine. The cap includes 39 iron, 18 copper, and 15 lead. |

Check both starting port levels and the coastal hub placement. Compare Cuyo’s Andes penalty with the Western Pampas. The first economic follow-up can check employment at the new mines and the price of tools. Keep the Buenos Aires customs story and late oil distribution for their own passes. When testing a longer campaign, spot-check the existing Patagonia, Paraguay, and Río de la Plata objectives after the split. [SEGEMAR’s copper deposit map](https://repositorio.segemar.gov.ar/handle/308849217/2841) · [CONICET’s history of Tucumán’s Lastenia sugar works](https://www.conicet.gov.ar/ingenio-lastenia-132-anos-de-existencia-productiva/)

## Chile 0.4.0 opening check

Chile starts across six state regions. The five full regions retain the original 70 Chilean provinces of Santiago and Los Ríos. Araucanía remains the mixed southern frontier, and Chile’s national starting population still totals 964,904 by culture. The five full regions have a combined 144 arable land, up from 120.

| State | 1836 population under Chile | Arable land | What to check |
| --- | ---: | ---: | --- |
| Norte Chico | 105,000 | 14 | Coquimbo is the port site and Copiapó is the mining hub. The state has 26 copper, 23 iron, and 30 sulfur potential, one starting copper mine, and +10% copper mine throughput. The Andes trait applies. |
| Santiago–Valparaíso | 377,808 | 26 | Santiago remains the capital, and Valparaíso starts with a port and the trade center. Cordillera de la Costa and the Central Valley apply. The national industry still starts here. |
| Colchagua–Maule | 238,000 | 42 | Talca is the city hub and Constitución is the port site. The Central Valley applies. One wheat farm, one livestock ranch, and one tobacco plantation are built. |
| Biobío–Concepción | 126,000 | 32 | Talcahuano starts with a port. Lota has 60 coal potential, one starting coal mine, and +10% coal mine throughput. The Cordillera de la Costa applies. The two former Los Ríos infantry units recruit here. |
| Valdivia–Los Ríos | 62,892 | 30 | Corral has a port site. The state has 20 logging potential, two starting camps, and +15% logging throughput. The Andes and Central Valley traits apply. |
| Araucanía | 55,204 | 10 for the full region | Check the existing Chilean, Tehuelche, and Selk’nam ownership on the map. |

On a fresh 1 January 1836 Chile start, check the state names, the Andes exemption in Santiago, Colchagua–Maule, and Biobío, and the level 1 port and coal mine in Biobío. Arable land in the file is the total cap. The Buildings tab shows the undeveloped portion after starting farms and plantations. Check Talcahuano under Buildings or Infrastructure to confirm the installed game reads the port. A follow-up economy check can cover market access, employment, and the government cost of the extra port.

The level 1 coal mine represents limited early development. The Lota–Coronel export expansion belongs to the decades after the opening. The next border pass can check Chiloé and a potential Tacna–Arica partition before mapping the Tarapacá Journal Entry to its territory. [Lota and Coronel’s coal history](https://www.memoriachilena.gob.cl/602/w3-article-734.html) · [Period coal export figures](https://www.memoriachilena.gob.cl/archivos2/pdfs/MC0076795.pdf)

## Ecuador opening playtest

- Quito, Guayas, Azuay–Loja, and Pastaza hold the same 100 provinces and 965,625 starting people by culture and free or enslaved status. Galápagos stays attached to Guayas. The capital stays in Quito, and Guayaquil hosts the port and trade center.
- Quito starts with 28 arable land and two maize farms. Guayas, Azuay–Loja, and Pastaza each start with one maize farm. Guayas also starts with a logging camp. Compare grain prices, starvation, and employment after the opening ticks, around three months, and around one year.
- Check Guayaquil’s access to the Ecuadorian market, port employment, and trade center activity. Spot-check the Ecuador release setup and Gran Colombia’s state requirements in the intended playset. Check Loreto on the Peru side as a regression check.
- In 0.3.0, Guayas displayed 10 undeveloped arable land with four cultivated levels. In 0.3.1 its total rises from 14 to 30, which gives an expected 26 undeveloped at the same 1836 start. Check the new number alongside the existing farms and plantations.

## Pastaza dispute in 0.3.2

**Press the Pastaza Claim** becomes available as soon as independent Peru fully owns all 13 Peruvian core state regions, including Loreto and Tarapacá, and Ecuador owns Pastaza. Confirming grants Peru the claim and creates a diplomatic incident worth 5 infamy. Deferring leaves the decision available. Ecuador can defend the existing frontier or counterclaim Loreto. The two claims use the normal diplomatic system and are independent of Bolívar’s Ambition. The 1857 creditors’ dispute and competing claims around Maynas inform the English and Spanish flavor, and eligibility uses the player’s campaign situation. [Contemporary dispute reviewed in Ecuador Debate](https://repositorio.flacsoandes.edu.ec/bitstream/10469/4446/1/RFLACSO-ED59-14-Jaramillo.pdf) · [Peruvian Ministry of Culture historical account](https://centroderecursos.cultura.pe/sites/default/files/rb/pdf/Perfiles%20historicos%20de%20la%20amazonia%20peruana.pdf)

| Campaign check | Expected outcome |
| --- | --- |
| Claim eligibility and response | Before 1857, eligible Peru can open the event from Decisions, defer for free, reopen it, and file once for 5 infamy. Check a divided or subject Peru, a missing core, and a pre-existing claim. Filing opens Ecuador’s response. |
| Peru gains Pastaza or Ecuador gains Loreto after filing its claim | On the next eligible monthly check, the country receives +10 prestige, and the acquired state receives +5 infrastructure and +10% logging camp throughput. These bonuses are permanent and apply once. |
| Ecuador wins with Maintain Status Quo against the Pastaza Return State play | Ecuador receives +5 prestige and Pastaza receives +5 infrastructure, both permanent. Test Peru capitulating after war begins, including a save and reload during the war. |
| White peace, an unrelated war, or a defended war with Ecuadorian demands | No status quo reward. If an Ecuadorian Loreto demand wins the state, test the Loreto acquisition reward instead. |

Campaigns carried over from 0.3.1 keep any rewards that already resolved on their saved timers. Outcomes first awarded in 0.3.2 use the permanent bonuses.

## Changes in 0.2.1

- Junín–Pasco starts with potential for 18 copper and 8 coal mines. Cajamarca has 12 coal, North Coast has 4, and Loreto has 24 logging slots.
- From 1848, the Callao Journal Entry rewards a level 2 port and a textile mill in Lima with +5% textile mill throughput. Dynamite and local railways open later copper expansions in Arequipa and Cusco–Apurímac. Arequipa also needs an existing copper mine.
- The Ferrocarril Central now uses the base game’s optional country comparisons. The installed package matched all 24 workspace files by SHA-256. The Journal Entries and campaign economy still need an in-game check.

## Baseline from 0.2.0

- **Installation verified.** The 22 files in the workspace’s `Peru Geography` folder and the installed `mod\North Peru` folder have identical paths and SHA-256 hashes. The installed metadata displays **Peru Geography 0.2.0**. The workspace’s `North Peru` folder holds the **0.1.0** snapshot. The last recorded launch configuration lists both **Regional Geography** and **Peru Geography**.
- **Map and economy implemented.** The original Lima and Cajamarca work now extends south and into the Amazon, including Ica–Pisco, Cusco–Apurímac, Ayacucho–Huancavelica, Puno, Madre de Dios, and Loreto. The build moved the South Peru and Iquicha capitals, kept Machu Picchu with Cusco, and split Loreto from Pastaza while retaining the game’s 1836 province ownership. Iquitos remains in Ecuador-controlled Pastaza in this build.
- **Ucayali mitigation implemented.** The 0.1.0 playtest reported 65% starvation at full market access. In 0.2.0, Ucayali starts with a maize farm alongside its logging camp and has 16 arable land, up from 6. The farm adds starting food production and the land adds room for growth. Their effect in play is pending.
- **Railway reward implemented, with a runtime issue to reproduce.** The script awards +15 infrastructure and +5 percentage points of market-access price impact to both Lima and Junín–Pasco. The 21 November log, which predates the 0.2.0 install, repeatedly reports an invalid comparison in the Journal Entry’s country check. The same comparison is present in 0.2.0. That log also flags a North Peru HQ naval connection alongside similar warnings elsewhere. A fresh run can establish which findings affect Peru.
- **Static validation recorded.** The 0.2.0 build checked 14 affected state regions and 257 provinces, including ownership, connectivity per owner, population by culture and free or enslaved status, and starting buildings and resource caps. The current campaign behavior, English and Spanish presentation, and the railway trigger and reward are still open.

## Phase 1 — Playtest the existing build

Start a **fresh 1836 North Peru campaign** with South America Redux and Regional Geography to match the last recorded setup. Record the game and mod versions, enabled mods and DLC, country, and checkpoint date with each result. Run South America Redux by itself if a finding could come from the interaction between the two mods. Use a vanilla comparison when attribution is still unclear. Read the new error log alongside what happened on screen. [Paradox’s modding guide on testing and error logs](https://www.paradoxinteractive.com/games/victoria-3/news/victoria-3-dev-diary-60-modding)

| Check | What to look for | Pass condition |
| --- | --- | --- |
| 1836 map and setup | Inspect Lima–Callao, North Coast, Junín–Pasco, Ucayali, and the southern and Amazon splits. Spot-check capitals, Machu Picchu, Ecuadorian Pastaza versus Loreto, ports, and English and Spanish labels. | Intended ownership and names appear. Key hubs and ports work, and split states have usable connections. |
| Opening economy | Record Ucayali’s starvation, market access, local grain price, and maize farm employment after the opening ticks, around three months, and around one year. Note harvest shocks and persistent shortages or access problems in Lima and Junín–Pasco. | The severe Ucayali pattern clears or has a specific cause that can be checked. No serious, sustained shortage or isolation is attributable to the mod. |
| Politics and reload | Spot-check the Peru–Bolivia and Iquicha setup, with particular attention to changed capitals, split-state ownership, and relevant journal requirements. Save and reopen the fresh campaign once. | The campaign reloads and the expected political paths remain available. |
| Ferrocarril Central | Use a targeted test when Railways is available. Check eligible North Peru or unified Peru with full control of both states. One railway should leave the entry open. A railway in each state should complete it. Check the popup, both modifiers, and whether it can repeat. | The entry appears under its intended conditions, completes once, grants both rewards, and produces no recurring comparison error. |

**Exit when each check has a result or a specific open issue.** A screenshot or save date and the relevant log lines are enough for a handoff. The opening-economy sample can come from ordinary play. The railway can use a separate test so the rest of the map review can finish first.

## Phase 2 — Fix and retest release blockers

1. Check the new log for the railway comparison error after the 0.2.1 country-check update. Rerun the visibility, completion, and reward tests if further fixes are needed.
2. If severe Ucayali starvation persists, check farm employment and output, local food prices and access, and harvest conditions before changing land, capacity, or traits again. Change the smallest setting that addresses the observed cause.
3. Compare the port or HQ warning against what happens at Callao and North Coast. Fix mod-caused connection problems and any broken ownership, formation, or localization references found during testing.
4. If fixes are needed, stage the next candidate, rerun affected static checks, and retest each changed scenario and the intended local playset. Keep a copy of the previous build and verify the installed candidate against the staged files.

**Exit when the confirmed blockers are fixed and the relevant tests pass.** Remaining cosmetic issues and optional historical refinements go in the release notes with a short description.

## Phase 3 — Close out the local Peru release

**Mostly done** means a fresh campaign starts and reloads, the map and political setup work, the first-year economy has no serious mod-caused failure, and a targeted railway test passes. Minor tuning and cosmetic work can remain open.

**Done for this release** means the tests also pass in the intended combined playset, the English and Spanish spot-checks are complete, and the local package has its game version, playset, known issues, installation and rollback steps recorded. Freeze that tested copy as the Peru baseline.

We can park the project earlier if testing time runs out. Record the last check reached and the exact open blocker so the next session can restart there. Once the release is stable, new state splits, visible river art, additional journal entries, finer resource tuning, and a historical review of Iquitos and Pastaza can each have their own scope.

## Phase 4 — Reuse the workflow for other countries

1. **Audit.** Pin the installed game version and capture the vanilla 1836 setup. Survey existing mods and prior discussions, then check promising issues against period sources and the actual game files.
2. **Scope.** Choose a short list of changes with clear gameplay or historical reasons. Write down expected province owners, hub locations, population and building transfers, and which numbers are balance choices. Put border changes and new gameplay content through the same evidence review as the initial candidate list.
3. **Build.** Give each country a reviewable change set. Track every shared file it touches, especially the South America map, population and building history files and the global state history file. Reserve unique state IDs and key prefixes. Include cross-border references, capitals, strategic and geographic regions, formables, companies, events, and localization in the review.
4. **Validate.** Check that each province is assigned once, each owner’s portion is connected as intended, ownership and population totals reconcile, and hubs, buildings, and resources are valid. Test a fresh start for the country and its affected neighbor, then test the combined playset. When two country changes edit the same file, review a merged copy against both change sets before packaging it.

**Ecuador is the first cross-border pilot.** The 0.3.2 checkpoint is ready to close once Guayas’s opening setup and the targeted claim and peace checks pass. Track any overlap around Tarapacá, the Andes, or shared southern state files before expanding the Chile or Argentina scope. Apply the same local-release sign-off to each country.

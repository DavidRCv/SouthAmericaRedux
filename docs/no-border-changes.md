# SAR (No border changes)

The variant starts from split edition v0.8.0. It uses vanilla state IDs, province membership, impassable regions, 1836 state history, and population distribution. SAR still supplies the economic potential, state traits, opening buildings, and regional story content. The branch keeps the four audited port adjustments in Antofagasta, Miranda, Rio de Janeiro, and Panama. The launcher package is SAR (No border changes), version 0.8.0-nb.1. Start a new campaign with the chosen edition.

## Regional decisions

| Area | Economy and traits on the vanilla map |
| --- | --- |
| Ecuador | The core state reunites its Andes and La Costa traits as in vanilla. It has 70 arable land versus 50 in vanilla, 30 iron capacity, 28 coal, 14 logging, 6 fishing, and 12 discoverable rubber. The native Loreto–Pastaza border is separate and still starts split between Ecuador and North Peru. |
| Peru | Vanilla Lima has the Andes and Chincha Islands, with Callao, Humboldt, and Ucayali bonuses from SAR. Lima has 82 arable land and 18 copper capacity. Ica gains the Sacred Valley and Madre de Dios traits. Arequipa gains Titicaca and keeps coastal fishing. Cajamarca inherits the northern coast's oil, fishing, and fertile-valley changes. |
| Chile | Santiago has 26 copper capacity versus 15 in vanilla and keeps the Norte Chico production trait. Los Ríos has 34 logging versus 20 in vanilla and retains its 60 coal capacity with the Lota–Coronel bonus. The southern coast receives one 7.5% Humboldt fishing bonus across the merged Los Ríos region. Central Santiago and the core Humboldt coast retain 10%. |
| Argentina | Buenos Aires returns to its stock state and hubs. Santa Fe combines the existing Paraná River infrastructure trait and SAR's Paraná–Uruguay river trade trait. Cuyo mining and vineyards apply within vanilla Río Negro. |
| Bolivia, New Granada, Venezuela, and Brazil | The prior regional builds, resource adjustments, and project requirements carry over. They include Potosí's vanilla Andes terrain, the Santos corridor, and Serra do Mar in all four coastal states. |

When a former state straddled two vanilla regions, arable land follows its province shares, rounded to whole levels. Capped resources, deposits, and starting buildings are assigned once to the region containing most of the former state's provinces. That rule applies to Ica, Arequipa, and Colchagua–Maule. National opening building levels and South America's total arable and resource budgets match the split edition. Vanilla history determines the starting states and population distribution inside them. In the merged states, a single production method is shared by all levels of each building type.

The former Ucayali and Madre de Dios rainforest effects apply as part of their river traits. Their full penalties were local to the old split states. The variant scales construction, infrastructure, and hardwood effects by the share of the merged state's provinces they formerly covered. Lima gets −14% construction and infrastructure and +12% hardwood output from this trait. Ica gets −8% and +7%. The vanilla Andes penalty applies separately.

## Journals and settlements

- Ferrocarril Central requires a level 2 railway in Lima. Completion awards +15 infrastructure and +5 percentage points of market access price impact once in Lima. The event still names the historical Callao to Junín route.
- The Cusco–Apurímac copper journal checks for a railway in vanilla Ica and unlocks six copper levels there. The Arequipa project remains separate.
- The Pastaza peace outcomes and Pacific Coast Dispute journal are still available under their existing conditions. The map restores vanilla dependencies for the Patagonia, Paraguay, and Gran Colombia content.

## Verification

- The state-region audit matched all 3,691 South American provinces and stock state IDs to Victoria 3 1.15.2. The split edition comparison matched arable land, capped and discoverable resource totals, and opening building levels by country and type. Moved ports passed the sea-edge check.
- A fresh windowless campaign with Regional Geography reached 1 March 1836. On 1 February, Lima had 25.2 infrastructure and used 24.7. Ecuador had 39.0 infrastructure and used 11.7. The save confirmed Lima's traits, Ecuador's combined 70 arable land, both owners of Loreto–Pastaza, and Chile's starting copper mine, coal mine, and southern fishing wharf.
- The Central Railway fixture had level 1 and no reward on 1 February. It had level 2, the completion flag, and one reward trait on 1 April and again on 1 May.
- Tiger v1.19.0 reported three additional warnings for activation_description. Victoria 3 1.15.2 requires this field in the three Peru development journals and accepted the updated scripts. The windowless runs left the live game log unchanged.

See [validation.md](validation.md) for the commands and fixtures. Opening infrastructure and arable land are confirmed. Multi-year AI growth and interactive event presentation still need campaign observation.

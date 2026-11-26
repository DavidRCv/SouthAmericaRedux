# South America Redux validation

From the repository root, run the state-ID, starting-history, and moved-port checks in Python and Node.js.

~~~powershell
python -B tools/validation/validate.py --geometry
~~~

To compare resource caps and country building levels with the split edition, pass its mod folder as the baseline. Supply a locally installed Tiger executable to compare its reports too.

~~~powershell
python -B tools/validation/validate.py --geometry --tiger PATH_TO_VIC3_TIGER --baseline PATH_TO_BASELINE_MOD --regional mods/regional-geography
~~~

Use `--game` for a nondefault Steam library and `--mod` to validate a specific package. Tiger v1.19.0 predates Victoria 3 1.15.2. Confirm journal and uncontested-owner diagnostics against the installed game and an engine run. The validator reports the game-file overrides, including the travel spline asset. [Tiger release](https://github.com/amtep/tiger/releases/tag/v1.19.0)

## Windowless game checks

The installed engine can run a separate campaign with `-nographics -handsoff` and a dedicated `-userdir`. Put the test playset in that directory's `content_load.json`. This keeps its autosaves and logs separate from the player's campaign. The autosaves show what the game actually loaded and simulated, including building levels, staffing, infrastructure, state traits, and global reward flags. Preserve multiple monthly checkpoints for a before-and-after comparison. [v3mod headless workflow](https://github.com/OleSkaar/v3mod/blob/main/core/README.md#commands)

## Interactive checks

Start a fresh 1836 game with SAR (No border changes) and Regional Geography for the new building history. Check the port markers and sailing routes on the map, the Serra do Mar construction breakdown in the four coastal states and Potosí’s Andes terrain, and the two Humboldt throughput regions. For the opening economy compare staffing, local prices, food security, and infrastructure against matching dates, game settings, and DLC.

The mod includes optional native scripted tests under `tools/scripted_tests`. In a debug session, `scripted_tests none` enables checks without saving failures. Outcome tests check the named state reward when its award flag appears. Outcomes the campaign never reaches can be skipped. Open each scenario before its test deadline and record the resulting tooltip or exact field from the save. [Loreto–Pastaza case checklist](roadmap.md#loretopastaza-060-checks)

## Scenario fixtures

Add a fixture from tools/validation/fixtures after both real mods in an isolated playset. Load exactly one fixture at a time. The fixtures alter the test campaign to reach the meaningful branches quickly.

| Fixture | Checkpoints |
| --- | --- |
| Pacific owners | Start from a copy of a campaign where Chile holds Antofagasta and Peru holds Tarapacá, with the countries at peace. The fixture transfers the coast during the next monthly check and records which owner cases pass. |
| Pastaza | Inspect the split before acquisition, then the acquisition modifiers after the Peruvian and Ecuadorian transfers. |
| Corridor | Inspect the completion flags and reward traits after the required infrastructure is supplied. |
| Central Railway | Start fresh with Lima at railway level 1. Verify that the reward stays pending and that the trait is awarded when the fixture adds the second level in March. |

Use a copy when testing a saved campaign. Event artwork and tooltips need an interactive UI check, even after in-engine script checks and file validation pass. The geography validator also verifies the three Pastaza outcome popups, the railway popup, and both Pacific dispute popups use locally available media and bilingual options with visible consequence text.

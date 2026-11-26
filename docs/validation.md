# South America Redux validation

From the repository root, run the starting-history and geography checks in Python and Node.js.

~~~powershell
python -B tools/validation/validate.py --geometry
~~~

To compare Tiger with a previous checkout, supply its mod folder and a locally installed Tiger executable.

~~~powershell
python -B tools/validation/validate.py --geometry --tiger PATH_TO_VIC3_TIGER --baseline PATH_TO_BASELINE_MOD --regional mods/regional-geography
~~~

Use `--game` for a nondefault Steam library and `--mod` to validate a specific package. Tiger v1.19.0 predates Victoria 3 1.15.2. Its reports for the current Journal Entry activation and outcome fields carry over from 0.7.0. The validator reports the game-file overrides, including the travel spline asset. [Tiger release](https://github.com/amtep/tiger/releases/tag/v1.19.0)

## Windowless game checks

The installed engine can run a separate campaign with `-nographics -handsoff` and a dedicated `-userdir`. Put the test playset in that directory's `content_load.json`. This keeps its autosaves and logs separate from the player's campaign. The autosaves show what the game actually loaded and simulated, including building levels, staffing, infrastructure, state traits, and global reward flags. Preserve multiple monthly checkpoints for a before-and-after comparison. [v3mod headless workflow](https://github.com/OleSkaar/v3mod/blob/main/core/README.md#commands)

## Interactive checks

Start a fresh 1836 game with South America Redux 0.7.1 and Regional Geography for the new building history. Check the port markers and sailing routes on the map, the Serra do Mar construction breakdown in the four coastal states and Potosí’s Andes terrain, and the two Humboldt throughput regions. For the opening economy compare staffing, local prices, food security, and infrastructure against matching dates, game settings, and DLC.

The mod includes optional native scripted tests under `tools/scripted_tests`. In a debug session, `scripted_tests none` enables checks without saving failures. Outcome tests check the named state reward when its award flag appears. Outcomes the campaign never reaches can be skipped. Open each scenario before its test deadline and record the resulting tooltip or exact field from the save. [Loreto–Pastaza case checklist](roadmap.md#loretopastaza-060-checks)

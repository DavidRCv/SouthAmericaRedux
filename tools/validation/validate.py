"""Read-only starting-history and compatibility checks for South America Redux."""
import argparse
from collections import Counter, defaultdict
import json
import os
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
REGIONS = Path("map_data/state_regions/07_south_america.txt")
STATES = Path("common/history/states/00_states.txt")
POPS = Path("common/history/pops/07_south_america.txt")
BUILDINGS = Path("common/history/buildings/07_south_america.txt")
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|#[^\n]*|[{}]|[?<>=!]+|[^{}\s#?<>=!"]+')
ASSIGNMENT = {"=", "<", ">", ">=", "<=", "?=", "!=", "=="}


def parse(path):
    tokens = [part for part in TOKEN.findall(path.read_text(encoding="utf-8-sig"))
              if not part.startswith("#")]
    pos = 0

    def value():
        nonlocal pos
        part = tokens[pos]
        pos += 1
        return block(nested=True) if part == "{" else part.strip('"')

    def block(nested=False):
        nonlocal pos
        items = []
        while pos < len(tokens) and tokens[pos] != "}":
            key = value()
            if pos < len(tokens) and tokens[pos] in ASSIGNMENT:
                pos += 1
                items.append((key, value()))
            else:
                items.append((None, key))
        if nested:
            if pos == len(tokens):
                raise ValueError(f"Unclosed block in {path}")
            pos += 1
        return items

    root = block()
    if pos != len(tokens):
        raise ValueError(f"Unexpected closing brace in {path}")
    return root


def values(node, key):
    return [value for field, value in node if field == key]


def field(node, key, default=None):
    return next((value for name, value in node if name == key), default)


def blocks(node):
    return {key: value for key, value in node if key and isinstance(value, list)}


def items(node, key):
    return values(field(node, key, []), None)


def provinces(node, key):
    return [value.lower() for value in items(node, key)]


def history(root, name, wrapper):
    return blocks(field(parse(root / name), wrapper, []))


def ownership(root, region_names):
    result = defaultdict(list)
    state_history = history(root, STATES, "STATES")
    for region in region_names:
        for entry in values(state_history.get(f"s:{region}", []), "create_state"):
            owner = field(entry, "country").removeprefix("c:")
            for province in provinces(entry, "owned_provinces"):
                result[province].append((region, owner))
    return result


def localized_keys(mod, language, errors):
    found = Counter()
    for path in (mod / "localization" / language).rglob("*.yml"):
        data = path.read_bytes()
        if not data.startswith(b"\xef\xbb\xbf"):
            errors.append(f"Missing localization BOM in {path.name}")
        found.update(re.findall(r"(?m)^\s+(\w+):", data.decode("utf-8-sig")))
    errors.extend(f"Duplicate {language} localization {key}"
                  for key, count in found.items() if count > 1)
    return set(found)


def check_changed_ports(game, regions, vanilla):
    adjusted = {key: field(node, "port") for key, node in regions.items()
                if field(node, "port") and field(node, "port") != field(vanilla[key], "port")}
    target = {int(port[1:], 16) for port in adjusted.values()}
    result = subprocess.run(
        ["node", str(HERE / "province_edges.js"), str(game / "map_data/provinces.png")],
        input=json.dumps(sorted(target)), capture_output=True, text=True, check=True,
    )
    neighbors = defaultdict(set)
    for first, second in json.loads(result.stdout):
        a, b = f"x{first:06x}", f"x{second:06x}"
        neighbors[a].add(b)
        neighbors[b].add(a)
    sea = set(provinces(parse(game / "map_data/default.map"), "sea_starts"))
    return [f"{key} port hub does not border a sea province"
            for key, port in adjusted.items() if not neighbors[port.lower()] & sea]


def check_regional_expansion(game, mod, regions):
    errors = []
    coast = {
        "STATE_CAJAMARCA", "STATE_LIMA", "STATE_ICA", "STATE_AREQUIPA",
        "STATE_TARAPACA", "STATE_ANTOFAGASTA", "STATE_SANTIAGO",
    }
    actual_coast = {key for key, region in regions.items()
                    if "state_trait_sar_humboldt_current" in items(region, "traits")}
    if actual_coast != coast:
        errors.append("Humboldt states differ from the audited core coast")
    if "state_trait_sar_humboldt_transition" not in items(regions["STATE_LOS_RIOS"], "traits"):
        errors.append("Los Ríos is missing the southern Humboldt trait")

    serra = {"STATE_RIO_DE_JANEIRO", "STATE_SAO_PAULO", "STATE_PARANA", "STATE_SANTA_CATARINA"}
    actual_serra = {key for key, region in regions.items()
                    if "state_trait_sar_serra_do_mar" in items(region, "traits")}
    if actual_serra != serra:
        errors.append(f"Serra do Mar state mismatch: {sorted(actual_serra ^ serra)}")
    if items(regions["STATE_POTOSI"], "traits") != ["state_trait_andes"]:
        errors.append("Potosí should start with its vanilla Andes terrain trait")

    expected_ports = {
        "STATE_ANTOFAGASTA": "x2DF128",
        "STATE_MIRANDA": "xB0F080",
        "STATE_RIO_DE_JANEIRO": "x96ACE0",
    }
    for state, province in expected_ports.items():
        if field(regions[state], "port") != province:
            errors.append(f"{state} port differs from the audited location")

    central = Path("common/history/buildings/06_central_america.txt")
    all_buildings = history(mod, BUILDINGS, "BUILDINGS") | history(mod, central, "BUILDINGS")
    expected_buildings = {
        ("POTOSI", "BOL", "maize_farm"): 1,
        ("POTOSI", "BOL", "tobacco_plantation"): 1,
        ("POTOSI", "BOL", "gold_mine"): 3,
        ("AMAZONAS", "PRA", "maize_farm"): 1,
        ("ANTIOQUIA", "CLM", "gold_mine"): 1,
        ("PANAMA", "CLM", "port"): 1,
        ("ZULIA", "VNZ", "port"): 1,
        ("WEST_INDIES", "VNZ", "livestock_ranch"): 1,
        ("MARANHAO", "BRZ", "cotton_plantation"): 1,
        ("MARANHAO", "BRZ", "rice_farm"): 1,
        ("SAO_PAULO", "BRZ", "port"): 1,
        ("BAHIA", "BRZ", "coffee_plantation"): 5,
        ("RIO_DE_JANEIRO", "BRZ", "coffee_plantation"): 3,
        ("LOS_RIOS", "CHL", "fishing_wharf"): 1,
    }
    known_methods = {
        match for path in (game / "common/production_methods").glob("*.txt")
        for match in re.findall(r"(?m)^([a-z]\w*)\s*=\s*\{", path.read_text(encoding="utf-8-sig"))
    }
    for (state, owner, building), expected in expected_buildings.items():
        entry = blocks(all_buildings.get("s:STATE_" + state, [])).get("region_state:" + owner, [])
        levels = 0
        for definition in values(entry, "create_building"):
            if field(definition, "building") != "building_" + building:
                continue
            levels += building_levels(definition)
            for method in items(definition, "activate_production_methods"):
                if method not in known_methods:
                    errors.append(f"Unknown production method {method} in {state}")
        if levels != expected:
            errors.append(f"{state} {owner} {building} levels {levels}, expected {expected}")

    for state, building, cap in (("ANTIOQUIA", "gold_mine", "5"), ("CAUCA", "gold_mine", "2")):
        limits = field(regions["STATE_" + state], "capped_resources")
        if field(limits, "building_" + building) != cap:
            errors.append(f"{state} mineral capacity differs from the planned amount")
    for state, building in (("POTOSI", "maize_farm"), ("MARANHAO", "cotton_plantation")):
        if "building_" + building not in items(regions["STATE_" + state], "arable_resources"):
            errors.append(f"{state} cannot expand its new opening crop")

    path = "common/journal_entries/sar_trade_corridors.txt"
    traits_path = "common/state_traits/sar_regional_economies.txt"
    projects = blocks(parse(mod / path))
    traits = blocks(parse(mod / traits_path))
    legacy_potosi = traits.get("state_trait_sar_potosi_supply_routes", [])
    if field(legacy_potosi, "modifier") != []:
        errors.append("The legacy Potosí terrain key should carry no modifiers")
    terrain = field(traits.get("state_trait_sar_serra_do_mar", []), "modifier", [])
    if field(terrain, "building_group_bg_infrastructure_construction_efficiency_add") != "-0.10":
        errors.append("Serra do Mar must apply the infrastructure construction penalty")
    flags = set()
    for key, node in projects.items():
        if not field(node, "activation_description", []):
            errors.append(f"{key} is missing the current engine's activation description")
        possible = field(node, "possible", [])
        outcome = field(node, "outcome", [])
        trigger = field(outcome, "trigger", [])
        effect = field(outcome, "effect", [])
        region, flag = field(possible, "owns_entire_state_region"), field(effect, "set_global_variable")
        state_effect = field(effect, f"s:{region}", [])
        reward = field(state_effect, "add_state_trait")
        if reward not in traits or not flag or flag in flags:
            errors.append(f"{key} needs a valid trait and unique flag")
        flags.add(flag)
        if field(field(trigger, "NOT", []), "has_global_variable") != flag:
            errors.append(f"{key} is missing its one-time condition")
        if field(trigger, "owns_entire_state_region") != region:
            errors.append(f"{key} ownership differs between entry and completion")
        if field(field(trigger, "any_scope_state", []), "state_region") != f"s:{region}":
            errors.append(f"{key} checks buildings outside its reward region")
    if len(projects) != 6:
        errors.append(f"Expected six transport projects, found {len(projects)}")
    santos = blocks(field(field(projects.get("je_sar_santos_jundiai", []), "outcome", []), "trigger", []))
    requirements = santos.get("any_scope_state", [])
    port = field(requirements, "any_scope_building", [])
    if (field(requirements, "has_building") != "building_railway"
            or field(port, "is_building_type") != "building_port" or field(port, "level") != "2"):
        errors.append("Santos must require a railway and a level 2 port")
    return errors


def check_event_presentation(game, mod):
    errors = []
    aliases = blocks(parse(game / "gfx/media_aliases/media_aliases.txt"))
    event_files = {
        "north_peru_railway.txt": ("north_peru_railway.1",),
        "np_pastaza_dispute.txt": (
            "np_pastaza_dispute.3", "np_pastaza_dispute.4", "np_pastaza_dispute.5",
        ),
        "sar_pacific_dispute.txt": ("sar_pacific_dispute.2", "sar_pacific_dispute.3"),
    }
    localizations = {}
    for language in ("english", "spanish"):
        localizations[language] = set()
        for p in (mod / "localization" / language).glob("*_l_*.yml"):
            localizations[language].update(re.findall(r"(?m)^\s*([\w.]+):", p.read_text(encoding="utf-8-sig")))

    for filename, keys in event_files.items():
        events = blocks(parse(mod / "events" / filename))
        for key in keys:
            event = events.get(key, [])
            alias = field(field(event, "event_image", []), "video")
            asset = field(aliases.get(alias, []), "video")
            if not asset or not (game / asset).is_file():
                errors.append(f"{key} has no installed event video")
            for option in values(event, "option"):
                label = field(option, "name")
                tooltip = field(option, "custom_tooltip")
                for language, localized in localizations.items():
                    if label not in localized or tooltip not in localized:
                        errors.append(f"{key} needs {language} option and consequence text")
    return errors


def building_levels(node):
    ownership = field(node, "add_ownership", [])
    return int(field(node, "level", "0")) + sum(
        int(field(part, "levels", "0")) for _, part in ownership
    )


def regional_building_totals(game, mod, regions, errors):
    building_history = history(mod, BUILDINGS, "BUILDINGS")
    owned = {(region, owner) for pairs in ownership(game, regions).values()
             for region, owner in pairs}
    totals = Counter()
    for state_id, owners in building_history.items():
        region = state_id.removeprefix("s:")
        for scope, state in owners:
            owner = scope.removeprefix("region_state:")
            if (region, owner) not in owned:
                errors.append(f"{region} has opening buildings for non-owner {owner}")
                continue
            levels = Counter()
            for entry in values(state, "create_building"):
                kind = field(entry, "building")
                levels[kind] += building_levels(entry)
                totals[owner, kind] += building_levels(entry)
            node = regions[region]
            limits = dict(field(node, "capped_resources", []))
            for kind, cap in limits.items():
                if levels[kind] > int(cap):
                    errors.append(f"{region} {owner} starts with {levels[kind]} {kind} above {cap}")
            farm_levels = sum(levels[kind] for kind in items(node, "arable_resources"))
            if farm_levels > int(field(node, "arable_land", "0")):
                errors.append(f"{region} {owner} starts above its arable land")
    return totals


def resource_budgets(regions):
    totals = Counter()
    for node in regions.values():
        totals["arable_land"] += int(field(node, "arable_land", "0"))
        for kind, amount in field(node, "capped_resources", []):
            totals[kind, "capped"] += int(amount)
        for resource in values(node, "resource"):
            for key in ("discovered_amount", "undiscovered_amount"):
                if amount := field(resource, key):
                    totals[field(resource, "type"), key] += int(amount)
    return totals


def compare(game, mod, geometry, baseline=None):
    errors = []
    map_tree = parse(mod / REGIONS)
    regions = blocks(map_tree)
    vanilla = blocks(parse(game / REGIONS))
    if len(map_tree) != len(regions) or set(regions) != set(vanilla):
        return ["State region keys must match vanilla exactly and be unique"], 0, 0
    changed = {key for key, node in regions.items() if vanilla[key] != node}
    province_count = sum(len(items(node, "provinces")) for node in regions.values())
    changed_hubs = {"STATE_ANTOFAGASTA", "STATE_MIRANDA", "STATE_RIO_DE_JANEIRO"}
    for key, node in regions.items():
        stock = vanilla[key]
        for map_field in ("id", "provinces", "impassable"):
            if field(node, map_field) != field(stock, map_field):
                errors.append(f"{key} {map_field} differs from vanilla")
        for hub in ("city", "farm", "mine", "wood", "port"):
            if (location := field(node, hub)) and location.lower() not in provinces(node, "provinces"):
                errors.append(f"{key} {hub} hub is outside its map region")
            if key not in changed_hubs and field(node, hub) != field(stock, hub):
                errors.append(f"{key} {hub} hub differs from vanilla")

    for path in (STATES, POPS):
        if (mod / path).exists():
            errors.append(f"The variant should inherit vanilla {path}")
    buildings = regional_building_totals(game, mod, regions, errors)
    if baseline:
        original = blocks(parse(baseline / REGIONS))
        if resource_budgets(original) != resource_budgets(regions):
            errors.append("Total South American arable land or resource capacity differs from the split edition")
        original_buildings = Counter()
        for state in history(baseline, BUILDINGS, "BUILDINGS").values():
            for scope, history_node in state:
                for entry in values(history_node, "create_building"):
                    original_buildings[scope.removeprefix("region_state:"), field(entry, "building")] += building_levels(entry)
        if buildings != original_buildings:
            errors.append("Opening building levels by country and type differ from the split edition")

    obsolete = re.compile(r"\bSTATE_(?:NP_\w+|ECU_(?:GUAYAS|AZUAY)|"
                          r"ARG_(?:SOUTH_BUENOS_AIRES|WESTERN_PAMPAS|ENTRE_RIOS)|"
                          r"CHL_(?:NORTE_CHICO|COLCHAGUA_MAULE|BIOBIO))\b")
    for path in mod.rglob("*.txt"):
        if obsolete.search(path.read_text(encoding="utf-8-sig")):
            errors.append(f"Obsolete state reference in {path.relative_to(mod)}")
    frontier = ownership(game, ["STATE_PASTAZA"])
    if Counter(owner for pairs in frontier.values() for _, owner in pairs) != {"ECU": 51, "NPU": 22}:
        errors.append("Loreto–Pastaza no longer starts with 51 Ecuadorian and 22 North Peruvian provinces")
    if localized_keys(mod, "english", errors) != localized_keys(mod, "spanish", errors):
        errors.append("English and Spanish localization keys differ")
    if not (mod / "events/north_peru_railway.txt").read_bytes().startswith(b"\xef\xbb\xbf"):
        errors.append("Railway event is missing its required UTF-8 BOM")
    if geometry:
        errors.extend(check_changed_ports(game, regions, vanilla))
    errors.extend(check_regional_expansion(game, mod, regions))
    errors.extend(check_event_presentation(game, mod))
    return errors, len(changed), province_count


def tiger(executable, game, mod, baseline, regional):
    config = 'languages = { check = "english" check = "spanish" }\n'

    def scan(path, dependency, temp):
        text = config
        if dependency:
            text += ('load_mod = { label = "Regional Geography" '
                     f'mod = "{dependency.as_posix()}" }}\n')
        temp.write_text(text, encoding="utf-8")
        args = [str(executable), "--game", str(game.parent), "--config", str(temp), "--json", str(path)]
        result = subprocess.run(args, check=True, capture_output=True, encoding="utf-8")
        if "PLEASE UPDATE" in result.stderr:
            print("Tiger reports that it predates the installed patch. Treat its reports as advisory.")
        return json.loads(result.stdout)

    def signature(report):
        primary = report["locations"][0]
        return primary["path"], report["key"], report["message"]

    with TemporaryDirectory(prefix="redux-tiger-") as temporary:
        temp = Path(temporary) / "vic3-tiger.conf"
        for dependency in (None, regional) if regional else (None,):
            original = Counter(map(signature, scan(baseline, dependency, temp))) if baseline else Counter()
            candidate = scan(mod, dependency, temp)
            added = Counter(map(signature, candidate)) - original
            label = "with Regional Geography" if dependency else "standalone"
            print(f"Tiger ({label}): {len(candidate)} reports, {sum(added.values())} new relative to baseline")
            for (path, key, message), count in sorted(added.items()):
                print(f"  {path} | {key} | {message} ({count})")


def main():
    default_game = Path(os.getenv("ProgramFiles(x86)", r"C:\Program Files (x86)"))
    default_game /= "Steam/steamapps/common/Victoria 3/game"
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--game", type=Path, default=default_game)
    args.add_argument("--mod", type=Path, default=HERE.parents[1] / "mods" / "south-america-redux")
    args.add_argument("--tiger", type=Path, nargs="?", const=HERE / ".tiger/vic3-tiger.exe")
    args.add_argument("--baseline", type=Path)
    args.add_argument("--regional", type=Path)
    args.add_argument("--geometry", action="store_true", help="Check moved port edges using Node.js")
    settings = args.parse_args()
    game = settings.game.resolve()
    mod = settings.mod.resolve()
    errors, changed, provinces_count = compare(game, mod, settings.geometry, settings.baseline)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Vanilla borders and starting history passed for {provinces_count} provinces ({changed} economic or hub edits)")
    if settings.geometry:
        print("All changed South American ports border a sea province.")
    overrides = sorted(path.relative_to(mod) for path in mod.rglob("*")
                       if path.is_file() and (game / path.relative_to(mod)).is_file())
    print(f"{len(overrides)} vanilla file overrides:")
    for path in overrides:
        print(f"  {path.as_posix()}")
    if settings.tiger:
        tiger(settings.tiger.resolve(), game, mod,
              settings.baseline.resolve() if settings.baseline else None,
              settings.regional.resolve() if settings.regional else None)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


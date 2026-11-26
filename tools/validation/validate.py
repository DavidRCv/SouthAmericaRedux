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


def population(root):
    totals = Counter()
    for node in history(root, POPS, "POPS").values():
        for owner, state in blocks(node).items():
            for pop in values(state, "create_pop"):
                key = (owner, field(pop, "culture"), field(pop, "pop_type", "free"))
                totals[key] += int(field(pop, "size", "0"))
    return totals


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


def components(provinces, neighbors):
    remaining = set(provinces)
    sizes = []
    while remaining:
        pending = [remaining.pop()]
        size = 0
        while pending:
            province = pending.pop()
            size += 1
            adjacent = neighbors[province] & remaining
            remaining.difference_update(adjacent)
            pending.extend(adjacent)
        sizes.append(size)
    return sorted(sizes, reverse=True)


def check_geometry(game, regions, changed, owned_states):
    target = {int(province[1:], 16) for key in changed
              for province in provinces(regions[key], "provinces")}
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
    errors = []
    for key in sorted(changed):
        node = regions[key]
        pieces = components(provinces(node, "provinces"), neighbors)
        # Guayas includes the detached Galapagos province.
        if len(pieces) > 1 and (key, pieces) != ("STATE_ECU_GUAYAS", [14, 1]):
            errors.append(f"{key} is split into land components {pieces}")
        if (port := field(node, "port")) and not neighbors[port.lower()] & sea:
            errors.append(f"{key} port hub does not border a sea province")
    for (key, owner), owned in sorted(owned_states.items()):
        if key not in changed:
            continue
        pieces = components(owned, neighbors)
        if len(pieces) > 1 and (key, owner, pieces) != ("STATE_ECU_GUAYAS", "ECU", [14, 1]):
            errors.append(f"{owner}'s portion of {key} is split into land components {pieces}")
    return errors


def check_regional_expansion(game, mod, regions):
    errors = []
    coast = {
        "STATE_NP_COSTA_NORTE", "STATE_LIMA", "STATE_ICA", "STATE_AREQUIPA",
        "STATE_TARAPACA", "STATE_ANTOFAGASTA", "STATE_CHL_NORTE_CHICO",
        "STATE_SANTIAGO", "STATE_CHL_COLCHAGUA_MAULE", "STATE_CHL_BIOBIO",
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
        ("CHL_BIOBIO", "CHL", "fishing_wharf"): 1,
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
            levels += sum(int(field(part, "levels", "0"))
                          for _, part in field(definition, "add_ownership", [])
                          if isinstance(part, list))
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


def compare(game, mod, geometry):
    errors = []
    map_tree = parse(mod / REGIONS)
    regions = blocks(map_tree)
    vanilla = blocks(parse(game / REGIONS))
    changed = {key for key, value in regions.items() if vanilla.get(key) != value}
    for key, count in Counter(key for key, _ in map_tree if key).items():
        if count > 1:
            errors.append(f"Duplicate map key {key}")

    game_provinces = {province for node in vanilla.values() for province in provinces(node, "provinces")}
    by_province = defaultdict(list)
    by_id = defaultdict(list)
    other_regions = [
        path for path in (game / REGIONS.parent).glob("*.txt") if path.name != REGIONS.name
    ]
    world = regions.copy()
    for path in other_regions:
        world.update(blocks(parse(path)))
    for key, node in world.items():
        for province in provinces(node, "provinces"):
            by_province[province].append(key)
        if region_id := field(node, "id"):
            by_id[region_id].append(key)
    for province, names in by_province.items():
        if len(names) != 1 and changed.intersection(names):
            errors.append(f"Province {province} occurs in {names}")
    for region_id, names in by_id.items():
        if len(names) != 1 and changed.intersection(names):
            errors.append(f"ID {region_id} occurs in {names}")

    new_provinces = {province for node in regions.values() for province in provinces(node, "provinces")}
    if new_provinces != game_provinces:
        errors.append("South American province set differs from vanilla")
    original = ownership(game, vanilla)
    candidate = ownership(mod, regions)
    owned_states = defaultdict(set)
    for province in sorted(game_provinces | new_provinces):
        old_owners = sorted(owner for _, owner in original.get(province, []))
        new_owners = sorted(owner for _, owner in candidate.get(province, []))
        if old_owners != new_owners:
            errors.append(f"Province {province} ownership changed ({old_owners} to {new_owners})")
        for region, owner in candidate.get(province, []):
            owned_states[region, owner].add(province)
            if region not in by_province[province]:
                errors.append(f"History assigns province {province} outside {region}")
    if population(game) != population(mod):
        errors.append("Population differs by country, culture, or free or enslaved status")

    all_buildings = history(mod, BUILDINGS, "BUILDINGS")
    for region in sorted(changed):
        node = regions[region]
        region_provinces = set(provinces(node, "provinces"))
        for kind in ("city", "farm", "mine", "wood", "port"):
            if (hub := field(node, kind)) and hub.lower() not in region_provinces:
                errors.append(f"{region} {kind} hub is outside its map region")
        levels = Counter()
        for tagged_owner, state in blocks(all_buildings.get(f"s:{region}", [])).items():
            owner = tagged_owner.removeprefix("region_state:")
            for building in values(state, "create_building"):
                kind = field(building, "building")
                owned = blocks(field(building, "add_ownership", []))
                levels[kind] += sum(int(field(part, "levels", "0")) for part in owned.values())
                if kind == "building_port" and field(node, "port", "").lower() not in owned_states[region, owner]:
                    errors.append(f"{region} starting port hub is outside {owner}'s provinces")
                if not owned_states[region, owner]:
                    errors.append(f"{region} {owner} has building history without a state")
        for kind, cap in field(node, "capped_resources", []):
            if isinstance(cap, str) and cap.isdigit() and levels[kind] > int(cap):
                errors.append(f"{region} starts with {levels[kind]} {kind} levels above a cap of {cap}")
        farm_levels = sum(levels[kind] for kind in items(node, "arable_resources"))
        if farm_levels > int(field(node, "arable_land", "0")):
            errors.append(f"{region} starts above its arable land total")

    frontier = regions.get("STATE_PASTAZA", [])
    if len(provinces(frontier, "provinces")) != 73 or field(frontier, "arable_land") != "39":
        errors.append("Loreto–Pastaza should share 73 provinces and 39 arable land")
    for owner, count in (("ECU", 51), ("NPU", 22)):
        if len(owned_states["STATE_PASTAZA", owner]) != count:
            errors.append(f"Loreto–Pastaza should start with {count} provinces owned by {owner}")
    if "STATE_NP_LORETO" in regions:
        errors.append("Obsolete Loreto state-region key still exists")
    for path in mod.rglob("*.txt"):
        if "STATE_NP_LORETO" in path.read_text(encoding="utf-8-sig"):
            errors.append(f"Obsolete Loreto reference in {path.relative_to(mod)}")
    if localized_keys(mod, "english", errors) != localized_keys(mod, "spanish", errors):
        errors.append("English and Spanish localization keys differ")
    if not (mod / "events/north_peru_railway.txt").read_bytes().startswith(b"\xef\xbb\xbf"):
        errors.append("Railway event is missing its required UTF-8 BOM")
    if geometry:
        errors.extend(check_geometry(game, regions, changed, owned_states))
    if (mod / "common/journal_entries/sar_trade_corridors.txt").exists():
        errors.extend(check_regional_expansion(game, mod, regions))
    if (mod / "events/sar_pacific_dispute.txt").is_file():
        errors.extend(check_event_presentation(game, mod))

    return errors, len(changed), len(new_provinces)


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
    args.add_argument("--geometry", action="store_true", help="Check land and port edges using Node.js")
    settings = args.parse_args()
    game = settings.game.resolve()
    mod = settings.mod.resolve()
    errors, changed, provinces_count = compare(game, mod, settings.geometry)
    if errors:
        print("\n".join(errors))
        return 1
    print(f"Starting history passed: {changed} changed regions, {provinces_count} South American provinces")
    if settings.geometry:
        print("Land connectivity and port sea edges passed (including the Guayas island exception).")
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


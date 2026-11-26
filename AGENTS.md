# South America Redux continuity guide

- This is the no-border-changes branch. Read docs/no-border-changes.md for variant decisions. Use main for split-state work and keep both SAR launcher mods in separate folders.
- Read docs/roadmap.md and docs/validation.md before changing game data. Use the Git history for the shipped baseline and the reasons behind later changes.
- Edit mods/south-america-redux. The installed launcher package is a deployment target. Regional Geography is a separate companion and is loaded first in the tested playset.
- Pin Victoria 3 1.15.2 when validating this release. Compare against the installed vanilla definitions before assuming that syntax from a wiki or Tiger still applies.
- Validate state ownership, referenced IDs, ports, and starting history. Preserve the UTF-8 BOM in localization and in game scripts that use it.
- Keep English and Spanish localization aligned. Verify narrative art against the installed media aliases and distinguish visible decision effects from rewards already applied by a journal or event.
- Run engine checks in a separate windowless user directory. Ask before controlling the desktop. Never place a player's saves, logs, launcher settings, or credentials in this repository.
- Record the game version, playset, scenario, and outcome for each verified change. State which tests require ordinary play. Before updating the installed mod, verify and retain the last release and preserve the existing launcher path.

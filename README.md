# SAR (No border changes)

This branch packages the South America Redux economy and events on vanilla state boundaries for Victoria 3 1.15.2. The split-state edition is the default release on [main](https://github.com/DavidRCv/SouthAmericaRedux/tree/main).

| Folder | Contents |
| --- | --- |
| [mods/south-america-redux](mods/south-america-redux) | Playable mod package, including English and Spanish localization and scripted checks |
| [mods/regional-geography](mods/regional-geography) | Regional Geography companion from the tested playset |
| [docs](docs) | Release history, design decisions, validation, and campaign notes |
| [tools/validation](tools/validation) | Geography validator, province-image reader, and isolated test fixtures |

For manual installation, copy the contents of mods/south-america-redux into a new SAR (No border changes) folder in the Victoria 3 local mod directory. Enable Regional Geography first and SAR (No border changes) second. Use one SAR edition per playset and start a new campaign when switching editions. The split edition uses different state IDs and is still the correct playset for its existing saves.

[Vanilla-border design and verification](docs/no-border-changes.md) records the merged economies, deliberate modifier adjustments, and differences in the journal entries.

[Continuity guide](AGENTS.md) · [Roadmap](docs/roadmap.md) · [Validation](docs/validation.md) · [Campaign audit](docs/campaign-audit.md) · [Pacific Coast Dispute](docs/pacific-dispute.md)

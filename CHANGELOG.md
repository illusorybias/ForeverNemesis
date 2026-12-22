# Changelog — ForeverNemesis

## [1.0.0] - 2026-12-22

### Added
- **PvP Kill Ledger & Revenge Tracker (`ForeverNemesisCore.lua`):**
  - 100% `Interface 16001` compliant PvP death attribution via deduplicated `C_DeathRecap` post-mortem checks (`0.40s` / `1.25s`) + 12-second Hostile Player Engagement fallback (`0` restricted combat-log API calls, self-damage suicide exclusion, killing-blow spell/damage/crit extraction, and assisting enemy player tracking).
  - Automatic **Revenge Kills** tracking via `CHAT_MSG_COMBAT_HONOR_GAIN` and nearby enemy corpse confirmation (`60s` per-victim deduplication).
- **Manual Hit List & 6-Layer NPCScan-Style Character Auto-Scanner:**
  - Event-driven character detection across `NAME_PLATE_UNIT_ADDED`, `UPDATE_MOUSEOVER_UNIT`, `PLAYER_TARGET_CHANGED`, `UNIT_TARGET`, `PLAYER_SOFT_ENEMY_CHANGED`, nearby `CHAT_MSG_TEXT_EMOTE` / `CHAT_MSG_EMOTE` / `CHAT_MSG_SAY` / `CHAT_MSG_YELL`, and optional `FNEM` party sighting relays (`0.00 ms` dormant when toggled OFF).
- **3D Character Model Alert Popup, Split-View Dossier & Scanner Status Pill (`ForeverNemesisUI.lua`):**
  - `ForeverNemesisAlertFrame` (`HIGH` strata, `0` `Secure*` descendants, combat-closable) with rotatable 3D `PlayerModel`, live pulled stats (Level/Skull, Race, Class, Gender, Guild/Rank, PvP Honor Rank, HP/Power, Range Band, Zone/Coords, Rivalry Tally), `[Pin Spot]`, and out-of-combat `UIParent`-parented `SecureActionButtonTemplate` `/targetexact` button.
  - `ForeverNemesisFrame` split-view Kill Ledger, Tracked Hit List, Settings & Audio, Right-Side 3D Character Dossier, compact `ForeverNemesisPillFrame`, 4-step interactive `? Guide`, Dual Themes (`IllusoryBias Navy & Gold` + `Standard WoW`), `IllusoryBiasHub` 3-tier minimap governance, and full `/nemesis` (`/fn`) + `/vengeance` (`/vengance`, `/fv`) slash command support.

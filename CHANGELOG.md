# Changelog — ForeverNemesis

## [1.0.1] - 2026-12-22

### Changed
- **Questie Journey-Grade `Standard WoW` Theme Overhaul (`ForeverNemesisUI.lua`):**
  - Upgraded `Standard WoW` (`wow`) theme to warm charcoal-umber `#16120E` outer frame + `#94754A` antique bronze-gold border, `#201912` header bar with `1px` `#6E5636` bottom bronze hairline divider, and razor-sharp `1px`-bordered `#100D0A` deep espresso split-panes (`#59472F`).
  - Added Questie-style `1px` custom button skinning in `Standard WoW` mode (top folder tabs with open bottom & `2px` gold top bar, `#591616` dark-crimson primary CTAs with `#8C6E42` antique-gold borders, `#2C2515` + `#E6C245` active gold chips, `#1D1712` dark-umber secondary buttons, and clean restoration on `IllusoryBias Navy & Gold`), **Right-Edge Vertical Icon Book-Tabs** (`Kill Ledger`, `Tracked Hit List`, `Settings & Audio`) with `2px` glowing gold inner frames, warm golden-amber selected nemesis row highlighting, and live `WOWEngineDB.uiTheme` / `NS.Theme` synchronization.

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

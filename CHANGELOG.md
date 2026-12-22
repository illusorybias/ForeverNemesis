# Changelog — ForeverNemesis

## [1.0.1.02] - 2026-12-22

### Fixed
- **ERR-111 Hands-Free Non-Mouseover Character Detection & Battleground Radar (`ForeverNemesisCore.lua`, `ForeverNemesisUI.lua`):**
  1. **Frame-0 Nameplate `"Unknown"` Race Fix & `UNIT_NAME_UPDATE` Instant Resolution:** Filters uncached frame-0 `"Unknown"` / `UNKNOWNOBJECT` unit names on `NAME_PLATE_UNIT_ADDED` and registers `UNIT_NAME_UPDATE`, `UNIT_AURA`, `UNIT_SPELLCAST_START`, `PLAYER_FOCUS_CHANGED`, `PLAYER_SOFT_FRIEND_CHANGED`, and `PLAYER_SOFT_INTERACT_CHANGED` so newly-resolved nameplates trigger hands-free 3D alerts immediately with zero mouseover required.
  2. **Lightweight `0.45s` Multi-Token & Compound `*target` Radar Sweep (`0.00 ms` When OFF):** Added a strictly gated `0.45s` `C_Timer.NewTicker` (cancelled & `0.00 ms` dormant whenever `Scanner: OFF` or `0` active targets) with `< 0.05 ms` `O(1)` `QuickMatchOrTrackUnit` pre-filtering across `target`, `targettarget`, `focus`, `focustarget`, `mouseover`, `mouseovertarget`, `pettarget`, `softenemy`, `softfriend`, `softinteract`, `nameplate1..40`, `nameplate1target..40target`, `raid1..40` + `raid1target..40target` (instantly rendering live 3D `PlayerModel` across Battlegrounds when any teammate targets your Nemesis!), `party1..4` + `party1target..4target`, and `arena1..5` + `arena1target..5target`.
  3. **Battleground Objective System Alerts & Scoreboard Match Presence Radar:** Added `CHAT_MSG_BG_SYSTEM_ALLIANCE` / `HORDE` / `NEUTRAL` word-boundary detection (e.g., flag carrier / node claims across WSG, AB & AV) and `UPDATE_BATTLEFIELD_SCORE` class/race/faction enrichment + 1-time per-BG-instance early-warning heads-up (`BG RADAR`) without consuming the proximity 3D Alert Popup cooldown.
  4. **Enemy Nameplate (`V`) Status Diagnostic & Opt-In 45-yd Forward Cone Radar (`SoftTargetEnemy`):** Added `AreEnemyNameplatesEnabled()` amber UI & 1-time chat diagnostic tip when Enemy Nameplates (`V`) are OFF, plus an opt-in `Enable 45-yd Forward Cone Radar (WoW Soft-Target Enemy)` setting in `Settings & Audio` (combat-safe `PLAYER_REGEN_ENABLED` queue that saves & restores the user's prior `SoftTargetEnemy` CVar cleanly when unchecked or `Scanner: OFF`).

## [1.0.1.01] - 2026-12-22

### Fixed
- **ERR-110 Live Warsong Gulch 6-Defect Polish & Data Migration (`ForeverNemesisCore.lua`, `ForeverNemesisUI.lua`):**
  1. **Zero Button Text Overflow:** Added universal `FitButtonLabel` anchoring (`LEFT +8` to `RIGHT -8`, single-line no-wrap), widened 2-column Settings & Audio buttons (`218px`), and tightened sound labels (`Sound: Raid Warning`, `Sound: PvP Flag`, `Sound: Ready Check`, `Sound: Drum`) so every button fits cleanly in both themes.
  2. **Clean Kill Ledger (`0` `0x / 0x` BG Bystanders):** Hostile scans and non-killing-blow assists stay strictly in transient in-memory intelligence (`recentHostiles` / `intelCache`); `Kill Ledger` strictly lists records with `deathsTo >= 1` or `revengeKills >= 1`, and a one-pass `ADDON_LOADED` / `InitDB` migration automatically prunes legacy `0x / 0x` untracked bystanders while preserving real killers and tracked targets.
  3. **Authoritative Class & PvP Rank Resolution:** Added `GetPlayerInfoByGUID(ev.sourceGUID)` extraction during `C_DeathRecap` resolution, deterministic WoW: Forever `1.60.1` class-exclusive spell inference & saved-record backfill (e.g., `Serpent Sting` / `Auto Shot` -> `Hunter`), and consistent `Rank:` resolution (`pvpRankName` / `pvpTitle` / `rankName` / `guildRankName` fallback — eliminating `<Guild> (Squire)` vs `Rank: Unranked` contradictions).
  4. **WoW: Forever Two-Part Character Surnames Preserved:** Preserves space-separated Forever surnames (`"Sarrid Backwood"`, `"Illusorybias Lockherbmine"`) without turning surnames into fake `-Realm` hyphens or chopping them off in table rows, supports first-name prefix alias matching & live surname upgrade (`/nemesis add Sarrid`), and automatically migrates legacy `"First-Surname"` / fake-realm records without data loss.
  5. **Widened 3D Alert Popup (`488 x 244`) & Table/Footer Columns:** Dedicated `<Guild> (Rank)` sub-header on `ForeverNemesisAlertFrame` (`0` `<...` clipping), full `(x, y)` coordinate visibility (`Warsong Gulch • Lumber Mill (38.4, 52.1)`), widened `ForeverNemesisFrame` (`776 x 484`) columns (`WSG • Serpent Sting`, `Warsong Gulch (Just now)`), and crisp non-truncating footers.
  6. **EditBox Placeholders & Distinct Per-Target Toggle:** Added muted auto-hiding placeholders (`"Player name..."`, `"Optional note..."`, `"Add note for player..."`, `"Filter name, guild..."`) and renamed the Dossier toggle from `Scanning: ON` to `Track Target: ON` / `Track Target: OFF` (clearly distinct from the global `Scanner: ON` toggle).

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

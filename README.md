# ForeverNemesis (`v1.0.1.02`) — PvP Kill Ledger & 3D Character Auto-Scanner

Built exclusively for **World of Warcraft: Forever (`1.60.1` / `Interface 16001`)** by **IllusoryBias**.

> Supports **both** slash command families out of the box: **`/nemesis`** (`/fn`, `/forevernemesis`) **and** **`/vengeance`** (`/vengance`, `/fv`, `/forevervengeance`).

## Features

- **Automatic PvP Kill Ledger (`Times They Killed You` + Revenge Kills):**
  - Uses Blizzard's authoritative **`C_DeathRecap`** (`0.40s` and `1.25s` deduplicated checks per death) paired with a 12-second **Hostile Player Engagement Intelligence** fallback — **100% `Interface 16001` compliant** with **zero** restricted combat-log hooks.
  - Records every enemy player who kills you, kill count, killing-blow spell & damage, assisting enemy players, zone + `(x, y)` coordinates, and **Revenge Kills** whenever you slay them back (`CHAT_MSG_COMBAT_HONOR_GAIN` + nearby enemy corpse confirmation).
- **Manual Hit List & 6-Layer NPCScan-Style Character Auto-Scanner (`0.00 ms` When OFF):**
  - Add any character manually (`+ Add Nemesis`, `+ Add Target`, 1-click `[+]` on any Kill Ledger row, or `/nemesis add <Name>`).
  - Toggle the **6-Layer Auto-Scanner** ON or OFF in 1 click via the compact draggable **Status Pill**, header toggle, minimap button, or `/nemesis on|off|toggle`.
  - Actively scans **Nameplates** (`UNIT_NAME_UPDATE` + `0.45s` hands-free sweep), **Teammate & Nameplate `*target` Tokens** (`raid1target..40target`, `party1target..4target`, `nameplate1target..40target`), **Battleground Flag/Objective System Announcements & BG Scoreboard Presence Radar**, **Opt-In 45-yd Forward Cone (`SoftTargetEnemy`)**, **Mouseover**, **Target / Focus**, **Nearby Emotes/Speech** (catching stealthed enemy Rogues/Druids emoting nearby!), and optional **Party Sighting Relays**.
- **NPCScan-Style 3D Character Model & Live Pulled Stats Alert Card:**
  - Displays a rotatable 3D **`PlayerModel`** viewport (with live upgrade the instant a unit token enters range) alongside every pullable character stat: **Name-Realm**, **Class**, **Race**, **Gender**, **Level / `??` Skull**, **Guild & Guild Rank**, **PvP Honor Rank**, **HP & Power**, **Range Band**, **Zone & Coordinates**, and **Killed You / Revenge Score**.
  - Includes an out-of-combat **`/targetexact <Name>`** 1-click button (`UIParent`-parented `SecureActionButtonTemplate` overlay — `0` `Secure*` children inside `ForeverNemesisAlertFrame` so `[X]` / `ESC` closes cleanly even mid-combat!) and **`[Pin Spot]`** waypoint integration (`WOWEngine`, `TomTom`, or Blizzard User Waypoints).
- **Dual Visual Themes & Zero-Conflict `WOWEngine` Integration:**
  - Switch anytime between **IllusoryBias Navy, Crimson & Gold** and **Standard WoW** styling.
  - Runs standalone or yields/syncs seamlessly with **`WOWEngine`** via `IllusoryBiasHub`.

## Quick Commands

| Command | Action |
| --- | --- |
| `/nemesis` or `/vengeance` (`/fn`, `/fv`) | Toggle main Kill Ledger, Hit List & 3D Character Dossier window |
| `/nemesis add <Name> [Note]` | Add a character to your Auto-Scanner Hit List (or `/nemesis add target`) |
| `/nemesis remove <Name>` | Remove a character from your Auto-Scanner Hit List |
| `/nemesis on` / `off` / `toggle` | Turn the 6-Layer NPCScan Auto-Scanner ON or OFF |
| `/nemesis cone` (`on` / `off`) | Toggle opt-in 45-yd Forward Cone Radar (`SoftTargetEnemy`) |
| `/nemesis test` | Preview the 3D Character Model & Live Stats Alert Popup anywhere |
| `/nemesis pill` | Show or hide the compact on-screen Scanner Status Pill |
| `/nemesis guide` | Open the 4-Step Interactive In-Game Tutorial |
| `/nemesis theme` | Switch between IllusoryBias Navy & Gold and Standard WoW themes |

## License

100% Free Forever (MIT License) & 100% Blizzard Addon Policy / TOS Compliant.

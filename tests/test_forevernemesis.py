#!/usr/bin/env python3
"""
ForeverNemesis v1.0.0 Comprehensive Triple-Check Lua Runtime, Behavioral & 2D Layout Verification Suite
Verifies:
  1. Static Lua Syntax, Escape, Block-Balance, ERR-108 Dot-vs-Colon & Interface 16001 / Blizzard TOS Validator
  2. Strict runtime C++ `rawequal(self, widget)` trap on EVERY widget method + C++ `ADDON_ACTION_FORBIDDEN` trap on COMBAT_LOG_*
  3. Scenario 1: PvP Death via Blizzard `C_DeathRecap` (`PLAYER_DEAD` -> 0.40s & 1.25s timers) with pulled enemy character stats
     (Class, Race, Gender, Level, Guild/Rank, PvP Honor Rank, Max HP, Killing-Blow Spell & Crit Damage, Zone/Coords) + 0 double-counting!
  4. Scenario 2: Fallback 12s Hostile Engagement Death Attribution (no "Player-" GUID in DeathRecap) + Self-Damage Suicide Exclusion!
  5. Scenario 3: Manual Hit List Add + Slash Aliases (`/nemesis`, `/fn`, `/vengeance`, `/vengance`, `/fv`) + 6-Layer NPCScan Auto-Scanner
     (Nameplate, Mouseover, Target, Unit Target, Soft-Enemy, Stealthed Nearby Emote + Live 3D `PlayerModel:SetUnit` Upgrade!)
     + 45s Cooldown + Scanner OFF 0-alert Dormancy + UIParent-parented `ForeverNemesisTargetSecureBtn` `/targetexact` + Mid-Combat `[X]` Close (`0` taint / `0` blocked)!
  6. Scenario 4: Revenge Kills (`CHAT_MSG_COMBAT_HONOR_GAIN` + Nearby Enemy Corpse Confirmation + 60s Per-Victim Deduplication)!
  7. Scenario 5: 2D Sibling Bounding-Box Overlap Solver across `ForeverNemesisFrame` (all 3 Tabs + 3D Dossier), `ForeverNemesisAlertFrame`,
     `ForeverNemesisGuideFrame` (all 4 steps), and `ForeverNemesisPillFrame` in BOTH `IllusoryBias Navy/Gold` and `Standard WoW` themes!
"""
from __future__ import annotations

import sys
from pathlib import Path
from lupa import LuaRuntime

NEMESIS_ROOT = Path(r"C:\Users\gerdt\Github\ForeverNemesis")
WOWENGINE_ROOT = Path(r"C:\Users\gerdt\Github\WOWEngine")
sys.path.insert(0, str(WOWENGINE_ROOT / "agent"))
import lua_validator  # noqa: E402

PASS_COUNT = 0


def check(cond: bool, msg: str) -> None:
    global PASS_COUNT
    if not cond:
        raise AssertionError(f"ASSERTION FAILED: {msg}")
    PASS_COUNT += 1


# 0. Static Validator Gate
errs = lua_validator.validate_repo(NEMESIS_ROOT)
check(len(errs) == 0, f"lua_validator failed on ForeverNemesis: {errs}")
print("[PASS 0] lua_validator.py 0 errors across standalone ForeverNemesis")

LUA_HARNESS = r"""
_G = _G or {}
unpack = unpack or table.unpack
BackdropTemplateMixin = {}
UISpecialFrames = {}
SlashCmdList = {}
FORBIDDEN_LOG = {}
BLOCKED_LOG = {}
CHAT_LOG = {}
SOUNDS_PLAYED = {}
RAID_WARNINGS = {}
CVAR_WRITES = {}
STATE_DRIVERS = {}
ALL_FRAMES = {}
TIMERS = {}
_G.UNKNOWNOBJECT = "Unknown"

local FORBIDDEN_EVENTS = {
    ["COMBAT_LOG_EVENT_UNFILTERED"] = true,
    ["COMBAT_LOG_EVENT"] = true,
}

STATE = {
    nowWall = 1766400000,
    nowMono = 1000.0,
    inCombat = false,
    isDead = false,
    inGroup = false,
    inRaid = false,
    inInstance = false,
    instanceType = "none",
    cvarKeyDown = true,
    cvars = {
        nameplateShowEnemies = "1",
        nameplateShowFriends = "0",
        SoftTargetEnemy = "0",
    },
    bgScores = {},
    zone = "Stranglethorn Vale",
    subZone = "Nesingwary's Expedition",
    mapID = 1434,
    mapX = 0.384,
    mapY = 0.712,
    units = {
        player = {
            exists = true, isPlayer = true, name = "Kenny", realm = "Forever",
            guid = "Player-16001-00000001", classLoc = "Mage", classFile = "MAGE",
            raceLoc = "Human", raceFile = "Human", sex = 2, level = 60,
            faction = "Alliance", guild = "South Park", guildRank = "Officer",
            pvpRank = 7, pvpRankName = "Knight-Lieutenant",
            hp = 3400, maxHP = 3400, powerType = 0, powerTok = "MANA", power = 5800, maxPower = 5800,
            enemy = false, dead = false, combat = false,
        },
    },
    recapEvents = {},
}

function issecretvalue(v) return type(v) == "table" and v.__secret == true end
function time() return STATE.nowWall end
function GetTime() return STATE.nowMono end
function InCombatLockdown() return STATE.inCombat == true end
function IsInGroup() return STATE.inGroup == true or STATE.inRaid == true end
function IsInRaid() return STATE.inRaid == true end
function IsInInstance() return STATE.inInstance == true, STATE.instanceType or "none" end
function RequestBattlefieldScoreData() STATE.bgScoreRequested = (STATE.bgScoreRequested or 0) + 1 end
function GetNumBattlefieldScores() return #(STATE.bgScores or {}) end
function GetBattlefieldScore(idx)
    local row = STATE.bgScores and STATE.bgScores[idx]
    if not row then return nil end
    return row.name, row.kb or 0, row.hk or 0, row.deaths or 0, row.honor or 0,
        row.faction, row.rank or 0, row.raceLoc, row.classLoc, row.classFile
end
RaidWarningFrame = {}
function RaidNotice_AddMessage(_, msg, colorInfo)
    table.insert(RAID_WARNINGS, { text = tostring(msg or ""), color = colorInfo })
end
function GetRealZoneText() return STATE.zone end
function GetZoneText() return STATE.zone end
function GetSubZoneText() return STATE.subZone end
function GetCursorPosition() return 500, 500 end

function GetCVarBool(k)
    if k == "ActionButtonUseKeyDown" then return STATE.cvarKeyDown end
    local v = STATE.cvars and STATE.cvars[k]
    return v == "1" or v == "true"
end
function GetCVar(k)
    if k == "ActionButtonUseKeyDown" then return STATE.cvarKeyDown and "1" or "0" end
    if STATE.cvars and STATE.cvars[k] ~= nil then return tostring(STATE.cvars[k]) end
    return "0"
end
function SetCVar(k, v)
    STATE.cvars = STATE.cvars or {}
    STATE.cvars[k] = tostring(v)
    table.insert(CVAR_WRITES, { key = k, val = tostring(v), inCombat = STATE.inCombat == true })
end
C_CVar = { GetCVar = GetCVar, GetCVarBool = GetCVarBool, SetCVar = SetCVar }

function PlaySound(id) table.insert(SOUNDS_PLAYED, id) end

-- Forbidden Interface 16001 traps
function CombatLogGetCurrentEventInfo()
    table.insert(FORBIDDEN_LOG, "CombatLogGetCurrentEventInfo")
    error("ADDON_ACTION_FORBIDDEN")
end
C_CombatLog = setmetatable({}, {
    __index = function(_, k)
        return function()
            table.insert(FORBIDDEN_LOG, "C_CombatLog." .. tostring(k))
            error("ADDON_ACTION_FORBIDDEN")
        end
    end,
})

local function U(tok)
    if type(tok) ~= "string" then return nil end
    if STATE.units[tok] then return STATE.units[tok] end
    if string.sub(tok, -6) == "target" then
        local base = string.sub(tok, 1, #tok - 6)
        local bu = STATE.units[base]
        if bu and bu.targetUnit and STATE.units[bu.targetUnit] then
            return STATE.units[bu.targetUnit]
        end
    end
    return nil
end

function UnitExists(u) local d = U(u); return d ~= nil and d.exists ~= false end
function UnitIsPlayer(u) local d = U(u); return d ~= nil and d.isPlayer == true end
function UnitIsUnit(a, b)
    local da, db = U(a), U(b)
    return da ~= nil and db ~= nil and da.guid ~= nil and da.guid == db.guid
end
function UnitName(u) local d = U(u); if not d then return nil end; return d.name, d.realm end
function UnitFullName(u) local d = U(u); if not d then return nil end; return d.name, d.realm end
function UnitGUID(u) local d = U(u); return d and d.guid or nil end
function UnitClass(u) local d = U(u); if not d then return nil end; return d.classLoc, d.classFile end
function UnitRace(u) local d = U(u); if not d then return nil end; return d.raceLoc, d.raceFile end
function UnitSex(u) local d = U(u); return d and d.sex or 2 end
function UnitLevel(u) local d = U(u); return d and d.level or 60 end
function UnitFactionGroup(u) local d = U(u); return d and d.faction or "Alliance" end
function UnitClassification(u) local d = U(u); return (d and d.classification) or "normal" end
function GetGuildInfo(u) local d = U(u); if not d or not d.guild then return nil end; return d.guild, d.guildRank or "Member", 2 end
function UnitPVPRank(u) local d = U(u); return d and d.pvpRank or 0 end
function GetPVPRankInfo(r)
    for _, d in pairs(STATE.units) do
        if d.pvpRank == r and d.pvpRankName then return d.pvpRankName, r end
    end
    return "Centurion", r
end
function UnitHealth(u) local d = U(u); return d and d.hp or 0 end
function UnitHealthMax(u) local d = U(u); return d and d.maxHP or 0 end
function UnitPowerType(u) local d = U(u); return (d and d.powerType) or 0, (d and d.powerTok) or "MANA" end
function UnitPower(u) local d = U(u); return d and d.power or 0 end
function UnitPowerMax(u) local d = U(u); return d and d.maxPower or 0 end
function UnitIsEnemy(a, b)
    local da, db = U(a), U(b)
    if not da or not db then return false end
    return da.faction ~= db.faction or db.enemy == true
end
function UnitCanAttack(a, b) return UnitIsEnemy(a, b) end
function UnitAffectingCombat(u) local d = U(u); return d ~= nil and d.combat == true end
function UnitIsDeadOrGhost(u)
    if u == "player" then return STATE.isDead == true end
    local d = U(u)
    return d ~= nil and d.dead == true
end
function CheckInteractDistance(u, idx) return UnitExists(u) and idx == 1 end
function UnitInRange(u) return UnitExists(u) end
function GetPlayerInfoByGUID(guid)
    for _, d in pairs(STATE.units) do
        if d.guid == guid then
            return d.classLoc, d.classFile, d.raceLoc, d.raceFile, d.sex, d.name, d.realm
        end
    end
    return nil
end

C_Map = {
    GetBestMapForUnit = function(u) return STATE.mapID end,
    GetPlayerMapPosition = function(mapID, u)
        return {
            x = STATE.mapX,
            y = STATE.mapY,
            GetXY = function(self) return self.x, self.y end,
        }
    end,
    SetUserWaypoint = function(pt) LAST_WAYPOINT = pt end,
}
UiMapPoint = {
    CreateFromCoordinates = function(m, x, y) return { mapID = m, x = x, y = y } end,
}
C_SuperTrack = {
    SetSuperTrackedUserWaypoint = function(v) LAST_SUPERTRACK = v end,
}
C_DeathRecap = {
    HasRecapEvents = function() return #STATE.recapEvents > 0 end,
    GetRecapEvents = function() return STATE.recapEvents end,
}
C_Spell = {
    GetSpellName = function(id)
        if id == 8676 then return "Ambush" end
        return "Spell#" .. tostring(id)
    end,
}
C_ChatInfo = {
    RegisterAddonMessagePrefix = function() return true end,
    SendAddonMessage = function() return true end,
}
C_Timer = {
    After = function(sec, fn)
        table.insert(TIMERS, { due = STATE.nowMono + (tonumber(sec) or 0), fn = fn, cancelled = false })
    end,
    NewTicker = function(sec, fn)
        local interval = math.max(0.05, tonumber(sec) or 0.45)
        local entry = {
            due = STATE.nowMono + interval,
            interval = interval,
            fn = fn,
            cancelled = false,
            Cancel = function(selfT) selfT.cancelled = true end,
            IsCancelled = function(selfT) return selfT.cancelled == true end,
        }
        table.insert(TIMERS, entry)
        return entry
    end,
}

function AdvanceTime(dt)
    local targetTime = STATE.nowMono + dt
    STATE.nowWall = STATE.nowWall + math.floor(dt)
    local guard = 0
    while guard < 1500 do
        guard = guard + 1
        for i = #TIMERS, 1, -1 do
            if TIMERS[i].cancelled then table.remove(TIMERS, i) end
        end
        local nextIdx, bestDue = nil, nil
        for i, t in ipairs(TIMERS) do
            if (not t.cancelled) and t.due <= targetTime + 0.0001 and (not bestDue or t.due < bestDue) then
                bestDue = t.due
                nextIdx = i
            end
        end
        if not nextIdx then break end
        local item = TIMERS[nextIdx]
        STATE.nowMono = item.due
        if item.interval then
            item.due = item.due + item.interval
            item.fn(item)
        else
            table.remove(TIMERS, nextIdx)
            item.fn()
        end
    end
    STATE.nowMono = targetTime
end

-- Strict C++ Widget Simulator with `rawequal(self, w)` Dot-vs-Colon Trap & Combat Lockdown Protection!
local function NewWidget(frameType, name, parent, template)
    local w = {
        _type = frameType,
        _name = name,
        _parent = parent,
        _template = tostring(template or ""),
        _isSecure = string.find(tostring(template or ""), "Secure", 1, true) ~= nil,
        _shown = true,
        _width = 100,
        _height = 24,
        _alpha = 1.0,
        _strata = (parent and parent._strata) or "MEDIUM",
        _level = ((parent and parent._level) or 5) + 1,
        _points = {},
        _scripts = {},
        _events = {},
        _attrs = {},
        _children = {},
        _regions = {},
        _text = "",
        _enabled = true,
        _checked = false,
        _unitSet = nil,
    }
    if parent and type(parent._children) == "table" then
        table.insert(parent._children, w)
    end

    local function hasSecureDescendant(node)
        if node._isSecure then return true end
        for _, ch in ipairs(node._children or {}) do
            if hasSecureDescendant(ch) then return true end
        end
        return false
    end

    function w:GetName() return self._name end
    function w:GetObjectType() return self._type end
    function w:GetParent() return self._parent end
    function w:SetParent(p) self._parent = p end
    function w:IsShown() return self._shown == true end
    function w:Show()
        if STATE.inCombat and hasSecureDescendant(self) then
            table.insert(BLOCKED_LOG, "Show() in combat on secure frame: " .. tostring(self._name))
        end
        local wasHidden = not self._shown
        self._shown = true
        if wasHidden and self._scripts["OnShow"] then self._scripts["OnShow"](self) end
    end
    function w:Hide()
        if STATE.inCombat and hasSecureDescendant(self) then
            table.insert(BLOCKED_LOG, "Hide() in combat on secure frame: " .. tostring(self._name))
        end
        local wasShown = self._shown
        self._shown = false
        if wasShown and self._scripts["OnHide"] then self._scripts["OnHide"](self) end
    end
    function w:SetShown(val) if val then self:Show() else self:Hide() end end
    function w:SetSize(width, height) self._width = tonumber(width) or self._width; self._height = tonumber(height) or self._height end
    function w:SetWidth(width) self._width = tonumber(width) or self._width end
    function w:SetHeight(height) self._height = tonumber(height) or self._height end
    function w:GetWidth() return self._width end
    function w:GetHeight() return self._height end
    function w:GetSize() return self._width, self._height end
    function w:SetFrameStrata(s) self._strata = s end
    function w:GetFrameStrata() return self._strata end
    function w:SetFrameLevel(l)
        if STATE.inCombat and hasSecureDescendant(self) then
            table.insert(BLOCKED_LOG, "SetFrameLevel() in combat on secure frame: " .. tostring(self._name))
        end
        self._level = tonumber(l) or self._level
    end
    function w:GetFrameLevel() return self._level end
    function w:SetToplevel(v) self._toplevel = (v ~= false) end
    function w:SetClampedToScreen() end
    function w:SetMovable() end
    function w:EnableMouse() end
    function w:RegisterForDrag() end
    function w:RegisterForClicks() end
    function w:StartMoving() end
    function w:StopMovingOrSizing() end
    function w:SetBackdrop(b) self._backdrop = b end
    function w:SetBackdropColor(...) self._bgColor = { ... } end
    function w:SetBackdropBorderColor(...) self._borderColor = { ... } end
    function w:SetAttribute(k, v)
        if STATE.inCombat and self._isSecure then
            table.insert(BLOCKED_LOG, "SetAttribute() in combat on secure frame: " .. tostring(self._name))
        end
        self._attrs[k] = v
    end
    function w:GetAttribute(k) return self._attrs[k] end
    function w:ClearAllPoints() self._points = {} end
    function w:SetPoint(point, relTo, relPoint, x, y)
        if type(relTo) == "number" or relTo == nil then
            y = relPoint; x = relTo; relTo = self._parent or UIParent; relPoint = point
        elseif type(relPoint) == "number" then
            y = x; x = relPoint; relPoint = point
        end
        if type(relTo) == "string" then relTo = _G[relTo] or self._parent or UIParent end
        table.insert(self._points, {
            point = tostring(point or "CENTER"),
            relTo = relTo or self._parent or UIParent,
            relPoint = tostring(relPoint or point or "CENTER"),
            x = tonumber(x) or 0,
            y = tonumber(y) or 0,
        })
    end
    function w:SetAllPoints(relTo)
        relTo = relTo or self._parent or UIParent
        self._points = {
            { point = "TOPLEFT", relTo = relTo, relPoint = "TOPLEFT", x = 0, y = 0 },
            { point = "BOTTOMRIGHT", relTo = relTo, relPoint = "BOTTOMRIGHT", x = 0, y = 0 },
        }
    end
    function w:GetPoint(i)
        local p = self._points[i or 1]
        if not p then return "CENTER", UIParent, "CENTER", 0, 0 end
        return p.point, p.relTo, p.relPoint, p.x, p.y
    end
    function w:GetCenter() return 700, 450 end
    function w:GetEffectiveScale() return 1.0 end
    function w:SetScript(ev, fn) self._scripts[ev] = fn end
    function w:GetScript(ev) return self._scripts[ev] end
    function w:HookScript(ev, fn)
        local prev = self._scripts[ev]
        if prev then self._scripts[ev] = function(...) prev(...); fn(...) end else self._scripts[ev] = fn end
    end
    function w:RegisterEvent(ev)
        if FORBIDDEN_EVENTS[ev] then
            table.insert(FORBIDDEN_LOG, "RegisterEvent:" .. tostring(ev))
            error("ADDON_ACTION_FORBIDDEN: " .. tostring(ev))
        end
        self._events[ev] = true
    end
    function w:UnregisterEvent(ev) self._events[ev] = nil end
    function w:UnregisterAllEvents() self._events = {} end

    function w:SetText(t)
        self._text = tostring(t or "")
        if self._fs then self._fs._text = self._text end
        if self._type == "EditBox" and self._scripts["OnTextChanged"] then
            self._scripts["OnTextChanged"](self, false)
        end
    end
    function w:GetText() return self._text or "" end
    function w:SetTextColor() end
    function w:SetFontObject() end
    function w:SetJustifyH() end
    function w:SetJustifyV() end
    function w:SetWordWrap() end
    function w:SetNonSpaceWrap() end
    function w:SetMaxLines() end
    function w:SetMaxLetters() end
    function w:SetAutoFocus() end
    function w:SetTextInsets() end
    function w:SetFocus()
        self._hasFocus = true
        if self._scripts["OnEditFocusGained"] then self._scripts["OnEditFocusGained"](self) end
    end
    function w:ClearFocus()
        self._hasFocus = false
        if self._scripts["OnEditFocusLost"] then self._scripts["OnEditFocusLost"](self) end
    end
    function w:HasFocus() return self._hasFocus == true end
    function w:SetEnabled(v) self._enabled = (v ~= false) end
    function w:Enable() self._enabled = true end
    function w:Disable() self._enabled = false end
    function w:IsEnabled() return self._enabled ~= false end
    function w:SetChecked(v) self._checked = (v == true or v == 1) end
    function w:GetChecked() return self._checked == true end
    function w:Click(mouseBtn)
        if self._scripts["OnClick"] then self._scripts["OnClick"](self, mouseBtn or "LeftButton") end
        if self._scripts["PostClick"] then self._scripts["PostClick"](self, mouseBtn or "LeftButton") end
    end
    function w:SetTexture(tex) self._texture = tex end
    function w:SetColorTexture(r, g, b, a) self._colorTex = { r, g, b, a } end
    function w:SetVertexColor() end
    function w:SetTexCoord() end
    function w:SetHighlightTexture() end

    -- PlayerModel 3D methods
    if frameType == "PlayerModel" then
        function w:ClearModel() self._unitSet = nil end
        function w:SetUnit(u) self._unitSet = u; return true end
        function w:SetPortraitZoom(z) self._zoom = z end
        function w:SetFacing(f) self._facingVal = f end
    end

    if frameType == "Texture" then
        function w:CreateAnimationGroup()
            local ag = {}
            function ag:SetLooping() end
            function ag:CreateAnimation()
                local anim = {}
                function anim:SetFromAlpha() end
                function anim:SetToAlpha() end
                function anim:SetDuration() end
                function anim:SetScale() end
                return anim
            end
            function ag:Play() end
            function ag:Stop() end
            return ag
        end
    end

    if frameType == "GameTooltip" then
        function w:SetOwner() end
        function w:AddLine() end
        function w:Hide() self._shown = false end
    end

    function w:CreateTexture(rName)
        local tex = NewWidget("Texture", rName, self)
        table.insert(self._regions, tex)
        return tex
    end
    function w:CreateFontString(rName)
        local fs = NewWidget("FontString", rName, self)
        fs._height = 14
        table.insert(self._regions, fs)
        return fs
    end
    function w:GetFontString()
        if not self._fs then
            self._fs = self:CreateFontString(nil)
            self._fs._text = self._text or ""
        end
        return self._fs
    end

    -- Wrap EVERY public widget method in strict C++ `rawequal(self, w)` enforcement!
    for k, fn in pairs(w) do
        if type(k) == "string" and string.sub(k, 1, 1) ~= "_" and type(fn) == "function" then
            local origFn = fn
            w[k] = function(selfArg, ...)
                assert(rawequal(selfArg, w),
                    string.format("Dot '.' used instead of colon ':' on C++ widget method %s:%s(...)!", tostring(w._name or w._type), k))
                return origFn(selfArg, ...)
            end
        end
    end

    if name then _G[name] = w end
    table.insert(ALL_FRAMES, w)
    return w
end

UIParent = NewWidget("Frame", "UIParent", nil)
UIParent:SetSize(1600, 900)
UIParent._points = { { point = "TOPLEFT", relTo = nil, relPoint = "TOPLEFT", x = 0, y = 0 } }
Minimap = NewWidget("Frame", "Minimap", UIParent)
Minimap:SetSize(140, 140)
GameTooltip = NewWidget("GameTooltip", "GameTooltip", UIParent)
DEFAULT_CHAT_FRAME = { AddMessage = function(_, msg) table.insert(CHAT_LOG, msg) end }

function CreateFrame(frameType, name, parent, template)
    return NewWidget(frameType, name, parent or UIParent, template)
end
function RegisterStateDriver(btn, attr, drv) STATE_DRIVERS[btn] = drv end
function UnregisterStateDriver(btn, attr) STATE_DRIVERS[btn] = nil end

function FireEvent(ev, ...)
    for _, f in ipairs(ALL_FRAMES) do
        if f._events and f._events[ev] and type(f._scripts["OnEvent"]) == "function" then
            f._scripts["OnEvent"](f, ev, ...)
        end
    end
end

-- 2D Bounding-Box Overlap Solver (Checks BOTH interactive sibling widgets AND sibling FontStrings!)
function ResolveFrameRects(rootFrame)
    local cache = {}
    local visiting = {}

    local function anchorCoord(rect, pt)
        local l, t, r, b = rect.left, rect.top, rect.right, rect.bottom
        local cx, cy = (l + r) * 0.5, (t + b) * 0.5
        if pt == "TOPLEFT" then return l, t
        elseif pt == "TOP" then return cx, t
        elseif pt == "TOPRIGHT" then return r, t
        elseif pt == "LEFT" then return l, cy
        elseif pt == "CENTER" then return cx, cy
        elseif pt == "RIGHT" then return r, cy
        elseif pt == "BOTTOMLEFT" then return l, b
        elseif pt == "BOTTOM" then return cx, b
        elseif pt == "BOTTOMRIGHT" then return r, b
        end
        return cx, cy
    end

    local function solve(w)
        if w == nil or w == UIParent then
            return { left = 0, top = 0, right = 1600, bottom = 900 }
        end
        if cache[w] then return cache[w] end
        if visiting[w] then
            return { left = 0, top = 0, right = w._width or 100, bottom = w._height or 24 }
        end
        visiting[w] = true

        local width = tonumber(w._width) or 100
        local height = tonumber(w._height) or 24
        local pts = w._points or {}
        local left, top, right, bottom = nil, nil, nil, nil

        for _, p in ipairs(pts) do
            local refRect = solve(p.relTo or w._parent or UIParent)
            local rx, ry = anchorCoord(refRect, p.relPoint)
            local ax = rx + (tonumber(p.x) or 0)
            local ay = ry - (tonumber(p.y) or 0)
            local pt = p.point
            if string.find(pt, "LEFT", 1, true) then left = ax
            elseif string.find(pt, "RIGHT", 1, true) then right = ax
            else left = ax - width * 0.5; right = ax + width * 0.5 end

            if string.find(pt, "TOP", 1, true) then top = ay
            elseif string.find(pt, "BOTTOM", 1, true) then bottom = ay
            else top = ay - height * 0.5; bottom = ay + height * 0.5 end
        end

        if left and not right then right = left + width end
        if right and not left then left = right - width end
        if top and not bottom then bottom = top + height end
        if bottom and not top then top = bottom - height end
        if not left then left, right = 400, 400 + width end
        if not top then top, bottom = 200, 200 + height end

        local res = { left = left, top = top, right = right, bottom = bottom }
        cache[w] = res
        visiting[w] = nil
        return res
    end

    local overlaps = {}
    local function inspectParent(p)
        local interactive = {}
        for _, ch in ipairs(p._children or {}) do
            if ch._shown and (ch._type == "Button" or ch._type == "CheckButton" or ch._type == "EditBox" or ch._type == "Slider") then
                table.insert(interactive, ch)
            end
            if ch._shown then inspectParent(ch) end
        end
        for i = 1, #interactive do
            for j = i + 1, #interactive do
                local a, b = interactive[i], interactive[j]
                local ra, rb = solve(a), solve(b)
                local ix = math.min(ra.right, rb.right) - math.max(ra.left, rb.left)
                local iy = math.min(ra.bottom, rb.bottom) - math.max(ra.top, rb.top)
                if ix > 0.5 and iy > 0.5 then
                    table.insert(overlaps, string.format("WIDGET %s <-> %s (%.1fx%.1f)",
                        tostring(a._name or a._text or a._type), tostring(b._name or b._text or b._type), ix, iy))
                end
            end
        end

        local texts = {}
        for _, rg in ipairs(p._regions or {}) do
            if rg._shown and rg._type == "FontString" and (rg._text or "") ~= "" then
                table.insert(texts, rg)
            end
        end
        for i = 1, #texts do
            for j = i + 1, #texts do
                local a, b = texts[i], texts[j]
                local ra, rb = solve(a), solve(b)
                local ix = math.min(ra.right, rb.right) - math.max(ra.left, rb.left)
                local iy = math.min(ra.bottom, rb.bottom) - math.max(ra.top, rb.top)
                if ix > 0.5 and iy > 0.5 then
                    table.insert(overlaps, string.format("TEXT '%s' <-> '%s' (%.1fx%.1f)",
                        tostring(a._text), tostring(b._text), ix, iy))
                end
            end
        end
    end

    solve(rootFrame)
    inspectParent(rootFrame)
    return overlaps
end
"""

lua = LuaRuntime(unpack_returned_tuples=True)
lua.execute(LUA_HARNESS)

# Load TOC files in exact order
ns_tbl = lua.table()
load_fn = lua.eval("load or loadstring")
toc_lines = (NEMESIS_ROOT / "ForeverNemesis.toc").read_text(encoding="utf-8").splitlines()
loaded_files = []
for raw in toc_lines:
    line = raw.strip()
    if not line or line.startswith("#"):
        continue
    fpath = NEMESIS_ROOT / line
    check(fpath.exists(), f"TOC file missing: {fpath}")
    chunk = load_fn(fpath.read_text(encoding="utf-8"), f"@{fpath.name}")
    chunk("ForeverNemesis", ns_tbl)
    loaded_files.append(fpath.name)

check(loaded_files == ["IllusoryBiasHub.lua", "ForeverNemesisCore.lua", "ForeverNemesisUI.lua"], f"Unexpected TOC files: {loaded_files}")
lua.execute('FireEvent("PLAYER_LOGIN"); FireEvent("PLAYER_ENTERING_WORLD")')
check(len(lua.globals().FORBIDDEN_LOG) == 0, "Zero forbidden calls on startup")
print("[PASS 1] Loaded all 3 TOC files cleanly with 0 forbidden calls & strict colon-method enforcement")

# ============================================================================
# SCENARIO 1: PvP Death via C_DeathRecap (`PLAYER_DEAD` -> 0.40s & 1.25s)
# ============================================================================
lua.execute(r"""
STATE.units.nameplate3 = {
    exists = true, isPlayer = true, name = "Gankzilla", realm = "Forever",
    guid = "Player-16001-00AABBCC", classLoc = "Rogue", classFile = "ROGUE",
    raceLoc = "Undead", raceFile = "Scourge", sex = 2, level = 60,
    faction = "Horde", guild = "Deathstalkers", guildRank = "Assassin",
    pvpRank = 9, pvpRankName = "Centurion",
    hp = 4410, maxHP = 4410, powerType = 3, powerTok = "ENERGY", power = 100, maxPower = 100,
    enemy = true, dead = false, combat = true, targetUnit = "player",
}
FireEvent("NAME_PLATE_UNIT_ADDED", "nameplate3")

STATE.isDead = true
STATE.recapEvents = {
    { timestamp = 1001.0, sourceGUID = "Player-16001-00AABBCC", sourceName = "Gankzilla", spellName = "Cheap Shot", amount = 0, critical = false },
    { timestamp = 1002.5, sourceGUID = "Player-16001-00AABBCC", sourceName = "Gankzilla", spellName = "Ambush", amount = 1540, critical = true, tombstone = true },
}
FireEvent("PLAYER_DEAD")
AdvanceTime(0.45) -- fires 0.40s recap check
AdvanceTime(1.00) -- fires 1.25s recap check (MUST NOT double-count!)
STATE.isDead = false
""")

gank = lua.eval('ForeverNemesisDB.killers["gankzilla"]')
check(gank is not None, "Gankzilla must be recorded in ForeverNemesisDB.killers")
check(int(gank.deathsTo) == 1 and int(gank.deathsToPlayer) == 1, f"deathsTo must be 1 (no double count!), got {gank.deathsTo}")
check(gank.classFile == "ROGUE" and gank.raceLoc == "Undead", f"Class/Race mismatch: {gank.classFile}/{gank.raceLoc}")
check(gank.guildName == "Deathstalkers", f"Guild mismatch: {gank.guildName}")
check(gank.pvpRankName == "Centurion", f"PvP Rank mismatch: {gank.pvpRankName}")
check(int(gank.maxHP) == 4410, f"maxHP mismatch: {gank.maxHP}")
check(gank.lastKillingSpell == "Ambush" and int(gank.lastKillingAmount) == 1540 and bool(gank.lastKillingCrit) is True,
      f"Killing blow mismatch: {gank.lastKillingSpell} / {gank.lastKillingAmount}")
check(gank.lastZone == "Stranglethorn Vale" and abs(float(gank.lastX) - 38.4) < 0.05 and abs(float(gank.lastY) - 71.2) < 0.05,
      f"Zone/coords mismatch: {gank.lastZone} ({gank.lastX}, {gank.lastY})")
print("[PASS 2] Scenario 1: PvP Death via C_DeathRecap recorded all pulled character stats & KB with 0 double-counting")

# ============================================================================
# SCENARIO 2: Fallback 12s Hostile Engagement + Self-Damage Suicide Exclusion
# ============================================================================
lua.execute(r"""
AdvanceTime(5.0)
STATE.units.nameplate3 = nil
-- 2A: Self-damage suicide (Life Tap / Hellfire + Fall damage, no hostile player) -> MUST NOT record player as enemy killer!
STATE.recentHostiles = {}
ForeverNemesis.recentHostiles = {}
STATE.recapEvents = {
    { timestamp = 1010.0, sourceGUID = "Player-16001-00000001", sourceName = "Kenny", spellName = "Hellfire", amount = 850, critical = false },
}
STATE.isDead = true
FireEvent("PLAYER_DEAD")
AdvanceTime(1.5)
STATE.isDead = false
""")
check(lua.eval('ForeverNemesisDB.killers["kenny"]') is None, "Self-damage suicide MUST NOT record self as an enemy killer!")

lua.execute(r"""
AdvanceTime(5.0)
-- 2B: Enemy Warlock "Shadowhex" targets player in combat 2s before cliff fall death (no Player- GUID in DeathRecap)
STATE.units.nameplate1 = {
    exists = true, isPlayer = true, name = "Shadowhex", realm = "Forever",
    guid = "Player-16001-00DDEEFF", classLoc = "Warlock", classFile = "WARLOCK",
    raceLoc = "Orc", raceFile = "Orc", sex = 3, level = -1, -- ?? Skull level test!
    faction = "Horde", guild = "Burning Blade", guildRank = "Warlord",
    pvpRank = 11, pvpRankName = "Lieutenant General",
    hp = 100, maxHP = 100, -- secret/percentage health -> maxHP should gracefully stay unset (< 101)
    enemy = true, dead = false, combat = true, targetUnit = "player",
}
FireEvent("NAME_PLATE_UNIT_ADDED", "nameplate1")
AdvanceTime(2.0)
STATE.recapEvents = {
    { timestamp = 1020.0, environmentalType = "Falling", amount = 3900 },
}
STATE.isDead = true
FireEvent("PLAYER_DEAD")
AdvanceTime(1.5)
STATE.isDead = false
STATE.units.nameplate1 = nil
""")
shex = lua.eval('ForeverNemesisDB.killers["shadowhex"]')
check(shex is not None and int(shex.deathsTo) == 1, "Fallback 12s Hostile Engagement must attribute death to Shadowhex!")
check(bool(shex.isSkullLevel) is True and int(shex.level) == -1, "Skull (-1) level must be tracked cleanly")
print("[PASS 3] Scenario 2: Fallback Hostile Attribution + Self-Suicide Exclusion + ?? Skull Level verified")

# ============================================================================
# SCENARIO 3: Slash Families (/nemesis, /vengeance, /vengance, /fv) + Manual Hit List
#             + 6-Layer NPCScan Auto-Scanner + 3D PlayerModel + Live Upgrade + Combat Safety
# ============================================================================
for alias_idx, expected_slash in enumerate(["/nemesis", "/fn", "/forevernemesis", "/vengeance", "/vengance", "/fv", "/forevervengeance", "/forevervengance"], 1):
    val = lua.eval(f"SLASH_FOREVERNEMESIS{alias_idx}")
    check(val == expected_slash, f"Missing slash alias {expected_slash}, got {val}")

# Add Gankzilla via /vengance (user's exact spelling!) and test stealthed nearby emote -> live 3D upgrade on target!
lua.execute(r"""
SlashCmdList["FOREVERNEMESIS"]("add Gankzilla STV ridge camper")
SlashCmdList["FOREVERNEMESIS"]("on")
""")
check(bool(lua.eval('ForeverNemesisDB.watchlist["gankzilla"] ~= nil and ForeverNemesisDB.watchlist["gankzilla"].enabled == true')),
      "Gankzilla must be on active watchlist")
check(lua.eval('ForeverNemesisDB.watchlist["gankzilla"].note') == "STV ridge camper", "Custom note must be stored")

# Layer 5: Stealthed nearby emote (no unit token yet -> fallback crest shown, alert pops, /targetexact pre-armed!)
lua.execute(r"""
SOUNDS_PLAYED = {}
FireEvent("CHAT_MSG_TEXT_EMOTE", "Gankzillaackle laughs wickedly at you.", "Gankzilla-Forever", "", "", "Gankzilla", "", 0, 0, "", 0, 1, "Player-16001-00AABBCC")
""")
check(bool(lua.eval("ForeverNemesisAlertFrame and ForeverNemesisAlertFrame:IsShown()")), "Alert popup must show on nearby emote sighting!")
check(int(lua.eval('ForeverNemesisDB.watchlist["gankzilla"].sightings')) == 1, "Sightings must increment to 1")
check(len(lua.globals().SOUNDS_PLAYED) == 1, "NPCScan alert sound must play once")
check(bool(lua.eval("ForeverNemesisAlertFrame.modelBox.fallbackIcon:IsShown() and not ForeverNemesisAlertFrame.modelBox.model:IsShown()")),
      "Stealthed emote sighting with no unit token must show clean class crest fallback")
check(lua.eval('ForeverNemesisTargetSecureBtn and ForeverNemesisTargetSecureBtn:GetAttribute("macrotext")') == "/targetexact Gankzilla",
      "UIParent secure overlay must pre-arm '/targetexact Gankzilla'")
check(int(lua.eval("ForeverNemesisTargetSecureBtn:GetFrameLevel()")) >= int(lua.eval("ForeverNemesisAlertFrame:GetFrameLevel()")) + 30,
      "ForeverNemesisTargetSecureBtn FrameLevel must sit >= alertFrame + 30")

# Anti-spam 45s cooldown + LIVE 3D PlayerModel upgrade when player targets Gankzilla 3s later!
lua.execute(r"""
AdvanceTime(3.0)
STATE.units.target = {
    exists = true, isPlayer = true, name = "Gankzilla", realm = "Forever",
    guid = "Player-16001-00AABBCC", classLoc = "Rogue", classFile = "ROGUE",
    raceLoc = "Undead", raceFile = "Scourge", sex = 2, level = 60,
    faction = "Horde", guild = "Deathstalkers", guildRank = "Assassin",
    pvpRank = 9, pvpRankName = "Centurion",
    hp = 4120, maxHP = 4410, powerType = 3, powerTok = "ENERGY", power = 80, maxPower = 100,
    enemy = true, dead = false, combat = false,
}
FireEvent("PLAYER_TARGET_CHANGED")
""")
check(int(lua.eval('ForeverNemesisDB.watchlist["gankzilla"].sightings')) == 1, "45s cooldown must prevent sighting spam")
check(len(lua.globals().SOUNDS_PLAYED) == 1, "45s cooldown must prevent duplicate sound spam")
check(bool(lua.eval('ForeverNemesisAlertFrame.modelBox.model:IsShown() and ForeverNemesisAlertFrame.modelBox.model._unitSet == "target"')),
      "Targeting Nemesis while alert is open MUST live-upgrade PlayerModel:SetUnit('target')!")

# Combat Lockdown safety: enter combat -> [X] closes ForeverNemesisAlertFrame with 0 ADDON_ACTION_BLOCKED, and combat end cleans up secure overlay!
lua.execute(r"""
STATE.inCombat = true
FireEvent("PLAYER_REGEN_DISABLED")
ForeverNemesisAlertFrame.closeBtn:Click()
""")
check(bool(lua.eval("not ForeverNemesisAlertFrame:IsShown()")), "AlertFrame [X] must close cleanly mid-combat!")
check(len(lua.globals().BLOCKED_LOG) == 0, f"0 ADDON_ACTION_BLOCKED allowed in combat, got: {dict(lua.globals().BLOCKED_LOG)}")
lua.execute(r"""
STATE.inCombat = false
FireEvent("PLAYER_REGEN_ENABLED")
""")
check(bool(lua.eval("not ForeverNemesisTargetSecureBtn:IsShown()")), "Secure overlay must be disarmed & hidden after mid-combat close!")
check(lua.eval("STATE_DRIVERS[ForeverNemesisTargetSecureBtn]") is None, "Visibility state driver must be unregistered on close (ERR-107)!")

# Scanner OFF dormancy test: turn Scanner OFF, advance past 45s cooldown -> ticker/nameplate/mouseover MUST NOT pop alert!
lua.execute(r"""
SlashCmdList["FOREVERNEMESIS"]("off")
AdvanceTime(60.0)
STATE.units.nameplate5 = STATE.units.target
FireEvent("NAME_PLATE_UNIT_ADDED", "nameplate5")
FireEvent("UPDATE_MOUSEOVER_UNIT")
""")
check(bool(lua.eval("not ForeverNemesisAlertFrame:IsShown()")), "When Scanner is OFF, detections MUST NOT pop alert!")
check(int(lua.eval('ForeverNemesisDB.watchlist["gankzilla"].sightings')) == 1, "When Scanner is OFF, sightings MUST NOT increment!")

# Turn Scanner back ON -> immediate sweep spots Gankzilla on target/nameplate5!
lua.execute('SlashCmdList["FOREVERNEMESIS"]("on")')
check(bool(lua.eval("ForeverNemesisAlertFrame:IsShown()")), "Turning Scanner ON with Nemesis visible must immediately pop 3D Alert!")
check(int(lua.eval('ForeverNemesisDB.watchlist["gankzilla"].sightings')) == 2, "Sightings must increment to 2 after 45s cooldown elapsed")
print("[PASS 4] Scenario 3: Both Slash Families, 6-Layer Scanner, Live 3D PlayerModel, /targetexact Overlay & Combat Close verified")

# ============================================================================
# SCENARIO 4: Revenge Kills (CHAT_MSG_COMBAT_HONOR_GAIN + 60s Deduplication)
# ============================================================================
lua.execute(r"""
FireEvent("CHAT_MSG_COMBAT_HONOR_GAIN", "Gankzilla dies, honorable kill Rank: Centurion (Estimated Honor Points: 198)")
-- Immediate corpse target within same fight MUST NOT double-count due to 60s per-victim dedupe!
STATE.units.target.dead = true
STATE.units.target.hp = 0
FireEvent("UNIT_FLAGS", "target")
""")
check(int(lua.eval('ForeverNemesisDB.killers["gankzilla"].revengeKills')) == 1,
      "Revenge kill must increment to 1 and deduplicate corpse + honor message within 60s!")
print("[PASS 5] Scenario 4: Revenge Kills & 60s Per-Victim Deduplication verified")

# ============================================================================
# SCENARIO 5: 2D Sibling Bounding-Box Overlap Verification Across ALL Windows & Themes
# ============================================================================
lua.execute(r"""
STATE.units.target.dead = false
STATE.units.target.hp = 4410
ForeverNemesis:TriggerTestPreview()
ForeverNemesis:ToggleMainUI(1)
ForeverNemesis:ShowGuide(1)
ForeverNemesis:RefreshPillFrame()
""")

for theme_name in ("navy", "wow"):
    lua.execute(f'ForeverNemesis:GetSettings().theme = "{theme_name}"; ForeverNemesis:RefreshAllUI()')

    for tab_idx in (1, 2, 3):
        lua.execute(f"ForeverNemesis:ToggleMainUI({tab_idx})")
        ov_main = [x for x in lua.eval("ResolveFrameRects(ForeverNemesisFrame)").values()]
        check(len(ov_main) == 0, f"2D Overlap in ForeverNemesisFrame Tab {tab_idx} ({theme_name}): {ov_main}")

    ov_alert = [x for x in lua.eval("ResolveFrameRects(ForeverNemesisAlertFrame)").values()]
    check(len(ov_alert) == 0, f"2D Overlap in ForeverNemesisAlertFrame ({theme_name}): {ov_alert}")

    for step_idx in (1, 2, 3, 4):
        lua.execute(f"ForeverNemesis:ShowGuide({step_idx})")
        ov_guide = [x for x in lua.eval("ResolveFrameRects(ForeverNemesisGuideFrame)").values()]
        check(len(ov_guide) == 0, f"2D Overlap in ForeverNemesisGuideFrame Step {step_idx} ({theme_name}): {ov_guide}")

    ov_pill = [x for x in lua.eval("ResolveFrameRects(ForeverNemesisPillFrame)").values()]
    check(len(ov_pill) == 0, f"2D Overlap in ForeverNemesisPillFrame ({theme_name}): {ov_pill}")

# Verify FU-124 Questie Journey Standard WoW theme & Right-Edge Vertical Icon Side-Tabs in ForeverNemesis v1.0.1.02
check(lua.eval("ForeverNemesis.VERSION") == "1.0.1.02", "ForeverNemesis.VERSION must be 1.0.1.02")
lua.execute('ForeverNemesis:GetSettings().theme = "wow"; ForeverNemesis:ToggleMainUI(1); ForeverNemesis:RefreshAllUI()')
check(int(lua.eval("ForeverNemesisFrame.leftPane._backdrop.edgeSize")) == 1, "Left split-pane must use crisp 1px Questie border in wow theme")
check(bool(lua.eval("ForeverNemesisFrame.tab1Btn._fnQuestieSkin and ForeverNemesisFrame.tab1Btn._fnQuestieSkin.bg:IsShown()")),
      "Top folder tab 1 must show Questie custom skin in wow theme")
check(bool(lua.eval("not ForeverNemesisFrame.tab1Btn._fnQuestieSkin.bBot:IsShown()")),
      "Active top folder tab 1 must have open bottom border in wow theme")
check(int(lua.eval("#ForeverNemesisFrame.sideTabs")) == 3, "ForeverNemesisFrame must attach 3 right-edge vertical icon book-tabs")
lua.execute("ForeverNemesisSideTab2:Click()")
check(int(lua.eval("ForeverNemesisFrame._activeTab")) == 2, "Clicking ForeverNemesisSideTab2 must switch _activeTab to 2")
check(bool(lua.eval("ForeverNemesisSideTab2.glowEdges[1]:IsShown() and not ForeverNemesisSideTab1.glowEdges[1]:IsShown()")),
      "Active side-tab 2 must display 2px glowing gold inner border while inactive side-tab 1 hides glow")
lua.execute("ForeverNemesisSideTab3:GetScript('OnEnter')(ForeverNemesisSideTab3); ForeverNemesisSideTab3:GetScript('OnLeave')(ForeverNemesisSideTab3)")
lua.execute('ForeverNemesis:GetSettings().theme = "navy"; ForeverNemesis:RefreshAllUI()')
check(bool(lua.eval("not ForeverNemesisFrame.tab1Btn._fnQuestieSkin.bg:IsShown()")),
      "Switching back to navy theme must cleanly hide Questie skin and restore native slices")

# Verify FU-117 rule: ForeverNemesis registered in IllusoryBiasHub.addons, NOT in IllusoryBiasHub.matrixCards!
check(bool(lua.eval('_G.IllusoryBiasHub and _G.IllusoryBiasHub.addons and _G.IllusoryBiasHub.addons["ForeverNemesis"] ~= nil')),
      "ForeverNemesis must be registered in IllusoryBiasHub.addons")
check(bool(lua.eval('not (_G.IllusoryBiasHub and _G.IllusoryBiasHub.matrixCards and _G.IllusoryBiasHub.matrixCards["forevernemesis"])')),
      "FU-117 rule: ForeverNemesis MUST NOT register a Spreadsheet Matrix card!")

print("[PASS 6] Scenario 5: 0 2D sibling widget/text overlaps across ALL 4 windows, 3 tabs, 4 guide steps & BOTH themes!")

# ============================================================================
# SCENARIO 6: Interface 16001 Secret-Value Torture Test + Remaining Scanner Layers
# ============================================================================
lua.execute(r"""
local secretStr = { __secret = true }
local secretNum = { __secret = true }
STATE.units.mouseover = {
    exists = true, isPlayer = true, name = secretStr, realm = secretStr,
    guid = secretStr, classLoc = secretStr, classFile = secretStr,
    hp = secretNum, maxHP = secretNum,
}
FireEvent("UPDATE_MOUSEOVER_UNIT")
FireEvent("CHAT_MSG_COMBAT_HONOR_GAIN", secretStr)
FireEvent("CHAT_MSG_TEXT_EMOTE", secretStr, secretStr, "", "", secretStr, "", 0, 0, "", 0, 1, secretStr)
STATE.units.mouseover = nil

SlashCmdList["FOREVERNEMESIS"]("add Frostmage Hillsbrad ganker")
AdvanceTime(60.0)
STATE.units.softenemy = {
    exists = true, isPlayer = true, name = "Frostmage", realm = "Forever",
    guid = "Player-16001-00778899", classLoc = "Mage", classFile = "MAGE",
    raceLoc = "Gnome", raceFile = "Gnome", sex = 3, level = 58,
    faction = "Alliance", enemy = true, hp = secretNum, maxHP = secretNum,
}
FireEvent("PLAYER_SOFT_ENEMY_CHANGED")
""")
check(int(lua.eval('ForeverNemesisDB.watchlist["frostmage"].sightings')) == 1,
      "Layer 5 PLAYER_SOFT_ENEMY_CHANGED must detect watched target even when HP is secret!")
check("-- HP" in str(lua.eval("ForeverNemesisAlertFrame.statFS:GetText()")),
      "Secret HP must gracefully display '-- HP' without error!")

lua.execute(r"""
AdvanceTime(60.0)
STATE.units.softenemy = nil
STATE.units.party1 = { exists = true, isPlayer = true, name = "Stan", guid = "Player-16001-00000002", targetUnit = "enemyMage" }
STATE.units.enemyMage = {
    exists = true, isPlayer = true, name = "Frostmage", realm = "Forever",
    guid = "Player-16001-00778899", classLoc = "Mage", classFile = "MAGE",
    raceLoc = "Gnome", raceFile = "Gnome", sex = 3, level = 58,
    faction = "Alliance", enemy = true, hp = 2900, maxHP = 2900,
}
FireEvent("UNIT_TARGET", "party1")
""")
check(int(lua.eval('ForeverNemesisDB.watchlist["frostmage"].sightings')) == 2,
      "Layer 4 UNIT_TARGET ('party1target') must detect watched character!")

lua.execute(r"""
AdvanceTime(60.0)
STATE.units.party1 = nil
STATE.units.enemyMage = nil
FireEvent("CHAT_MSG_ADDON", "FNEM", "SIGHT|Frostmage|MAGE|58|Hillsbrad Foothills|1424|52.3|44.8", "PARTY", "Kyle-Forever")
ForeverNemesisAlertFrame.pinBtn:Click()
""")
check(int(lua.eval('ForeverNemesisDB.watchlist["frostmage"].sightings')) == 3,
      "Layer 6 FNEM Party Sighting Relay must detect watched character!")
check(lua.eval("LAST_WAYPOINT and LAST_WAYPOINT.mapID") == 1424 and bool(lua.eval("LAST_SUPERTRACK")) is True,
      "[Pin Spot] must drop & supertrack Blizzard User Waypoint at sighting coordinates!")

lua.execute(r"""
ForeverNemesis:ToggleMainUI(1)
for _ = 1, 5 do ForeverNemesisFrame.tab1Pane.sortBtn:Click() end
ForeverNemesis.selectedDossierKey = "gankzilla"
ForeverNemesis:RefreshMainFrame()
ForeverNemesisFrame.dossierPane.noteBox:SetText("Camped Nesingwary bridge")
ForeverNemesisFrame.dossierPane.saveNoteBtn:Click()
""")
check(lua.eval('ForeverNemesisDB.watchlist["gankzilla"].note') == "Camped Nesingwary bridge",
      "Dossier note editor must persist updated custom note!")

we_host = lua.eval('{ Brand = "IllusoryBias", RegisterSuiteModule = function(self, id, desc) self._reg = desc end }')
chunk_core = load_fn((NEMESIS_ROOT / "ForeverNemesisCore.lua").read_text(encoding="utf-8"), "@ForeverNemesisCore.lua")
chunk_core("WOWEngine_ForeverNemesis", we_host)
check(lua.eval("ForeverNemesis.wowEngineNS ~= nil"), "Zero-conflict bridge must attach WOWEngine cleanly when standalone is already loaded!")

check(len(lua.globals().FORBIDDEN_LOG) == 0, f"ADDON_ACTION_FORBIDDEN triggered: {dict(lua.globals().FORBIDDEN_LOG)}")
check(len(lua.globals().BLOCKED_LOG) == 0, f"ADDON_ACTION_BLOCKED triggered: {dict(lua.globals().BLOCKED_LOG)}")
print("[PASS 7] Scenario 6: Secret-Value Torture Test, All 6 Scanner Layers, Waypoint Pinning & Zero-Conflict Bridge verified!")

# ============================================================================
# SCENARIO 7: ERR-110 Live Warsong Gulch 6-Defect Regressions & Button-Fit Gate
# ============================================================================
import re


def strip_wow_colors(s: str) -> str:
    return re.sub(r"\|c[0-9a-fA-F]{8}|\|r", "", s or "")


def assert_all_buttons_fit(context_label: str) -> int:
    rows = lua.eval(r"""
    (function()
        local out = {}
        local function walk(node)
            if not node or not node._shown then return end
            if node._type == "Button" then
                local txt = tostring(node._text or "")
                if txt ~= "" then
                    out[#out + 1] = {
                        name = tostring(node._name or txt),
                        text = txt,
                        width = tonumber(node._width) or 0,
                        hasFitFS = (node._fs ~= nil and #(node._fs._points or {}) >= 2),
                    }
                end
            end
            for _, ch in ipairs(node._children or {}) do
                walk(ch)
            end
        end
        if ForeverNemesisFrame and ForeverNemesisFrame:IsShown() then walk(ForeverNemesisFrame) end
        if ForeverNemesisAlertFrame and ForeverNemesisAlertFrame:IsShown() then walk(ForeverNemesisAlertFrame) end
        if ForeverNemesisGuideFrame and ForeverNemesisGuideFrame:IsShown() then walk(ForeverNemesisGuideFrame) end
        if ForeverNemesisBlizzOptPanel and ForeverNemesisBlizzOptPanel:IsShown() then walk(ForeverNemesisBlizzOptPanel) end
        return out
    end)()
    """)
    cnt = 0
    for item in rows.values():
        plain = strip_wow_colors(str(item["text"]))
        req_px = len(plain) * 7.2 + 16.0
        w_px = float(item["width"])
        check(req_px <= w_px + 1e-6,
              f"ERR-110.1 Button Overflow [{context_label}] '{plain}' needs {req_px:.1f}px > button width {w_px:.1f}px!")
        check(bool(item["hasFitFS"]),
              f"ERR-110.1 Button [{context_label}] '{plain}' missing FitButtonLabel LEFT/RIGHT FontString anchors!")
        cnt += 1
    return cnt


# ERR-110.1: Cycle ALL sound presets, cooldown presets, sort modes, tabs, themes, alert states & guide steps!
btn_checks_total = 0
for theme_name in ("navy", "wow"):
    lua.execute(f'ForeverNemesis:GetSettings().theme = "{theme_name}"; ForeverNemesis:TriggerTestPreview(); ForeverNemesis:ShowGuide(1)')
    for tab_idx in (1, 2, 3):
        lua.execute(f"ForeverNemesis:ToggleMainUI({tab_idx})")
        if tab_idx == 1:
            for s_i in range(5):
                lua.execute("ForeverNemesisFrame.tab1Pane.sortBtn:Click()")
                btn_checks_total += assert_all_buttons_fit(f"{theme_name}/Tab1/Sort{s_i}")
        elif tab_idx == 3:
            for snd_i in range(4):
                lua.execute("ForeverNemesisFrame.tab3Pane.soundBtn:Click(); ForeverNemesisFrame.tab3Pane.cdBtn:Click()")
                btn_checks_total += assert_all_buttons_fit(f"{theme_name}/Tab3/Preset{snd_i}")
        else:
            btn_checks_total += assert_all_buttons_fit(f"{theme_name}/Tab2")
    for step_idx in (1, 2, 3, 4):
        lua.execute(f"ForeverNemesis:ShowGuide({step_idx})")
        btn_checks_total += assert_all_buttons_fit(f"{theme_name}/GuideStep{step_idx}")

check(btn_checks_total > 120, f"Expected > 120 dynamic button-fit checks, ran {btn_checks_total}")

# Also test button fit in empty Dossier state, untracked Dossier state, combat Alert state & 16-char name Alert state!
lua.execute(r"""
ForeverNemesis.selectedDossierKey = nil
ForeverNemesis:ToggleMainUI(1)
ForeverNemesis:RefreshMainFrame()
ForeverNemesis.selectedDossierKey = nil
ForeverNemesis:RefreshDossierPane()
""")
assert_all_buttons_fit("EmptyDossier")
lua.execute(r"""
ForeverNemesis.selectedDossierKey = "shadowhex"
ForeverNemesis:RefreshDossierPane()
""")
assert_all_buttons_fit("UntrackedDossier")
lua.execute(r"""
ForeverNemesis:TriggerTestPreview()
ForeverNemesisAlertFrame._targetExactName = "Superlongnemesisname"
ForeverNemesis:SyncTargetSecureOverlay()
""")
assert_all_buttons_fit("LongTargetAlert")
lua.execute(r"""
STATE.inCombat = true
FireEvent("PLAYER_REGEN_DISABLED")
""")
assert_all_buttons_fit("InCombatAlert")
lua.execute(r"""
STATE.inCombat = false
FireEvent("PLAYER_REGEN_ENABLED")
""")

# ERR-110.2 + ERR-110.3 + ERR-110.4:
# Live Warsong Gulch scenario: 4 hostile Alliance bystanders scanned + dealing assist damage,
# while Sarrid-Backwood kills player with Auto Shot + Serpent Sting (209) (not previously targeted -> GUID + Spell class resolution!)
lua.execute(r"""
AdvanceTime(10.0)
STATE.zone = "Warsong Gulch"
STATE.subZone = "Warsong Lumber Mill"
STATE.mapID = 1460
STATE.mapX = 0.384
STATE.mapY = 0.521
STATE.units.player.faction = "Horde"
STATE.units.player.name = "Illusorybias"
STATE.units.player.realm = "Lockherbmine" -- Forever C++ UnitFullName split simulation!

-- 4 hostile BG bystanders scanned on nameplates
local bystanders = {
    { tok = "nameplate10", name = "Bubba",       guid = "Player-16001-00B00001", lvl = 58 },
    { tok = "nameplate11", name = "Gumbercules", guid = "Player-16001-00B00002", lvl = 57 },
    { tok = "nameplate12", name = "Lun",         guid = "Player-16001-00B00003", lvl = 59 },
    { tok = "nameplate13", name = "Peru",        guid = "Player-16001-00B00004", lvl = 59 },
}
for _, b in ipairs(bystanders) do
    STATE.units[b.tok] = {
        exists = true, isPlayer = true, name = b.name, realm = "",
        guid = b.guid, classLoc = "Warrior", classFile = "WARRIOR",
        raceLoc = "Human", raceFile = "Human", sex = 2, level = b.lvl,
        faction = "Alliance", enemy = true, dead = false, combat = true,
        hp = 4100, maxHP = 4100,
    }
    FireEvent("NAME_PLATE_UNIT_ADDED", b.tok)
end

-- Sarrid Backwood lands fatal Serpent Sting (209) while Bubba & Peru chipped assist hits in C_DeathRecap
-- Note: Sarrid is NOT in STATE.units so GetPlayerInfoByGUID returns nil -> tests Serpent Sting -> HUNTER spell inference!
STATE.isDead = true
STATE.recapEvents = {
    { timestamp = 2000.1, sourceGUID = "Player-16001-00B00001", sourceName = "Bubba", spellName = "Hamstring", amount = 45, critical = false },
    { timestamp = 2000.4, sourceGUID = "Player-16001-00B00004", sourceName = "Peru", spellName = "Heroic Strike", amount = 280, critical = false },
    { timestamp = 2000.8, sourceGUID = "Player-16001-005A771D", sourceName = "Sarrid-Backwood", spellName = "Auto Shot", amount = 184, critical = false },
    { timestamp = 2001.2, sourceGUID = "Player-16001-005A771D", sourceName = "Sarrid-Backwood", spellName = "Serpent Sting", amount = 209, critical = false, tombstone = true },
}
FireEvent("PLAYER_DEAD")
AdvanceTime(1.5)
STATE.isDead = false
""")

for bystander_key in ("bubba", "gumbercules", "lun", "peru"):
    check(lua.eval(f'ForeverNemesisDB.killers["{bystander_key}"]') is None,
          f"ERR-110.2: 0x/0x BG bystander '{bystander_key}' MUST NOT be written to ForeverNemesisDB.killers!")
    check(lua.eval(f'ForeverNemesis.recentHostiles["{bystander_key}"]') is not None,
          f"ERR-110.2: Hostile bystander '{bystander_key}' must stay strictly in transient recentHostiles!")

sarrid = lua.eval('ForeverNemesisDB.killers["sarrid backwood"]')
check(sarrid is not None, "ERR-110.4: Sarrid-Backwood must normalize with space to key 'sarrid backwood'")
check(sarrid.name == "Sarrid Backwood" and sarrid.realm == "" and sarrid.fullName == "Sarrid Backwood",
      f"ERR-110.4: Expected full Forever surname 'Sarrid Backwood' with empty realm, got {sarrid.name} / {sarrid.realm} / {sarrid.fullName}")
check(sarrid.classFile == "HUNTER" and sarrid.classLoc == "Hunter",
      f"ERR-110.3: Serpent Sting + Auto Shot MUST infer class HUNTER/Hunter, got {sarrid.classFile}/{sarrid.classLoc}")

# Test GetPlayerInfoByGUID(ev.sourceGUID) resolution when a brand-new off-screen enemy kills player with generic Melee!
lua.execute(r"""
AdvanceTime(5.0)
STATE.units.offscreenGuidOnly = {
    exists = false, isPlayer = true, name = "Vaelen", realm = "Stormwind",
    guid = "Player-16001-00998877", classLoc = "Paladin", classFile = "PALADIN",
    raceLoc = "Dwarf", raceFile = "Dwarf", sex = 2, level = 60, faction = "Alliance",
}
STATE.isDead = true
STATE.recapEvents = {
    { timestamp = 2010.0, sourceGUID = "Player-16001-00998877", sourceName = "Vaelen-Stormwind", event = "SWING_DAMAGE", amount = 612, critical = true, tombstone = true },
}
FireEvent("PLAYER_DEAD")
AdvanceTime(1.5)
STATE.isDead = false
""")
vaelen = lua.eval('ForeverNemesisDB.killers["vaelen stormwind"]')
check(vaelen is not None and vaelen.classFile == "PALADIN" and vaelen.raceLoc == "Dwarf",
      f"ERR-110.3: GetPlayerInfoByGUID(sourceGUID) must populate Paladin/Dwarf & 'Vaelen Stormwind', got {vaelen and vaelen.classFile}/{vaelen and vaelen.raceLoc}")

# Legacy v1.0.1 SavedVariables Migration Test on ADDON_LOADED (/reload):
# Seed polluted legacy `Bubba/Gumbercules/Lun/Peru` (0x/0x) + legacy `sarrid` with fake realm="Backwood",
# missing classFile="", guildName="Lux Vult", guildRankName="Squire", Auto Shot + Serpent Sting!
lua.execute(r"""
ForeverNemesisDB.killers = {
    ["sarrid"] = {
        key = "sarrid", name = "Sarrid", realm = "Backwood", fullName = "Sarrid-Backwood",
        level = 50, faction = "Alliance", guildName = "Lux Vult", guildRankName = "Squire",
        deathsTo = 1, deathsToPlayer = 1, revengeKills = 0,
        lastKillingSpell = "Serpent Sting", lastKillingAmount = 209,
        knownSpellsUsed = { "Auto Shot", "Serpent Sting" },
        lastZone = "Warsong Gulch",
    },
    ["bubba"]       = { key = "bubba",       name = "Bubba",       level = 58, deathsTo = 0, revengeKills = 0, lastZone = "Warsong Gulch" },
    ["gumbercules"] = { key = "gumbercules", name = "Gumbercules", level = 57, deathsTo = 0, revengeKills = 0, lastZone = "Warsong Gulch" },
    ["lun"]         = { key = "lun",         name = "Lun",         level = 59, deathsTo = 0, revengeKills = 0, lastZone = "Warsong Gulch" },
    ["peru"]        = { key = "peru",        name = "Peru",        level = 59, deathsTo = 0, revengeKills = 0, lastZone = "Warsong Gulch" },
}
ForeverNemesisDB.watchlist = {
    ["sarrid"] = {
        key = "sarrid", name = "Sarrid", realm = "Backwood", fullName = "Sarrid-Backwood",
        level = 50, faction = "Alliance", guildName = "Lux Vult", guildRankName = "Squire",
        enabled = true, sightings = 1, lastSeenAt = STATE.nowWall, lastSeenZone = "Warsong Gulch",
    },
}
ForeverNemesisDB._err110Migrated = false
ForeverNemesisDB.schemaVersion = 1
ForeverNemesis.intelCache = {}
ForeverNemesis.selectedDossierKey = "sarrid"

FireEvent("ADDON_LOADED", "ForeverNemesis")
ForeverNemesis:ToggleMainUI(1)
ForeverNemesis:RefreshMainFrame()
""")

for pruned_k in ("bubba", "gumbercules", "lun", "peru", "sarrid"):
    check(lua.eval(f'ForeverNemesisDB.killers["{pruned_k}"]') is None,
          f"ERR-110.2/4: Legacy key '{pruned_k}' must be pruned/migrated on ADDON_LOADED!")

mig_sarrid = lua.eval('ForeverNemesisDB.killers["sarrid backwood"]')
mig_watch = lua.eval('ForeverNemesisDB.watchlist["sarrid backwood"]')
check(mig_sarrid is not None and int(mig_sarrid.deathsTo) == 1, "ERR-110.2/4: Migrated 'Sarrid Backwood' must retain 1x kill!")
check(mig_watch is not None and bool(mig_watch.enabled) is True, "ERR-110.2/4: Migrated 'Sarrid Backwood' must retain Tracked=ON!")
check(mig_sarrid.classFile == "HUNTER" and mig_sarrid.classLoc == "Hunter",
      f"ERR-110.3: Legacy Sarrid must auto-backfill to HUNTER/Hunter on /reload, got {mig_sarrid.classFile}")
check("Kill Ledger (1)" in strip_wow_colors(str(lua.eval("ForeverNemesisFrame.tab1Btn:GetText()"))),
      f"ERR-110.2: Tab 1 header must read 'Kill Ledger (1)', got {lua.eval('ForeverNemesisFrame.tab1Btn:GetText()')}")

# Verify Right Dossier lines for Sarrid Backwood: Hunter-green name, Lv 50 Hunter (NOT Lv 50 Player), Rank: Squire (NOT Rank: Unranked!), Track Target: ON!
dos_title = str(lua.eval("ForeverNemesisFrame.dossierPane.nameFS:GetText()"))
dos_line1 = strip_wow_colors(str(lua.eval("ForeverNemesisFrame.dossierPane.line1:GetText()")))
dos_line2 = strip_wow_colors(str(lua.eval("ForeverNemesisFrame.dossierPane.line2:GetText()")))
dos_track = strip_wow_colors(str(lua.eval("ForeverNemesisFrame.dossierPane.trackBtn:GetText()")))
check("Sarrid Backwood" in strip_wow_colors(dos_title) and "Sarrid-Backwood" not in dos_title and "|cffabd473" in dos_title,
      f"ERR-110.3/4: Dossier title must show Hunter-green 'Sarrid Backwood', got {dos_title}")
check(dos_line1 == "Lv 50 Hunter", f"ERR-110.3: Dossier line 1 must be 'Lv 50 Hunter' (never 'Lv 50 Player'), got '{dos_line1}'")
check(dos_line2 == "Faction: Alliance • Rank: Squire",
      f"ERR-110.3: Dossier line 2 must show 'Faction: Alliance • Rank: Squire' (0 Unranked contradiction!), got '{dos_line2}'")
check(dos_track == "Track Target: ON", f"ERR-110.6: Dossier toggle must read 'Track Target: ON', got '{dos_track}'")

# Verify Tab 1 row text ("Sarrid Backwood L50", "WSG • Serpent Sting") & Tab 2 row text ("Warsong Gulch (Just now)")
row1_name = strip_wow_colors(str(lua.eval("ForeverNemesisFrame.tab1Pane.rows[1].nameFS:GetText()")))
row1_zone = strip_wow_colors(str(lua.eval("ForeverNemesisFrame.tab1Pane.rows[1].zoneFS:GetText()")))
check(row1_name == "Sarrid Backwood L50", f"ERR-110.4: Kill Ledger row must show full 'Sarrid Backwood L50', got '{row1_name}'")
check(row1_zone == "WSG • Serpent Sting", f"ERR-110.5: Kill Ledger Zone/KB column must show crisp 'WSG • Serpent Sting', got '{row1_zone}'")

lua.execute("ForeverNemesis:ToggleMainUI(2)")
wrow1_note = strip_wow_colors(str(lua.eval("ForeverNemesisFrame.tab2Pane.rows[1].noteFS:GetText()")))
check(wrow1_note == "Warsong Gulch (Just now)" and int(lua.eval("ForeverNemesisFrame.tab2Pane.rows[1].noteFS:GetWidth()")) >= 156,
      f"ERR-110.5: Tracked Hit List sighting column (>=156px) must fit '{wrow1_note}' without truncation")

# ERR-110.4 Prefix Alias Matching: add 1-word "/nemesis add Grimjaw", then nameplate "Grimjaw Ironhide" upgrades & triggers alert!
lua.execute(r"""
AdvanceTime(60.0)
SlashCmdList["FOREVERNEMESIS"]("add Grimjaw")
STATE.units.nameplate15 = {
    exists = true, isPlayer = true, name = "Grimjaw Ironhide", realm = "",
    guid = "Player-16001-00771122", classLoc = "Shaman", classFile = "SHAMAN",
    raceLoc = "Tauren", raceFile = "Tauren", sex = 2, level = 60,
    faction = "Alliance", enemy = true, hp = 4800, maxHP = 4800,
}
FireEvent("NAME_PLATE_UNIT_ADDED", "nameplate15")
FireEvent("CHAT_MSG_COMBAT_HONOR_GAIN", "Sarrid Backwood dies, honorable kill Rank: Squire (Estimated Honor Points: 198)")
""")
check(lua.eval('ForeverNemesisDB.watchlist["grimjaw ironhide"]') is not None and lua.eval('ForeverNemesisDB.watchlist["grimjaw"]') is None,
      "ERR-110.4: 1-word '/nemesis add Grimjaw' must match & auto-upgrade to 'Grimjaw Ironhide' on nameplate sighting!")
check(int(lua.eval('ForeverNemesisDB.killers["sarrid backwood"].revengeKills')) == 1,
      "ERR-110.4: Two-word honorable kill message 'Sarrid Backwood dies...' must increment revengeKills!")

# ERR-110.5: 488x244 Alert Popup with "Illusorybias Lockherbmine", dedicated <Guild> line, and full (38.4, 52.1) Y coordinate!
lua.execute("ForeverNemesis:TriggerTestPreview()")
check(int(lua.eval("ForeverNemesisAlertFrame:GetWidth()")) == 488 and int(lua.eval("ForeverNemesisAlertFrame:GetHeight()")) == 244,
      "ERR-110.5: ForeverNemesisAlertFrame must be widened to 488x244")
alert_name = strip_wow_colors(str(lua.eval("ForeverNemesisAlertFrame.nameFS:GetText()")))
alert_guild = strip_wow_colors(str(lua.eval("ForeverNemesisAlertFrame.guildFS:GetText()")))
alert_loc = strip_wow_colors(str(lua.eval("ForeverNemesisAlertFrame.locFS:GetText()")))
check(alert_name == "Illusorybias Lockherbmine",
      f"ERR-110.4/5: Alert Line 1 must show full 'Illusorybias Lockherbmine' with 0 hyphen & 0 '<...' guild clutter, got '{alert_name}'")
check("<South Park>" in alert_guild, f"ERR-110.5: Alert Line 2 must show dedicated '<Guild>' sub-header, got '{alert_guild}'")
check(alert_loc == "Warsong Gulch • Lumber Mill (38.4, 52.1)",
      f"ERR-110.5: Alert location must show full X & Y coords 'Warsong Gulch • Lumber Mill (38.4, 52.1)', got '{alert_loc}'")
check(lua.eval('ForeverNemesisTargetSecureBtn:GetAttribute("macrotext")') == "/targetexact Illusorybias Lockherbmine",
      f"ERR-110.4: /targetexact must target full space-separated name, got {lua.eval('ForeverNemesisTargetSecureBtn:GetAttribute(\"macrotext\")')}")

# ERR-110.6: EditBox Placeholders ("Player name...", "Optional note...", "Add note for player...") auto-hide on focus or text!
lua.execute(r"""
ForeverNemesis.selectedDossierKey = "sarrid backwood"
ForeverNemesis:SetNote("sarrid backwood", "")
ForeverNemesis:ToggleMainUI(2)
ForeverNemesis:RefreshMainFrame()
""")
for box_expr, expected_ph in [
    ("ForeverNemesisFrame.tab2Pane.addNameBox", "Player name..."),
    ("ForeverNemesisFrame.tab2Pane.addNoteBox", "Optional note..."),
    ("ForeverNemesisFrame.dossierPane.noteBox", "Add note for player..."),
]:
    ph_txt = str(lua.eval(f"{box_expr}.placeholderFS:GetText()"))
    check(ph_txt == expected_ph, f"ERR-110.6: Expected placeholder '{expected_ph}', got '{ph_txt}'")
    check(bool(lua.eval(f"{box_expr}.placeholderFS:IsShown()")), f"ERR-110.6: Placeholder '{expected_ph}' must show when empty & unfocused")
    lua.execute(f"{box_expr}:SetFocus()")
    check(bool(lua.eval(f"not {box_expr}.placeholderFS:IsShown()")), f"ERR-110.6: Placeholder '{expected_ph}' must hide on focus")
    lua.execute(f'{box_expr}:SetText("WSG Flag Carrier"); {box_expr}:ClearFocus()')
    check(bool(lua.eval(f"not {box_expr}.placeholderFS:IsShown()")), f"ERR-110.6: Placeholder '{expected_ph}' must stay hidden when text is non-empty")
    lua.execute(f'{box_expr}:SetText("")')
    check(bool(lua.eval(f"{box_expr}.placeholderFS:IsShown()")), f"ERR-110.6: Placeholder '{expected_ph}' must reappear when cleared")

# Re-verify 0 2D sibling overlaps across ALL windows & tabs after ERR-110 layout updates!
for theme_name in ("navy", "wow"):
    lua.execute(f'ForeverNemesis:GetSettings().theme = "{theme_name}"; ForeverNemesis:RefreshAllUI()')
    for tab_idx in (1, 2, 3):
        lua.execute(f"ForeverNemesis:ToggleMainUI({tab_idx})")
        ov = [x for x in lua.eval("ResolveFrameRects(ForeverNemesisFrame)").values()]
        check(len(ov) == 0, f"ERR-110 2D Overlap in ForeverNemesisFrame Tab {tab_idx} ({theme_name}): {ov}")
    ov_a = [x for x in lua.eval("ResolveFrameRects(ForeverNemesisAlertFrame)").values()]
    check(len(ov_a) == 0, f"ERR-110 2D Overlap in ForeverNemesisAlertFrame ({theme_name}): {ov_a}")

print("[PASS 8] Scenario 7: All 6 ERR-110 Live WSG Defects + Character-Pixel Button-Fit Gate + Legacy DB Migration verified!")

# ============================================================================
# SCENARIO 8: ERR-111 Hands-Free Non-Mouseover Detection & BG Radar Suite
# ============================================================================
# Reset clean Battleground state for hands-free non-mouseover verification
lua.execute(r"""
for k in pairs(STATE.units) do
    if k ~= "player" then STATE.units[k] = nil end
end
STATE.units.player.faction = "Horde"
STATE.units.player.name = "Illusorybias"
STATE.units.player.realm = "Lockherbmine"
STATE.inCombat = false
STATE.inRaid = true
STATE.inGroup = true
STATE.inInstance = true
STATE.instanceType = "pvp"
STATE.zone = "Warsong Gulch"
STATE.subZone = "Silverwing Hold"
STATE.cvars.nameplateShowEnemies = "1"
STATE.cvars.SoftTargetEnemy = "0"
CVAR_WRITES = {}
RAID_WARNINGS = {}
SOUNDS_PLAYED = {}
CHAT_LOG = {}

ForeverNemesisDB.watchlist = {}
ForeverNemesis.intelCache = {}
ForeverNemesis.recentHostiles = {}
ForeverNemesis.lastAlertByKey = {}
ForeverNemesis.bgAnnouncedByKey = {}
ForeverNemesis._shownNameplateOffTip = false
if ForeverNemesisAlertFrame then ForeverNemesisAlertFrame:Hide() end
ForeverNemesis:RebuildWatchIndex()
ForeverNemesis:SetScannerEnabled(true, true)
""")

# 8A. Strict 0.00 ms Dormancy Check when activeWatchCount == 0 or Scanner: OFF
check(bool(lua.eval("not ForeverNemesis:IsRadarTickerActive()")),
      "ERR-111.6: 0.45s radar ticker MUST stay nil / 0.00 ms dormant when activeWatchCount == 0!")
check(len(lua.globals().CVAR_WRITES) == 0,
      "ERR-111.4: ForeverNemesis MUST NEVER mutate SoftTargetEnemy CVar unless user opts in!")

# Add Sarrid Backwood to Hit List -> ticker starts immediately!
lua.execute('SlashCmdList["FOREVERNEMESIS"]("add Sarrid Backwood")')
check(bool(lua.eval("ForeverNemesis:IsRadarTickerActive()")),
      "ERR-111.2/6: 0.45s radar ticker must activate when Scanner: ON and activeWatchCount > 0!")

# Toggle Scanner OFF -> ticker cancels immediately; toggle back ON -> ticker restarts!
lua.execute('SlashCmdList["FOREVERNEMESIS"]("off")')
check(bool(lua.eval("not ForeverNemesis:IsRadarTickerActive()")),
      "ERR-111.6: Turning Scanner OFF must immediately cancel _radarTicker (0.00 ms dormant)!")
lua.execute('SlashCmdList["FOREVERNEMESIS"]("on")')
check(bool(lua.eval("ForeverNemesis:IsRadarTickerActive()")),
      "ERR-111.6: Turning Scanner ON with watched targets must restart _radarTicker!")

# 8B. Bug 3 Part 2: UPDATE_BATTLEFIELD_SCORE enriches class/race/faction & fires 1-time BG RADAR early warning
# WITHOUT setting lastAlertByKey (so proximity 3D Alert Popup still fires immediately!)
lua.execute(r"""
ForeverNemesisDB.watchlist["sarrid backwood"].classFile = nil
ForeverNemesisDB.watchlist["sarrid backwood"].classLoc = nil
ForeverNemesisDB.watchlist["sarrid backwood"].raceLoc = nil
STATE.bgScores = {
    { name = "Illusorybias Lockherbmine", faction = 0, raceLoc = "Troll", classLoc = "Mage", classFile = "MAGE" },
    { name = "Sarrid Backwood", faction = 1, raceLoc = "Night Elf", classLoc = "Hunter", classFile = "HUNTER" },
}
RAID_WARNINGS = {}
CHAT_LOG = {}
FireEvent("UPDATE_BATTLEFIELD_SCORE")
-- Second scoreboard refresh in the same BG MUST NOT spam a duplicate BG RADAR heads-up!
FireEvent("UPDATE_BATTLEFIELD_SCORE")
""")
check(lua.eval('ForeverNemesisDB.watchlist["sarrid backwood"].classFile') == "HUNTER"
      and lua.eval('ForeverNemesisDB.watchlist["sarrid backwood"].raceLoc') == "Night Elf"
      and lua.eval('ForeverNemesisDB.watchlist["sarrid backwood"].faction') == "Alliance",
      "ERR-111.3: UPDATE_BATTLEFIELD_SCORE must enrich classFile, raceLoc & faction immediately!")
bg_rw = [str(x["text"]) for x in lua.globals().RAID_WARNINGS.values()]
check(len(bg_rw) == 1 and "BG RADAR: Tracked Nemesis Sarrid Backwood (Hunter) is in this Battleground!" in bg_rw[0],
      f"ERR-111.3: Expected 1-time BG RADAR RaidWarning banner, got {bg_rw}")
check(lua.eval('ForeverNemesis.lastAlertByKey["sarrid backwood"]') is None,
      "ERR-111.3: UPDATE_BATTLEFIELD_SCORE MUST NOT set lastAlertByKey or consume proximity 3D alert cooldown!")
check(bool(lua.eval("not (ForeverNemesisAlertFrame and ForeverNemesisAlertFrame:IsShown())")),
      "ERR-111.3: Scoreboard presence heads-up must wait for proximity/objective before popping 3D Alert Card!")

# 8C. Bug 1 (CRITICAL): Frame-0 NAME_PLATE_UNIT_ADDED returning "Unknown" -> UNIT_NAME_UPDATE -> Hands-Free 3D Alert (0 mouseover!)
lua.execute(r"""
SOUNDS_PLAYED = {}
STATE.units.nameplate6 = {
    exists = true, isPlayer = true, name = "Unknown", realm = "",
    guid = "Player-16001-005A771D", classLoc = "Hunter", classFile = "HUNTER",
    raceLoc = "Night Elf", raceFile = "NightElf", sex = 2, level = 50,
    faction = "Alliance", guild = "Lux Vult", guildRank = "Squire",
    hp = 3650, maxHP = 3650, powerType = 0, powerTok = "MANA", power = 2400, maxPower = 2400,
    enemy = true, dead = false, combat = true,
}
FireEvent("NAME_PLATE_UNIT_ADDED", "nameplate6")
""")
check(lua.eval('ForeverNemesis.intelCache["unknown"]') is None and lua.eval('ForeverNemesis.recentHostiles["unknown"]') is None,
      "ERR-111.1: Frame-0 'Unknown' unit name MUST NOT pollute intelCache or recentHostiles!")
check(bool(lua.eval("not (ForeverNemesisAlertFrame and ForeverNemesisAlertFrame:IsShown())")),
      "ERR-111.1: Frame-0 'Unknown' nameplate waits cleanly for server name packet")

# Server name packet arrives 2 frames later and fires UNIT_NAME_UPDATE (ZERO mouseover!)
lua.execute(r"""
STATE.units.nameplate6.name = "Sarrid Backwood"
FireEvent("UNIT_NAME_UPDATE", "nameplate6")
""")
check(bool(lua.eval("ForeverNemesisAlertFrame and ForeverNemesisAlertFrame:IsShown()")),
      "ERR-111.1: UNIT_NAME_UPDATE after Frame-0 'Unknown' MUST pop 3D Alert hands-free with ZERO mouseover!")
check(int(lua.eval('ForeverNemesisDB.watchlist["sarrid backwood"].sightings')) == 1,
      "ERR-111.1: Hands-free nameplate resolution must increment sightings to 1")
check(bool(lua.eval('ForeverNemesisAlertFrame.modelBox.model:IsShown() and ForeverNemesisAlertFrame.modelBox.model._unitSet == "nameplate6"')),
      "ERR-111.1: Alert PlayerModel:SetUnit must bind live 'nameplate6' token for 3D rendering!")

# Also verify 0.45s periodic nameplate sweep re-detects an ALREADY-VISIBLE nameplate after 45s cooldown expires (and even if UNIT_NAME_UPDATE was missed)!
lua.execute(r"""
ForeverNemesisAlertFrame:Hide()
SOUNDS_PLAYED = {}
AdvanceTime(46.0) -- crosses 45s alert cooldown while nameplate6 remains visible with ZERO mouseover!
""")
check(bool(lua.eval("ForeverNemesisAlertFrame:IsShown()")),
      "ERR-111.1/2: 0.45s periodic sweep MUST re-alert on already-visible nameplate after 45s cooldown with ZERO mouseover!")
check(int(lua.eval('ForeverNemesisDB.watchlist["sarrid backwood"].sightings')) == 2,
      "ERR-111.1/2: Sightings must increment to 2 after cooldown re-sweep")

# 8D. Bug 2: Compound Teammate `raid7target` & Enemy Healer `nameplate2target` Hands-Free Radar Sweep + Live 3D PlayerModel!
lua.execute(r"""
STATE.units.nameplate6 = nil
ForeverNemesisAlertFrame:Hide()
AdvanceTime(46.0)
SOUNDS_PLAYED = {}

-- Sarrid Backwood is 85 yards away across WSG (no nameplate), targeted by teammate raid7!
STATE.units.remoteSarrid = {
    exists = false, isPlayer = true, name = "Sarrid Backwood", realm = "",
    guid = "Player-16001-005A771D", classLoc = "Hunter", classFile = "HUNTER",
    raceLoc = "Night Elf", raceFile = "NightElf", sex = 2, level = 50,
    faction = "Alliance", guild = "Lux Vult", guildRank = "Squire",
    hp = 3100, maxHP = 3650, enemy = true, dead = false, combat = true,
}
STATE.units.raid7 = {
    exists = true, isPlayer = true, name = "Thrallbro", realm = "",
    guid = "Player-16001-00007777", classLoc = "Warrior", classFile = "WARRIOR",
    faction = "Horde", enemy = false, targetUnit = "remoteSarrid",
}
STATE.units.remoteSarrid.exists = true
AdvanceTime(0.50) -- 0.45s ticker sweeps raid1target..raid40target!
""")
check(bool(lua.eval("ForeverNemesisAlertFrame:IsShown()")),
      "ERR-111.2: 0.45s radar ticker MUST detect Nemesis hands-free via teammate 'raid7target'!")
check(int(lua.eval('ForeverNemesisDB.watchlist["sarrid backwood"].sightings')) == 3,
      "ERR-111.2: Teammate raid7target detection must increment sightings to 3")
check(lua.eval("ForeverNemesisAlertFrame.modelBox.model._unitSet") == "raid7target",
      f"ERR-111.2: PlayerModel:SetUnit MUST receive live 'raid7target' token, got {lua.eval('ForeverNemesisAlertFrame.modelBox.model._unitSet')}")

# Now test enemy healer `nameplate2` targeting Sarrid Backwood (`nameplate2target`) behind the player's camera!
lua.execute(r"""
STATE.units.raid7 = nil
ForeverNemesisAlertFrame:Hide()
AdvanceTime(46.0)
STATE.units.nameplate2 = {
    exists = true, isPlayer = true, name = "Healbot", realm = "",
    guid = "Player-16001-00008888", classLoc = "Priest", classFile = "PRIEST",
    faction = "Alliance", enemy = true, combat = true, targetUnit = "remoteSarrid",
}
AdvanceTime(0.50) -- 0.45s ticker sweeps nameplate1target..nameplate40target!
""")
check(bool(lua.eval("ForeverNemesisAlertFrame:IsShown()")),
      "ERR-111.2: 0.45s radar ticker MUST detect Nemesis hands-free via 'nameplate2target'!")
check(int(lua.eval('ForeverNemesisDB.watchlist["sarrid backwood"].sightings')) == 4,
      "ERR-111.2: nameplate2target detection must increment sightings to 4")
check(lua.eval("ForeverNemesisAlertFrame.modelBox.model._unitSet") == "nameplate2target",
      f"ERR-111.2: PlayerModel:SetUnit MUST receive live 'nameplate2target' token, got {lua.eval('ForeverNemesisAlertFrame.modelBox.model._unitSet')}")
check(lua.eval('ForeverNemesisDB.killers["healbot"]') is None,
      "ERR-111.2: QuickMatchOrTrackUnit performance guard must NEVER write non-watched bystanders to db.killers!")

# 8E. Bug 3 Part 1: Battleground Flag / Objective System Message Radar (CHAT_MSG_BG_SYSTEM_HORDE)
lua.execute(r"""
STATE.units.nameplate2 = nil
STATE.units.remoteSarrid = nil
ForeverNemesisAlertFrame:Hide()
AdvanceTime(46.0)
SOUNDS_PLAYED = {}
FireEvent("CHAT_MSG_BG_SYSTEM_HORDE", "The Horde Flag was picked up by Sarrid Backwood!")
""")
check(bool(lua.eval("ForeverNemesisAlertFrame:IsShown()")),
      "ERR-111.3: CHAT_MSG_BG_SYSTEM_HORDE flag pickup announcement MUST trigger Nemesis Alert!")
check(int(lua.eval('ForeverNemesisDB.watchlist["sarrid backwood"].sightings')) == 5,
      "ERR-111.3: BG Objective Alert must increment sightings to 5")
check("BG Objective Alert" in strip_wow_colors(str(lua.eval("ForeverNemesisAlertFrame.statFS:GetText()"))),
      "ERR-111.3: Alert card source label must show 'BG Objective Alert'!")

# 8F. Bug 4: Enemy Nameplate ('V') OFF Diagnostic Warning + Opt-In 45-yd Forward Cone (`enableSoftEnemyCone`) Combat-Safe CVar Sync & Restore!
lua.execute(r"""
STATE.cvars.nameplateShowEnemies = "0"
CHAT_LOG = {}
ForeverNemesis._shownNameplateOffTip = false
ForeverNemesis:CheckNameplateDiagnosticTip()
ForeverNemesis:ToggleMainUI(3)
ForeverNemesis:RefreshMainFrame()
""")
check(bool(lua.eval("not ForeverNemesis:AreEnemyNameplatesEnabled()")),
      "ERR-111.4: AreEnemyNameplatesEnabled() must detect nameplateShowEnemies == '0'")
chat_joined = "\n".join(strip_wow_colors(str(m)) for m in lua.globals().CHAT_LOG.values())
check("Enemy Nameplates are currently OFF" in chat_joined and "'V'" in chat_joined,
      f"ERR-111.4: Expected 1-time chat diagnostic tip when Enemy Nameplates are OFF, got: {chat_joined}")
diag_line = strip_wow_colors(str(lua.eval("ForeverNemesisFrame.tab3Pane.diagFS:GetText()")))
t2_foot = strip_wow_colors(str(lua.eval("ForeverNemesisFrame.tab2Pane.footerFS:GetText()")))
check("Tip: Press 'V' (Enemy Nameplates ON) for automatic 40-yd hands-free 3D scanning!" == diag_line,
      f"ERR-111.4: Tab 3 diagFS must show exact amber 'V' warning, got '{diag_line}'")
check("Tip: Press 'V' (Enemy Nameplates ON) for automatic 40-yd hands-free 3D scanning!" == t2_foot,
      f"ERR-111.4: Tab 2 footerFS must show exact amber 'V' warning, got '{t2_foot}'")

# Opt-in `cbSoftCone` out-of-combat -> sets SoftTargetEnemy = "3"; uncheck -> restores "0"!
check(lua.eval('STATE.cvars.SoftTargetEnemy') == "0", "SoftTargetEnemy must start at '0'")
lua.execute("ForeverNemesisFrame.tab3Pane.cbSoftCone:SetChecked(true); ForeverNemesisFrame.tab3Pane.cbSoftCone:Click()")
check(lua.eval('STATE.cvars.SoftTargetEnemy') == "3" and bool(lua.eval("ForeverNemesis:GetSettings().enableSoftEnemyCone")) is True,
      "ERR-111.4: Checking cbSoftCone out of combat must set SoftTargetEnemy = '3'!")

# Turning Scanner OFF must immediately restore prior SoftTargetEnemy = "0", and turning Scanner ON re-applies "3"!
lua.execute('SlashCmdList["FOREVERNEMESIS"]("off")')
check(lua.eval('STATE.cvars.SoftTargetEnemy') == "0",
      "ERR-111.4: Turning Scanner OFF must restore user's previous SoftTargetEnemy CVar ('0')!")

# Combat-lockdown queue test: enter combat, turn Scanner ON -> queues CVar write until PLAYER_REGEN_ENABLED!
lua.execute(r"""
CVAR_WRITES = {}
STATE.inCombat = true
FireEvent("PLAYER_REGEN_DISABLED")
SlashCmdList["FOREVERNEMESIS"]("on")
""")
check(len(lua.globals().CVAR_WRITES) == 0 and lua.eval('STATE.cvars.SoftTargetEnemy') == "0",
      "ERR-111.4: SoftTargetEnemy MUST NOT be mutated during InCombatLockdown()!")
lua.execute(r"""
STATE.inCombat = false
FireEvent("PLAYER_REGEN_ENABLED")
""")
check(lua.eval('STATE.cvars.SoftTargetEnemy') == "3",
      "ERR-111.4: PLAYER_REGEN_ENABLED must flush queued SoftTargetEnemy = '3' immediately after combat!")

# Uncheck in combat -> queues restore until PLAYER_REGEN_ENABLED!
lua.execute(r"""
STATE.inCombat = true
FireEvent("PLAYER_REGEN_DISABLED")
ForeverNemesisFrame.tab3Pane.cbSoftCone:SetChecked(false)
ForeverNemesisFrame.tab3Pane.cbSoftCone:Click()
""")
check(lua.eval('STATE.cvars.SoftTargetEnemy') == "3",
      "ERR-111.4: Mid-combat uncheck must wait for combat end before restoring CVar")
lua.execute(r"""
STATE.inCombat = false
FireEvent("PLAYER_REGEN_ENABLED")
STATE.cvars.nameplateShowEnemies = "1"
ForeverNemesis:RefreshAllUI()
""")
check(lua.eval('STATE.cvars.SoftTargetEnemy') == "0" and lua.eval("ForeverNemesisDB.savedSoftEnemyCVar") is None,
      "ERR-111.4: Combat end after unchecking cbSoftCone must restore SoftTargetEnemy = '0' and clear savedSoftEnemyCVar!")

# Re-verify 0 2D sibling overlaps & 100% button-fit across ALL tabs (including 8-checkbox Tab 3!) in BOTH themes!
for theme_name in ("navy", "wow"):
    lua.execute(f'ForeverNemesis:GetSettings().theme = "{theme_name}"; ForeverNemesis:RefreshAllUI()')
    for tab_idx in (1, 2, 3):
        lua.execute(f"ForeverNemesis:ToggleMainUI({tab_idx})")
        ov = [x for x in lua.eval("ResolveFrameRects(ForeverNemesisFrame)").values()]
        check(len(ov) == 0, f"ERR-111 2D Overlap in ForeverNemesisFrame Tab {tab_idx} ({theme_name}): {ov}")
        assert_all_buttons_fit(f"ERR111/{theme_name}/Tab{tab_idx}")
    ov_a = [x for x in lua.eval("ResolveFrameRects(ForeverNemesisAlertFrame)").values()]
    check(len(ov_a) == 0, f"ERR-111 2D Overlap in ForeverNemesisAlertFrame ({theme_name}): {ov_a}")

check(len(lua.globals().FORBIDDEN_LOG) == 0, f"ADDON_ACTION_FORBIDDEN triggered: {dict(lua.globals().FORBIDDEN_LOG)}")
check(len(lua.globals().BLOCKED_LOG) == 0, f"ADDON_ACTION_BLOCKED triggered: {dict(lua.globals().BLOCKED_LOG)}")
print("[PASS 9] Scenario 8: ERR-111 Frame-0 Unknown->UNIT_NAME_UPDATE, 0.45s *target Radar, BG Flag/Scoreboard Radar, Nameplate 'V' Tip & 45-yd Cone verified!")
print(f"\nALL {PASS_COUNT}/{PASS_COUNT} FOREVERNEMESIS v1.0.1.02 ASSERTIONS PASSED 100% GREEN!")

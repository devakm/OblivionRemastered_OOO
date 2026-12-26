-- ===========================================================================
-- HARD BLOCK: C:\games\Steam\steamapps\common\ is READ-ONLY.
-- The ONLY permitted ops on that path are Get-Content / Select-String reads.
-- NEVER write, edit, copy, move, or patch any file under that path. Ever.
-- Violations: 2026-03-14 (Copy-Item), 2026-03-22 (Set-Content in-place patch)
-- ===========================================================================
-- Begone v1.6.2
-- v1.6.2 (2026-12-26): on a UE4SS without the game thread timers (older than December 2025), Begone writes one line that
-- names the UE4SS to install, and stops. Before, it wrote eight ERR timer lines at each area load.
-- v1.6.1 (2026-12-23): World.StreamingLevels is read on the game thread only, and never past its end (crash
-- exe+331b38c). No LoopAsync. The passes after a cell load run one time each, as planned. Before, each one repeated for ever.
-- v1.6.0 (2026-12-22): cast_hook is off by default, so a release with no settings.json writes no cast
-- log. Light and heavy settings files: ue4ss_mods/diagnostics (MapClone repository).
-- v1.5.0 (2026-12-13): NavTrace hits, a TEMPORARY DIAGNOSTIC (SERAN-PROBE-T1). Physics line
-- traces at NPC stalls and player casts. Switch navtrace_hits (default false). README.md.
-- Plugin-agnostic UE4SS actor suppressor for Oblivion Remastered.
-- It is now a debugging tool: the build suppresses actors statically (ClassIndex=0).
--
-- Settings: ue4ss\Mods\Begone\settings.json (plain JSON). Change a setting there,
-- never in this script. Keys, defaults and meaning: README.md in the mod folder.
-- Loads *.json config files from two locations and suppresses actors each time
-- a matching cell loads.  Designed so any mod can ship a JSON config without
-- touching shared Lua scripts.
--
-- Config search order (both scanned; entries from all files are merged):
--   1. ue4ss\Mods\Begone\Config\               (mod-local, for mod developers)
--   2. ..\..\Content\Dev\ObvData\Data\Begone\  (game Data path, for end users)
--
-- Config format  (<anything>.json):
--   {
--     "Plugin": "SomeMod.esp",
--     "WaterCaves": ["L_LevelName16C", ...],   -- optional; level names with VWaterVolume
--     "Cells": {
--       "L_LevelName16C": [
--         {
--           "name": "BP_SomeActor_C_0",
--           "cls": "BP_SomeActor_C",
--           "actions": ["hide", "collision"]
--         }
--       ]
--     }
--   }
--
-- Supported actions (may be combined in any order):
--   "hide"      -> actor:SetActorHiddenInGame(true)
--   "collision" -> actor:SetActorEnableCollision(false)
--   "niagara"   -> NiagaraComponent:Deactivate()  (kills dynamic-light spawner)
--
-- Cell name key: the 16-char-truncated UE5 streaming level package basename.
-- (e.g. "L_DrownedHopesCa", not "L_DrownedHopesCave")
--
-- Install:
--   Copy Mods/Begone/ to  <game>\OblivionRemastered\Binaries\Win64\ue4ss\Mods\
--   Add to mods.txt:  Begone : 1
--   Drop plugin JSON files in  ue4ss\Mods\Begone\Config\  or in the Data path.
-- -----------------------------------------------------------------------------

-- Without these two functions nothing here can run. A beta1 player took the ERR timer lines for the cause of a crash.
if not (LoopInGameThreadWithDelay and ExecuteInGameThreadWithDelay) then
    print('\n[BEGONE] This UE4SS is too old, so Begone is off. Install the file named "UE4SS new" (v3.0.1-1164), under '
        .. 'Update files on nexusmods.com/oblivionremastered/mods/32. The RAX mod of OOO needs it too.\n')
    return
end

-- The In-Game hook and the log analyzers read this path. It is not a setting.
local LOG_PATH = "C:/Temp/Begone.log"
-- Relative to the Binaries\Win64 working directory, as CONFIG_DIRS below.
local SETTINGS_PATH = "ue4ss\\Mods\\Begone\\settings.json"

-- --- Settings JSON reader -------------------------------------------------------
-- Reads standard JSON, plus // line comments (as RAX reads its settings files).
-- Returns the value, or nil and an error text. A JSON null becomes JSON_NULL.
local JSON_NULL = setmetatable({}, {__tostring = function() return "null" end})
local JSON_ESC = {['"'] = '"', ["\\"] = "\\", ["/"] = "/", b = "\b", f = "\f",
    n = "\n", r = "\r", t = "\t"}
local JSON_WORDS = {["true"] = true, ["false"] = false, ["null"] = JSON_NULL}
local function jsonDecode(text)
    local pos = 1
    if text:sub(1, 3) == "\239\187\191" then pos = 4 end   -- UTF-8 byte order mark
    local function fail(msg) error({msg = msg .. " at byte " .. pos}, 0) end
    local function skip()
        while true do
            local _, e = text:find("^[ \t\r\n]+", pos)
            if e then pos = e + 1 end
            if text:sub(pos, pos + 1) ~= "//" then return end
            local nl = text:find("\n", pos, true)
            pos = nl and nl + 1 or #text + 1
        end
    end
    local function str()
        local buf = {}
        pos = pos + 1   -- the opening quote
        while true do
            local c = text:sub(pos, pos)
            if c == "" then fail("unterminated string") end
            if c == '"' then pos = pos + 1; return table.concat(buf) end
            if c == "\\" then
                local e = text:sub(pos + 1, pos + 1)
                if e == "u" then
                    local hex = text:match("^%x%x%x%x", pos + 2)
                    if not hex then fail("bad \\u escape") end
                    buf[#buf + 1] = utf8.char(tonumber(hex, 16)); pos = pos + 6
                elseif JSON_ESC[e] then
                    buf[#buf + 1] = JSON_ESC[e]; pos = pos + 2
                else
                    fail("bad escape")
                end
            else
                buf[#buf + 1] = c; pos = pos + 1
            end
        end
    end
    local value
    local function list(close, item)
        pos = pos + 1; skip()
        if text:sub(pos, pos) == close then pos = pos + 1; return end
        while true do
            item(); skip()
            local d = text:sub(pos, pos); pos = pos + 1
            if d == close then return end
            if d ~= "," then pos = pos - 1; fail("expected ',' or '" .. close .. "'") end
            skip()
        end
    end
    value = function()
        skip()
        local c = text:sub(pos, pos)
        if c == "{" then
            local obj = {}
            list("}", function()
                if text:sub(pos, pos) ~= '"' then fail("expected a key") end
                local k = str(); skip()
                if text:sub(pos, pos) ~= ":" then fail("expected ':'") end
                pos = pos + 1
                obj[k] = value()
            end)
            return obj
        elseif c == "[" then
            local arr = {}
            list("]", function() arr[#arr + 1] = value() end)
            return arr
        elseif c == '"' then
            return str()
        end
        local num = text:match("^-?%d+%.?%d*", pos)
        if num then
            num = num .. (text:match("^[eE][-+]?%d+", pos + #num) or "")
            pos = pos + #num
            return tonumber(num)
        end
        for word, v in pairs(JSON_WORDS) do
            if text:sub(pos, pos + #word - 1) == word then pos = pos + #word; return v end
        end
        fail("unexpected character")
    end
    local ok, res = pcall(function()
        local v = value(); skip()
        if pos <= #text then fail("text after the end") end
        return v
    end)
    if ok then return res end
    return nil, type(res) == "table" and res.msg or tostring(res)
end

-- --- Settings ---------------------------------------------------------------------
-- {key, kind, default, minimum}. Kinds: bool, num, int, xy and xyz (an object
-- {"x":, "y":[, "z":]}), points (an array of {"id":, "x":, "y":, "z":}), sites (an array of
-- {"name":, "camp": xy, "fire": xyz, "marker": xyz[, "targets": points][, "census_radius": num]}).
-- A key that settings.json does not set keeps this default. The defaults are the safe
-- values: every probe off, no NavTrace site. The values in use are in settings.json.
local SETTINGS_SPEC = {
    {"verbose",                "bool",   false},
    {"cast_hook",              "bool",   false},
    {"dump_nearby_actors",     "bool",   false},
    {"nearby_radius",          "num",    900, 1},
    -- SAFETY: the component dump reaches components through actor:GetComponentsByClass(),
    -- never a global FindAllOf on a component class (the T46 crash pattern).
    {"dump_actor_components",  "bool",   false},
    {"dump_camp_actors",       "bool",   false},
    {"camp_radius",            "num",    250, 1},
    -- NavTrace is a TEMPORARY DIAGNOSTIC. A navigation fix ships as cooked data, never Lua.
    {"navtrace",               "bool",   false},
    {"navtrace_camp",          "xy",     nil},
    {"navtrace_fire",          "xyz",    nil},
    {"navtrace_marker",        "xyz",    nil},
    {"navtrace_targets",       "points", {}},
    {"navtrace_fprint",        "points", {}},
    -- More sites (v1.7): a cast picks the site nearest the player (README.md, "Site list").
    {"navtrace_sites",         "sites",  {}},
    {"navtrace_census_radius", "num",    2000, 1},
    {"navtrace_census_every",  "int",    20, 1},
    {"navtrace_grid_radius",   "num",    1500, 0},
    {"navtrace_period_ms",     "int",    500, 100},
    {"navtrace_cast_dumps",    "bool",   false},
    {"navtrace_live_queries",  "bool",   true},
    -- SMHC-T8 (2026-12-11): true crashed the game. Keep it false (README.md).
    {"navtrace_acc_radius",    "bool",   false},
    -- Physics line traces at NPC stalls and player casts (SERAN-PROBE-T1). TEMPORARY DIAGNOSTIC.
    {"navtrace_hits",          "bool",   false},
    {"navtrace_hits_len",      "num",    600, 50},
}

-- Lower case and no spaces, so that a log line never holds a word the log parsers
-- search for (BOOT, MATCH, ACTION ...).
local function settingsText(s) return (tostring(s):lower():gsub("%s+", "_")) end

local function settingsPoint(v, need_z)
    if type(v) ~= "table" or type(v.x) ~= "number" or type(v.y) ~= "number" then return nil end
    if need_z and type(v.z) ~= "number" then return nil end
    return {X = v.x, Y = v.y, Z = v.z, id = type(v.id) == "string" and v.id or nil}
end

local function settingsValue(kind, v, min)
    if kind == "bool" then return type(v) == "boolean", v end
    if kind == "num" then return type(v) == "number" and v >= min, v end
    if kind == "int" then
        return math.type(v) == "integer" and v >= min, v
    end
    if kind == "xy" or kind == "xyz" then
        local p = settingsPoint(v, kind == "xyz")
        return p ~= nil, p
    end
    if type(v) ~= "table" or v == JSON_NULL or (next(v) ~= nil and v[1] == nil) then return false end
    if kind == "sites" then
        local out = {}
        for i, s in ipairs(v) do
            if type(s) ~= "table" or type(s.name) ~= "string" then return false end
            local ok, tg = settingsValue("points", s.targets or {})
            local c = s.census_radius
            out[i] = {name = settingsText(s.name), camp = settingsPoint(s.camp, false), fire = settingsPoint(s.fire, true),
                marker = settingsPoint(s.marker, true), targets = tg, census = c}
            if not (ok and out[i].camp and out[i].fire and out[i].marker) then return false end
            if c ~= nil and not (type(c) == "number" and c >= 1) then return false end
        end
        return true, out
    end
    local pts = {}
    for i, p in ipairs(v) do
        pts[i] = settingsPoint(p, true)
        if not (pts[i] and pts[i].id) then return false end
    end
    return true, pts
end

-- Returns the settings table and the SETTINGS lines for the log (the log opens later).
local function loadSettings()
    local S, notes, n = {}, {}, 0
    for _, sp in ipairs(SETTINGS_SPEC) do S[sp[1]] = sp[3] end
    local f = io.open(SETTINGS_PATH, "r")
    if not f then
        return S, {"SETTINGS none file=" .. SETTINGS_PATH .. " defaults=all"}
    end
    local text = f:read("*a"); f:close()
    local data, err = jsonDecode(text)
    if type(data) ~= "table" or data == JSON_NULL or data[1] ~= nil then
        return S, {"SETTINGS ERR file=" .. SETTINGS_PATH .. " defaults=all msg="
            .. settingsText(err or "the file is not a json object")}
    end
    local known = {}
    for _, sp in ipairs(SETTINGS_SPEC) do
        local key, kind, min = sp[1], sp[2], sp[4]
        known[key] = true
        if data[key] ~= nil then
            local ok, v = settingsValue(kind, data[key], min)
            if ok then
                S[key], n = v, n + 1
            else
                notes[#notes + 1] = "SETTINGS WARN key=" .. key .. " msg=bad_value_default_kept"
            end
        end
    end
    for key in pairs(data) do
        if not known[key] then
            local hint = key:lower() == key and "" or "_keys_are_lower_case"
            notes[#notes + 1] = "SETTINGS WARN key=" .. settingsText(key) .. " msg=unknown_key_ignored" .. hint
        end
    end
    local s1 = S.navtrace_sites[1]
    if S.navtrace and s1 and not (S.navtrace_camp and S.navtrace_fire and S.navtrace_marker) then
        -- No main site: the first listed site is the main site until a cast picks another one.
        S.navtrace_camp, S.navtrace_fire, S.navtrace_marker = s1.camp, s1.fire, s1.marker
        S.navtrace_targets, S.navtrace_census_radius = s1.targets, s1.census or S.navtrace_census_radius
        table.remove(S.navtrace_sites, 1)
    end
    if S.navtrace and not (S.navtrace_camp and S.navtrace_fire and S.navtrace_marker) then
        S.navtrace = false
        notes[#notes + 1] = "SETTINGS WARN key=navtrace msg=no_camp_fire_or_marker_navtrace_off"
    end
    table.insert(notes, 1, string.format("SETTINGS file=%s keys=%d", SETTINGS_PATH, n))
    return S, notes
end

local S, SETTINGS_LINES = loadSettings()

-- Meaning of each setting: README.md. The names below are the names the code uses.
local VERBOSE                 = S.verbose
local SEND_SPELL_CAST_ENABLED = S.cast_hook
local DUMP_NEARBY_ACTORS      = S.dump_nearby_actors
local NEARBY_RADIUS           = S.nearby_radius
local DUMP_ACTOR_COMPONENTS   = S.dump_actor_components
local DUMP_CAMP_ACTORS        = S.dump_camp_actors
local CAMP_RADIUS             = S.camp_radius
-- With NavTrace on, a player spell cast starts NavTrace and writes a NAV MARK line.
-- F7 only stops NavTrace. Design: investigations/smokehole-nav/01-logging-design/README.md.
local NAVTRACE_ENABLED        = S.navtrace
local NAVTRACE_CAMP_X         = S.navtrace_camp and S.navtrace_camp.X
local NAVTRACE_CAMP_Y         = S.navtrace_camp and S.navtrace_camp.Y
local NAVTRACE_CENSUS_R       = S.navtrace_census_radius
local NAVTRACE_PERIOD_MS      = S.navtrace_period_ms
local NAVTRACE_CENSUS_EVERY   = S.navtrace_census_every
-- Freeze guard (SMHC-T3): with NavTrace on, the cast skips the nearby-actor, component
-- and camp dumps unless this is true. The ACTION line, the water probe and NAV MARK stay.
local NAVTRACE_CAST_DUMPS     = S.navtrace_cast_dumps
local NAVTRACE_LIVE_QUERIES   = S.navtrace_live_queries
local NAVTRACE_ACC_RADIUS     = S.navtrace_acc_radius
-- Hits (v1.5): physics line traces at an NPC stall and at each player cast (NAV HIT lines).
local NAVTRACE_HITS           = S.navtrace_hits
local NAVTRACE_HITS_LEN       = S.navtrace_hits_len
-- --- Game thread timers and safe list reads -----------------------------------
-- UE4SS runs LoopAsync callbacks on its own thread. A read past the end of a TArray does not give nil: UE4SS adds null
-- entries to the live engine array (LuaTArray.cpp, AddZeroed). The game changes World.StreamingLevels at each cell
-- change. So a loop on the other thread can leave a null entry there, and the game crashes on it (exe+331b38c,
-- MapClone investigations/streaming-null-crash). Rules: no LoopAsync in this script, and read the list only with
-- streamingLevels() and levelAt().
local function timerError(err) print("\n[BEGONE] ERR timer: " .. tostring(err)) end

-- Repeats fn on the game thread. fn returns true to stop.
local function gameLoop(ms, fn)
    local handle
    local made, res = pcall(LoopInGameThreadWithDelay, ms, function()     -- it throws when UE4SS has no tick hook
        local ok, stop = pcall(fn)
        if not ok then timerError(stop) end
        if ok and stop == true and handle then CancelDelayedAction(handle) end
    end)
    if made then handle = res else timerError(res) end
end

-- Runs fn one time on the game thread.
local function gameOnce(ms, fn)
    local made, res = pcall(ExecuteInGameThreadWithDelay, ms, function()
        local ok, err = pcall(fn)
        if not ok then timerError(err) end
    end)
    if not made then timerError(res) end
end

-- The live World.StreamingLevels array, or nil when this is not the game thread.
local function streamingLevels(world)
    if not (IsInGameThread and IsInGameThread()) then return nil end
    local ok, levels = pcall(function() return world.StreamingLevels end)
    return ok and levels or nil
end

-- Entry i, or nil past the present end. It reads the length again each time, because a call between two reads can
-- change the list.
local function levelAt(levels, i)
    if i < 1 or i > #levels then return nil end
    return levels[i]
end

-- Run-time state, true while NavTrace records. Then each other Begone timer callback returns
-- at once. Since v1.6.1 all timers run on the game thread. Before, UE4SS 5e62799 ran them on its async thread, with
-- no lock against the Lua of hooks and game-thread actions on the same Lua state. While
-- NavTrace records, the game thread runs Lua every tick, so Begone keeps Lua on one thread.
local navtrace_recording = false

-- Config directories (relative to Binaries\Win64\ working directory)
local CONFIG_DIRS = {
    "ue4ss\\Mods\\Begone\\Config",
    "..\\..\\Content\\Dev\\ObvData\\Data\\Begone",
}

-- Truncate log at boot so each game session starts fresh.
do local f = io.open(LOG_PATH, "w"); if f then f:close() end end

local function log(msg)
    local f = io.open(LOG_PATH, "a")
    if f then f:write(os.date("[%Y-%m-%d %H:%M:%S] ") .. msg .. "\n"); f:close() end
end
-- The SETTINGS lines come first, before the LOAD and BOOT lines.
for _, line in ipairs(SETTINGS_LINES) do log(line) end

-- --- Minimal JSON parser -----------------------------------------------------
-- Handles our fixed schema only: top-level "Plugin" string + "Cells" object.
-- Collapses whitespace so patterns work across original newlines.
-- Supports both "action":"x" (single, backward compat) and "actions":["x","y"].
local function parseConfig(path)
    local f = io.open(path, "r")
    if not f then log("LOAD  ERR  cannot open: " .. path); return nil, nil end
    local text = f:read("*a"); f:close()
    text = text:gsub("%s+", " ")
    local plugin = text:match('"Plugin"%s*:%s*"([^"]+)"') or "unknown"
    local cells = {}
    -- %b[] matches balanced [...] so nested "actions":[...] don't truncate the outer match.
    for level, br_arr in text:gmatch('"(L_[^"]+)"%s*:%s*(%b[])') do
        local arr_str = br_arr:sub(2, -2)  -- strip enclosing [ ]
        cells[level] = {}
        for obj in arr_str:gmatch('%b{}') do
            local name = obj:match('"name"%s*:%s*"([^"]+)"')
            local cls  = obj:match('"cls"%s*:%s*"([^"]+)"')
            if name and cls then
                -- Parse actions: "actions":["a","b"] takes priority; fall back to "action":"a"
                local actions = {}
                local arr = obj:match('"actions"%s*:%s*%[(.-)%]')
                if arr then
                    for a in arr:gmatch('"([^"]+)"') do table.insert(actions, a) end
                else
                    local single = obj:match('"action"%s*:%s*"([^"]+)"')
                    if single then table.insert(actions, single) end
                end
                if #actions > 0 then
                    table.insert(cells[level], {name=name, cls=cls, actions=actions})
                end
            end
        end
    end
    local water_caves = {}
    local wc_arr = text:match('"WaterCaves"%s*:%s*%[(.-)%]')
    if wc_arr then
        for name in wc_arr:gmatch('"([^"]+)"') do table.insert(water_caves, name) end
    end
    return plugin, cells, water_caves
end

-- --- Config loader -----------------------------------------------------------
-- Scans both CONFIG_DIRS for *.json, merges all entries into one table.
local function loadAllConfigs()
    local combined = {}
    local water_caves = {}
    local n_cfg = 0
    for _, dir in ipairs(CONFIG_DIRS) do
        local p = io.popen(string.format('dir /b /a-d "%s\\*.json" 2>nul', dir))
        if p then
            for fname in p:lines() do
                local plugin, cells, wc = parseConfig(dir .. "\\" .. fname)
                if cells then
                    local n_cells, n_wc = 0, 0
                    for level, entries in pairs(cells) do
                        if not combined[level] then combined[level] = {} end
                        for _, e in ipairs(entries) do table.insert(combined[level], e) end
                        n_cells = n_cells + 1
                    end
                    for _, name in ipairs(wc) do water_caves[name] = true; n_wc = n_wc + 1 end
                    log(string.format("LOAD  %-46s  plugin=%-38s  cells=%d  wc=%d",
                        fname, plugin, n_cells, n_wc))
                    n_cfg = n_cfg + 1
                end
            end
            p:close()
        end
    end
    local n_levels, n_entries = 0, 0
    for _, v in pairs(combined) do n_levels = n_levels + 1; n_entries = n_entries + #v end
    log(string.format("BOOT  configs=%d  levels=%d  entries=%d", n_cfg, n_levels, n_entries))
    return combined, water_caves
end

local SUPPRESS, WATER_CAVES = loadAllConfigs()
-- NAV CONFIG comes directly after the BOOT line, for each switch value (design 3.5).
local NAVTRACE_SESSION = os.date("%Y%m%d-%H%M%S")
if NAVTRACE_ENABLED then
    log(string.format("NAV CONFIG enabled=1 v=1.7 session=%s camp=%.0f,%.0f period_ms=%d timer=game "
        .. "queries=%d cast_dumps=%d acc=%d hits=%d sites=%d%s", NAVTRACE_SESSION, NAVTRACE_CAMP_X, NAVTRACE_CAMP_Y,
        NAVTRACE_PERIOD_MS, NAVTRACE_LIVE_QUERIES and 1 or 0, NAVTRACE_CAST_DUMPS and 1 or 0,
        NAVTRACE_ACC_RADIUS and 1 or 0, NAVTRACE_HITS and 1 or 0, 1 + #S.navtrace_sites,
        SEND_SPELL_CAST_ENABLED and "" or " warn=no_cast_hook"))
else
    log("NAV CONFIG enabled=0 session=" .. NAVTRACE_SESSION)
end
local UEHelpers  = require("UEHelpers")
local restartSeq = 0
local lastRestartTime  = 0   -- os.time() of most recent ClientRestart
local lastRestartGrace = 0   -- seconds to block getAllInteriorLevels() after restart
                             -- 0 = cell transition (safe after 500 ms)
                             -- 8 = save-game load (double-restart within 5 s)
local logged_done = {}  -- fn..":"..action -> true; log-dedup only (NOT an action gate)
local runSuppressPass  -- forward declared

-- --- World path probe --------------------------------------------------------
-- Reads StreamingLevels, returns two sorted pipe-separated strings:
--   vis = only bIsVisible=true interior levels (short basename)
--   all = all interior levels; loaded-but-invisible prefixed with [H]
local function getAllInteriorLevels()
    -- Guard: save-game loads fire two rapid ClientRestarts and leave freed
    -- ULevelStreaming pointers alive in StreamingLevels for several seconds.
    -- sl:IsValid() on a freed UObject is a C++ SEH crash pcall cannot catch.
    -- Skip the probe for lastRestartGrace seconds after the most recent restart.
    if os.time() - lastRestartTime < lastRestartGrace then return nil, nil end
    local ok1, world = pcall(function() return UEHelpers.GetWorld() end)
    if not (ok1 and world and world:IsValid()) then return nil, nil end
    local slevels = streamingLevels(world)
    -- Guard: during engine shutdown StreamingLevels count drops to 0 before
    -- the sl userdata pointers are freed.  Iterating them after that point
    -- causes sl:IsValid() -> GetInternalIndex C++ SEH that pcall cannot catch.
    if not slevels or #slevels == 0 then return nil, nil end
    -- Guard: exterior Tamriel has 100+ tile ULevelStreaming entries.  Iterating
    -- them to call sl:IsValid() races with GC (exterior tiles load/unload
    -- constantly as the player walks around).  Interior cells have at most ~20
    -- streaming entries.  Skip the probe entirely when above that threshold.
    if #slevels > 40 then return nil, nil end
    local vis_list, all_list = {}, {}
    for i = 1, #slevels do
        local sl = levelAt(slevels, i)
        if sl and sl:IsValid() then
            local ok4, pkg = pcall(function() return sl.PackageNameToLoad:ToString() end)
            if ok4 and pkg and (
                pkg:find("/Maps/Interiors/", 1, true) or
                pkg:find("L_DrownedHopesCa0", 1, true)
            ) then
                local short = pkg:match("([^/]+)$") or pkg
                local ok3, vis = pcall(function() return sl.bIsVisible end)
                local is_vis = ok3 and vis
                table.insert(all_list, is_vis and short or ("[H]"..short))
                if is_vis then table.insert(vis_list, short) end
            end
        end
    end
    table.sort(vis_list); table.sort(all_list)
    local v = #vis_list > 0 and table.concat(vis_list, "|") or "NONE"
    local a = #all_list > 0 and table.concat(all_list, "|") or "NONE"
    return v, a
end

-- Dumps ALL streaming level PackageNameToLoad values to the log (diagnostic only).
-- Call on [CHANGED] events to capture the raw path when zone 2 fails to detect.
local function dumpAllPackages()
    local ok1, world = pcall(function() return UEHelpers.GetWorld() end)
    if not (ok1 and world and world:IsValid()) then return end
    local slevels = streamingLevels(world)
    if not slevels then return end
    local pkgs = {}
    for i = 1, #slevels do
        local sl = levelAt(slevels, i)
        if sl and sl:IsValid() then
            local ok4, pkg = pcall(function() return sl.PackageNameToLoad:ToString() end)
            local ok3, vis = pcall(function() return sl.bIsVisible end)
            if ok4 and pkg and pkg ~= "" then
                local vis_flag = (ok3 and vis) and "V" or "H"
                table.insert(pkgs, vis_flag .. pkg)
            end
        end
    end
    table.sort(pkgs)
    log("[PKG_DUMP] " .. (#pkgs > 0 and table.concat(pkgs, "  ") or "(empty)"))
end

-- Converts a pipe-separated vis string into a set table: { name=true, ... }
local function toSet(pipe_str)
    local s = {}
    if pipe_str and pipe_str ~= "NONE" then
        for name in pipe_str:gmatch("[^|]+") do s[name] = true end
    end
    return s
end

-- Returns a sorted array of keys in cur that are absent from prev.
local function setDiff(cur, prev)
    local new = {}
    for k in pairs(cur) do if not prev[k] then table.insert(new, k) end end
    table.sort(new)
    return new
end

local function probeLog(tag, vis, all)
    log(string.format("PROBE [%s]  vis=%s  all=%s", tag, vis or "NONE", all or "NONE"))
end

-- --- Probe loop --------------------------------------------------------------
-- Runs every 1s on the game thread through the outer gameLoop (do NOT call gameLoop inside probeLoop --
-- that would start an extra loop each tick). gameOnce is safe there.
-- [CHANGED]: visible interior set grew -- fires targeted suppress for new zones.
local last_set      = {}
local last_vis_str  = "NONE"

-- --- Water state tracker -----------------------------------------------------
-- Declared here so probeLoop() can reference them (must be in lexical scope
-- before the function is defined; Lua locals are not visible before declaration).
local is_underwater    = false
local in_water_cave   = false
local in_WaterBodyLake = false   -- player overlapping WaterBodyLake (unconditional)
local in_VWaterVolume  = false   -- player overlapping VWaterVolume (unconditional)

-- WATER_CAVES: set of level names that contain VWaterVolume actors.
-- Populated from "WaterCaves" arrays in config JSON files (not hardcoded here).

local function probeLoop()
    local vis, all = getAllInteriorLevels()
    local vis_str  = vis or "NONE"
    local cur_set  = toSet(vis)
    local newly    = setDiff(cur_set, last_set)
    local changed  = vis_str ~= last_vis_str

    if changed then
        probeLog("CHANGED", vis, all)
        dumpAllPackages()
        last_set     = cur_set
        last_vis_str = vis_str
        -- Update water-cave state.
        if vis_str == "NONE" then
            in_water_cave = false
            is_underwater = false
        end
        for _, z in ipairs(newly) do
            if WATER_CAVES[z] then in_water_cave = true end
        end
        if #newly > 0 then
            logged_done = {}
            local zones = newly  -- capture for closures
            for _, ms in ipairs({500, 2000, 5000}) do
                gameOnce(ms, function()
                    if navtrace_recording then return end
                    runSuppressPass(zones, VERBOSE)
                end)
            end
        end
    end
end
gameLoop(1000, function()
    if not navtrace_recording then probeLoop() end
end)

-- --- Suppress pass -----------------------------------------------------------
-- zone_list: array of short zone names to process.
-- nil is a safety fallback only -- callers must pass the current visible zone list.
-- Actions are always applied (idempotent). logged_done only deduplicates log output.
local function getEntries(zone_list)
    if not zone_list then
        local all = {}
        for _, entries in pairs(SUPPRESS) do
            for _, e in ipairs(entries) do table.insert(all, e) end
        end
        return all
    end
    local result = {}
    for _, z in ipairs(zone_list) do
        if SUPPRESS[z] then
            for _, e in ipairs(SUPPRESS[z]) do table.insert(result, e) end
        end
    end
    return result
end

runSuppressPass = function(zone_list, verbose)
    -- Fast exit: no suppression entries for these zones → skip entirely.
    -- IMPORTANT: this check must come before getAllInteriorLevels() because
    -- getAllInteriorLevels() iterates world.StreamingLevels and calls sl:IsValid()
    -- on each entry.  Stale ULevelStreaming pointers (e.g. during a water-zone
    -- activation that briefly adds/removes a streaming entry) cause an SEH crash
    -- at GetInternalIndex that pcall cannot catch.  Zones with no entries (e.g.
    -- DeepCoverCave) skip the level check entirely and never touch streaming ptrs.
    local entries = getEntries(zone_list)
    if #entries == 0 then return end
    -- Guard: timer callbacks queued during level load can fire after the level
    -- begins tearing down.  FindAllOf iterating a freed UObject causes an SEH crash
    -- that pcall cannot catch.  Bail early if the interior is no longer loaded.
    -- Use cached last_vis_str instead of calling getAllInteriorLevels() here:
    -- getAllInteriorLevels() calls sl:IsValid() on ULevelStreaming ptrs that may be
    -- freed when the water system activates (VWaterVolume injection causes this).
    -- last_vis_str is at most 1s stale (updated by probeLoop) and safe to read.
    if zone_list then
        if last_vis_str == "NONE" then return end
        local vis_set = toSet(last_vis_str)
        local still_here = false
        for _, z in ipairs(zone_list) do
            if vis_set[z] then still_here = true; break end
        end
        if not still_here then return end
    end
    local nc_map  = {}
    local plc_map = {}
    local function buildMap(cls, dest)
        local ok, all = pcall(function() return FindAllOf(cls) end)
        if not (ok and all) then return end
        for _, comp in ipairs(all) do
            if comp and comp:IsValid() then
                local ok2, ofn = pcall(function() return comp:GetOwner():GetFullName() end)
                if ok2 and ofn then
                    if not dest[ofn] then dest[ofn] = {} end
                    table.insert(dest[ofn], comp)
                end
            end
        end
    end
    buildMap("NiagaraComponent",    nc_map)
    buildMap("PointLightComponent", plc_map)
    buildMap("SpotLightComponent",  plc_map)
    buildMap("RectLightComponent",  plc_map)

    for _, e in ipairs(entries) do
        local ok_fa, actors = pcall(function() return FindAllOf(e.cls) end)
        if ok_fa and actors then
            for _, actor in ipairs(actors) do
                if actor and actor:IsValid() then
                    local ok_fn, fn = pcall(function() return actor:GetFullName() end)
                    local _ms, _me
                    if ok_fn then _ms, _me = fn:find(e.name, 1, true) end
                    if _ms and not fn:sub(_me+1, _me+1):match("[%w]") then
                        if verbose and not logged_done[fn .. ":match"] then
                            log(string.format("  MATCH %-42s  fn=%s", e.name, fn))
                            logged_done[fn .. ":match"] = true
                        end
                        for _, action in ipairs(e.actions) do
                            local key = fn .. ":" .. action
                            if action == "hide" then
                                local ok = pcall(function() actor:SetActorHiddenInGame(true) end)
                                if verbose and not logged_done[key] then
                                    log(string.format("  SUPR  %-9s  %-42s  %s", "hide", e.name, ok and "OK" or "ERR"))
                                    logged_done[key] = true
                                end
                            elseif action == "collision" then
                                local ok = pcall(function() actor:SetActorEnableCollision(false) end)
                                if verbose and not logged_done[key] then
                                    log(string.format("  SUPR  %-9s  %-42s  %s", "collision", e.name, ok and "OK" or "ERR"))
                                    logged_done[key] = true
                                end
                            elseif action == "niagara" then
                                local n_nc, n_plc = 0, 0
                                local ncs = nc_map[fn]
                                if ncs then
                                    for _, nc in ipairs(ncs) do
                                        if nc and nc:IsValid() then pcall(function() nc:Deactivate() end); n_nc = n_nc + 1 end
                                    end
                                end
                                local plcs = plc_map[fn]
                                if plcs then
                                    for _, plc in ipairs(plcs) do
                                        if plc and plc:IsValid() then
                                            if not pcall(function() plc:SetIntensity(0.0) end) then
                                                pcall(function() plc.bVisible = false end)
                                            end
                                            n_plc = n_plc + 1
                                        end
                                    end
                                end
                                if verbose and not logged_done[key] then
                                    log(string.format("  SUPR  %-9s  %-42s  OK (nc=%d si=%d)", "niagara", e.name, n_nc, n_plc))
                                    logged_done[key] = true
                                end
                            end
                        end
                    end
                end
            end
        end
    end
end

-- --- Periodic re-suppress ----------------------------------------------------
-- Full-scan fallback every 30s; covers zones that reload outside a CHANGED event.
-- IMPORTANT: only suppresses the currently-visible zones -- never fires globally.
local function periodicSuppress(seq)
    if restartSeq ~= seq then return end
    local ok_p, pawn = pcall(function() return UEHelpers.GetPlayerCharacter() end)
    if ok_p and pawn and pawn:IsValid() then
        -- Use cached last_vis_str (safe; avoids sl:IsValid() SEH on stale ptrs).
        local cur_zones = {}
        if last_vis_str and last_vis_str ~= "NONE" then
            for name in last_vis_str:gmatch("[^|]+") do
                if SUPPRESS[name] then table.insert(cur_zones, name) end
            end
        end
        if #cur_zones > 0 then
            logged_done = {}
            runSuppressPass(cur_zones, false)
        end
    end
end

-- Confirmed working UE4SS API for class name (FindSpellHook v5.9).
local function get_cls(actor_param)
    local ok, cls = pcall(function()
        return actor_param:get():GetClass():GetFName():ToString()
    end)
    return ok and tostring(cls) or "?"
end

local overlap_hooks_registered = false

-- --- NavTrace (TEMPORARY DIAGNOSTIC, not a navigation fix) --------------------
-- Design: investigations/smokehole-nav/01-logging-design/README.md, revision 4.
-- Rules: each UE call is in pcall (navTry). Each object gets an IsValid check.
-- No global FindAllOf on a component class. TArray reads use GetArrayNum.
-- No UE call inside the save-load grace of the Begone level probe.
-- A NAV line never holds a word of NAVTRACE_RESERVED: the hook parsers search
-- for these words anywhere in a line (design 3.4). navSafe() changes free text.
local NAVTRACE_RESERVED = {"BOOT", "RESTART", "MATCH", "ACTION", "PROBE", "[PKG_DUMP]",
    "SendSpellCast", "OnCamera", "COMP", "NEARBY_ACTOR", "PIA_FOUND"}

-- Site points {X=, Y=, Z=[, id=]}, UE world units, from settings.json: navtrace_fire,
-- navtrace_marker, navtrace_targets (far targets) and navtrace_fprint (N4 fingerprint
-- points). Where the Smoke Hole values come from: README.md.
local NAV_FIRE, NAV_MARKER = S.navtrace_fire, S.navtrace_marker
local NAV_TARGETS, NAV_FPRINT = S.navtrace_targets, S.navtrace_fprint
-- N5 grid: 50 UU step within navtrace_grid_radius UU of the fire, 200 points per tick.
local NAV_GRID_STEP, NAV_GRID_R, NAV_GRID_PER_TICK = 50, S.navtrace_grid_radius, 200
local NAV_GRID_EXTENT = {X = 25, Y = 25, Z = 1000}
local NAV_FPRINT_EXTENT = {X = 10, Y = 10, Z = 100}

-- Enum names from the UE4SS object dump (2026-03-18). Index = enum value.
local NAV_PROC = {[0] = "NONE", "TRAVEL", "WANDER", "ACTIVATE", "AQUIRE", "SLEEP", "EAT",
    "FOLLOW", "ESCORT", "ALARM", "COMBAT", "FLEE", "YIELD", "DIALOGUE", "WAIT",
    "TRAVEL_TARGET", "PURSUE", "GREET", "CREATE_FOLLOW", "OBSERVE_COMBAT",
    "OBSERVE_DIALOGUE", "GREET_DEAD", "WARN", "GET_UP", "MOUNT_HORSE", "DISMOUNT_HORSE",
    "DO_NOTHING", "CAST_SPELL", "AIM", "NOTIFY", "ACCOMPANY", "USE_ITEM_AT", "FEED",
    "WAIT_AMBUSH", "SURFACE", "WAIT_FOR_SPELL", "CHOOSE_CAST", "FLEE_NON_COMBAT",
    "REMOVE_WORN_ITEMS", "SEARCH", "CLEAR_MOUNT_POSITION", "SUMMON_DEFEND",
    "MOVEMENT_BLOCKED_WAIT", "UNEQUIP_ARMOR", "TAKE_BACK_ITEM", "DONE"}
local NAV_PTYPE = {[0] = "NONE", "EXPLORE_TRAVEL", "EXPLORE_WANDER", "EXPLORE_ACTIVATE",
    "EXPLORE_AQUIRE", "SLEEP", "EAT", "FOLLOW_WITH_ESCORT", "FOLLOW_WITHOUT_ESCORT",
    "ESCORT_ACTOR", "ESCORT_OBJECT", "DIALOGUE", "ALARM", "COMBAT", "ACTIVATE", "GREET",
    "OBSERVE_COMBAT", "OBSERVE_DIALOGUE", "TALK_TO_DEAD", "COMBAT_NOT_IN_HIGH", "FLEE",
    "TRESPASS", "GET_UP", "EXPLORE_NPC", "MOUNT_HORSE", "DISMOUNT_HORSE", "DO_NOTHING",
    "EXPLORE_AQUIRE_GENERIC", "CAST_TARGET_SPELL", "CAST_TOUCH_SPELL", "ACCOMPANY",
    "USEITEMAT", "FEED", "AMBUSH", "SURFACE", "CASTING", "FLEE_NON_COMBAT", "SEARCH",
    "CLEAR_MOUNT_POSITION", "SUMMON_CREATURE_DEFEND", "MOVEMENT_BLOCKED"}
local NAV_MS    = {[0] = "Idle", "Waiting", "Paused", "Moving"}
local NAV_RTGEN = {[0] = "Static", "DynamicModifiersOnly", "Dynamic", "LegacyGeneration"}

-- NavTrace state. npcs: key -> tracked NPC. errs: one NAV ERR per label per RESTART.
local NT = {on = false, gen = 0, t = 0, marks = 0, busy = false, busySince = 0,
    castAt = 0,   -- os.time() at the start of a running cast hook, 0 = no cast hook runs
    npcs = {}, order = {}, pkgSeen = {}, errs = {}, seenRestart = 0, due = {},
    grid = nil, gridNext = 1, routeQ = {}, navBuild = nil, date = nil, chunkSig = nil}
local NAV_LIB, NAV_CHAR = nil, nil
local NAV_CELL_PAT = string.rep("[%u%d]", 25)

local function navSafe(s)
    s = tostring(s == nil and "-" or s):gsub("%s+", "_")
    for _, w in ipairs(NAVTRACE_RESERVED) do
        local i = 1
        while true do
            local a, b = s:find(w, i, true)
            if not a then break end
            s = s:sub(1, a - 1) .. w:lower() .. s:sub(b + 1)
            i = a + #w
        end
    end
    return s ~= "" and s or "-"
end
local function navLog(line) log(line) end
local function navConsole(line) log(line); print("[Begone] " .. line .. "\n") end
local function navErr(label, msg)
    if NT.errs[label] then return end
    NT.errs[label] = true
    navConsole(string.format("NAV ERR label=%s msg=%s", label, navSafe(msg)))
end
local function navTry(label, fn)
    local ok, r = pcall(fn)
    if not ok then navErr(label, r); return nil end
    return r
end
local function navV(v)
    if v == nil or v.X == nil then return "none" end
    return string.format("%.0f,%.0f,%.0f", v.X, v.Y, v.Z)
end
local function navVec(v) return {X = v.X, Y = v.Y, Z = v.Z} end
local function navDist(a, b)
    if not (a and b and a.X and b.X) then return -1 end
    return math.sqrt((a.X - b.X) ^ 2 + (a.Y - b.Y) ^ 2 + (a.Z - b.Z) ^ 2)
end
local function navEnum(tbl, v) local n = tonumber(v); return navSafe(n and tbl[n] or v) end
local function navValid(o) return o ~= nil and o.IsValid ~= nil and o:IsValid() end
local function navShort(o)
    local fn = o:GetFullName()
    return navSafe(fn:match("%.([^%.:]+)$") or fn)
end
local function navStr(s)   -- FString return value -> Lua string
    if type(s) == "string" then return s end
    if s ~= nil and s.ToString then return s:ToString() end
    return tostring(s)
end
-- Weak pointer (or object) to a VTESObjectRefComponent -> its hex FormID.
-- Own pcall: a failed weak pointer read (open check C4) must not stop the PKG line.
local function navRef(w)
    if w == nil then return "none" end
    local ok, r = pcall(function()
        local o = w
        local okg, g = pcall(function() return w:Get() end)
        if okg and g ~= nil then o = g end
        if not navValid(o) then return "none" end
        return navSafe(navStr(o:GetHexFormRefID()))
    end)
    if ok then return r end
    navErr("ref.read", r)
    return "err"
end
local function navLib()
    if not navValid(NAV_LIB) then
        NAV_LIB = StaticFindObject("/Script/NavigationSystem.Default__NavigationSystemV1")
    end
    return NAV_LIB
end
-- Path query through the class default object (open check C3). UNavigationPath:IsValid
-- has the same name as the UE4SS UObject IsValid, so valid = 2 or more points.
local function navPath(world, from, to, context)
    local p = navLib():FindPathToLocationSynchronously(world, navVec(from), navVec(to), context, nil)
    if not navValid(p) then return {valid = 0, partial = 0, len = -1, pts = {}} end
    local pts, n = {}, p.PathPoints:GetArrayNum()
    for i = 1, n do pts[i] = navVec(p.PathPoints[i]) end
    local len = p:GetPathLength()
    return {valid = (n >= 2 and len >= 0) and 1 or 0, partial = p:IsPartial() and 1 or 0,
            len = len, pts = pts}
end

-- N1, N7: nav system, nav data and steering settings. One line per kind.
local function navState(world)
    local sys = FindFirstOf("VAltarNavigationSystem")   -- NavProbe read it this way in the game
    if not navValid(sys) then navErr("navstate.sys", "no nav system"); return end
    local function b(v) return v and 1 or 0 end
    local main = sys.MainNavData
    navLog(string.format("NAV NAVSTATE t=%d kind=sys cls=%s main=%s opmode=%s gather=%s "
        .. "invokers=%d", NT.t, navSafe(sys:GetClass():GetFName():ToString()),
        navValid(main) and navShort(main) or "none", tostring(sys.OperationMode),
        tostring(sys.DataGatheringMode), b(sys.bGenerateNavigationOnlyAroundNavigationInvokers)))
    navTry("navstate.altar", function()
        navLog(string.format("NAV NAVSTATE t=%d kind=altar wp_override=%d wp_gather=%s "
            .. "filter_implicit=%d allow_dd=%d unlock_dd=%d", NT.t,
            b(sys.bOverrideRuntimeWorldPartitionDataGatheringMode),
            tostring(sys.RuntimeWorldPartitionDataGatheringMode),
            b(sys.bFilterImplicitGeometryDirtyAreas), b(sys.bAllowExplicitDoubleDressingDirtyAreas),
            b(sys.bOnlyUnlockNavGenerationForDoubleDressing)))
    end)
    local set = sys.NavDataSet
    for i = 1, set:GetArrayNum() do
        local d = set[i]
        if navValid(d) then
            navTry("navstate.data", function()
                navLog(string.format("NAV NAVSTATE t=%d kind=nav name=%s rtgen=%s rebuild=%d "
                    .. "agent_r=%.0f agent_h=%.0f step=%.0f cell=%.0f tile=%.0f nodes=%.0f",
                    NT.t, navShort(d), navEnum(NAV_RTGEN, d.RuntimeGeneration), b(d.bRebuildAtRuntime),
                    d.AgentRadius, d.AgentHeight, d.AgentMaxStepHeight, d.CellSize, d.TileSizeUU,
                    d.DefaultMaxSearchNodes))
            end)
        end
    end
    navTry("navstate.steer", function()
        local s = FindFirstOf("SteeringBehavior_ReturnToNavmesh")
        if not navValid(s) then return end
        local nd = s.NavigationData
        navLog(string.format("NAV NAVSTATE t=%d kind=steer nav=%s max=%.0f tol=%.0f", NT.t,
            navValid(nd) and navShort(nd) or "none", s.MaxDistanceToReturnToNavmesh,
            s.NavMeshDistanceTolerance))
    end)
end

-- N3: loaded chunk actors (the FindAllOf alternative of the design: an actor class).
local function navChunks(force)
    local all = FindAllOf("NavigationDataChunkActor") or {}
    local rows, names = {}, {}
    for _, c in ipairs(all) do
        if navValid(c) then
            local fn = c:GetFullName()
            local cell = fn:match("_Generated_/(" .. NAV_CELL_PAT .. ")") or fn:match(NAV_CELL_PAT) or "unknown"
            local bx = c.DataChunkActorBounds
            rows[#rows + 1] = string.format("NAV CHUNK name=%s cell=%s bounds=%.0f,%.0f,%.0f,%.0f chunks=%d",
                navShort(c), navSafe(cell), bx.Min.X, bx.Min.Y, bx.Max.X, bx.Max.Y, c.NavDataChunks:GetArrayNum())
            names[#names + 1] = cell
        end
    end
    table.sort(names)
    local sig = table.concat(names, ",")
    if force or sig ~= NT.chunkSig then
        NT.chunkSig = sig
        for _, r in ipairs(rows) do navLog(r) end
    end
end

-- N8: game date (no hour field exists in the dump).
local function navDate(force)
    local sys = FindFirstOf("VAltarGameDateTimeSystem")
    if not navValid(sys) then return end
    local d = sys:GetOblivionDateInfo()
    local line = string.format("NAV DATE day=%d month=%d year=%d days_passed=%d",
        d.Day, d.Month, d.Year, d.GameDayPassed)
    if force or line ~= NT.date then NT.date = line; navLog(line) end
end

-- N9 (v1.6): game hour 0-24 from the atmosphere system. RAX equipwatch confirmed the unit
-- in the game (2026-11-18: 1.2 in the midnight Sleep, 12.0 at the noon wake-up).
-- Written at each session start and each census, so a wait shows as a jump between lines.
local function navClock()
    local atm = FindFirstOf("ATMSubsystem")
    if not navValid(atm) then return end
    local sys = FindFirstOf("VAltarGameDateTimeSystem")
    local dp = navValid(sys) and sys:GetOblivionGameDayPassed() or -1
    navLog(string.format("NAV CLOCK t=%d hour=%.2f days_passed=%d", NT.t, atm:GetTime(), dp))
end

-- N4: fingerprint points.
local function navFprint(world)
    if not NAVTRACE_LIVE_QUERIES then return end
    for _, p in ipairs(NAV_FPRINT) do
        navTry("fprint", function()
            local out = {}
            local hit = navLib():K2_ProjectPointToNavigation(world, navVec(p), out, nil, nil, NAV_FPRINT_EXTENT)
            navLog(string.format("NAV FPRINT id=%s hit=%d proj=%s d=%.0f", p.id, hit and 1 or 0,
                hit and navV(out) or "none", hit and navDist(p, out) or -1))
        end)
    end
end

-- N5: grid points, built at each NAV START, a slice per tick.
local function navGridBuild()
    if not NAVTRACE_LIVE_QUERIES then return end
    local g, n = {}, math.floor(NAV_GRID_R / NAV_GRID_STEP)
    for ix = -n, n do
        for iy = -n, n do
            local dx, dy = ix * NAV_GRID_STEP, iy * NAV_GRID_STEP
            if dx * dx + dy * dy <= NAV_GRID_R * NAV_GRID_R then
                g[#g + 1] = {X = NAV_FIRE.X + dx, Y = NAV_FIRE.Y + dy, Z = NAV_FIRE.Z}
            end
        end
    end
    NT.grid, NT.gridNext = g, 1
end
local function navGridSlice(world)
    if not NT.grid then return end
    local grid, first = NT.grid, NT.gridNext
    local last = math.min(first + NAV_GRID_PER_TICK - 1, #grid)
    NT.gridNext = last + 1   -- move on first: a failed query costs one slice, not every tick
    if NT.gridNext > #grid then NT.grid = nil end
    for i = first, last do
        local q, out = grid[i], {}
        local hit = navLib():K2_ProjectPointToNavigation(world, q, out, nil, nil, NAV_GRID_EXTENT)
        navLog(string.format("NAV GRID i=%d q=%.0f,%.0f hit=%d proj=%s", i, q.X, q.Y,
            hit and 1 or 0, hit and navV(out) or "none"))
    end
end

-- N6: routes from the fire and the marker to each far target, one query per tick.
local function navRouteQueue()
    if not NAVTRACE_LIVE_QUERIES then return end
    NT.routeQ = {}
    for _, from in ipairs({{"fire", NAV_FIRE}, {"marker", NAV_MARKER}}) do
        for _, tg in ipairs(NAV_TARGETS) do NT.routeQ[#NT.routeQ + 1] = {from[1], from[2], tg} end
    end
end
local function navRouteStep(world)
    local job = table.remove(NT.routeQ, 1)
    if not job then return end
    local r = navPath(world, job[2], job[3], nil)
    local pts = {}
    for i, p in ipairs(r.pts) do pts[i] = navV(p) end
    navLog(string.format("NAV ROUTE from=%s to=%s valid=%d partial=%d len=%.0f end_gap=%.0f pts=%s",
        job[1], job[3].id, r.valid, r.partial, r.len, navDist(r.pts[#r.pts], job[3]),
        #pts > 0 and table.concat(pts, ";") or "none"))
end

-- P2-P11 for one tracked NPC. ctrl = the NPC's VPairedPawnAIController.
-- Hits (v1.5, SERAN-PROBE-T1). A TEMPORARY DIAGNOSTIC, not a navigation fix. Physics line
-- traces at an NPC stall and at each player cast. Each NAV HIT line names the collision that
-- the ray meets: actor (its package shows the level), component, mesh, point and normal.
-- FindHooks v3.3 [H1]-[H8] checks each UE call first. Design:
-- investigations/seran-cliff-probe/README.md. stall = Moving with less than 30 uu of motion
-- for 4 ticks (again after 14 ticks, 2 times at most). At most 1 stall per tick.
local NAV_MOVEMODE = {[0] = "None", "Walking", "NavWalking", "Falling", "Swimming", "Flying", "Custom"}
local NAV_HITS = {color = {R = 0, G = 0, B = 0, A = 0}, down = 1000, lift = 60, moveSq = 900,
    first = 4, again = 14, max = 2}
local NAV_KSL, NAV_SMC = nil, nil
local function navKsl()
    if not navValid(NAV_KSL) then NAV_KSL = StaticFindObject("/Script/Engine.Default__KismetSystemLibrary") end
    return NAV_KSL
end
-- Object path without the class word. The package part shows the level, data layer or HLOD.
local function navPathOf(o)
    if not navValid(o) then return "none" end
    local fn = o:GetFullName()
    return navSafe(fn:match("^%S+%s+(.+)$") or fn)
end
local function navHitStr(h)
    if not (h and h.bBlockingHit) then return "hit=0" end
    local n = h.ImpactNormal
    local comp, act, pm = h.Component:Get(), h.HitObjectHandle.Actor:Get(), h.PhysMaterial:Get()
    local mesh = "-"
    if navValid(comp) then
        if not navValid(NAV_SMC) then NAV_SMC = StaticFindObject("/Script/Engine.StaticMeshComponent") end
        if navValid(NAV_SMC) and comp:IsA(NAV_SMC) then mesh = navPathOf(comp.StaticMesh) end
    end
    return string.format("hit=1 at=%s n=%.2f,%.2f,%.2f slope=%.0f d=%.0f pen=%d item=%d face=%d pm=%s "
        .. "cls=%s comp=%s act=%s mesh=%s", navV(h.ImpactPoint), n.X, n.Y, n.Z,
        math.deg(math.acos(math.max(-1, math.min(1, n.Z)))), h.Distance, h.bStartPenetrating and 1 or 0,
        h.Item, h.FaceIndex, navValid(pm) and navShort(pm) or "none",
        navValid(comp) and navSafe(comp:GetClass():GetFName():ToString()) or "none",
        navValid(comp) and navShort(comp) or "none", navPathOf(act), mesh)
end
-- Point at len along yaw and elevation (degrees) from c, lifted by dz.
local function navAt(c, yaw, elev, len, dz)
    local y, e = math.rad(yaw), math.rad(elev)
    return {X = c.X + len * math.cos(e) * math.cos(y), Y = c.Y + len * math.cos(e) * math.sin(y),
            Z = c.Z + (dz or 0) + len * math.sin(e)}
end
-- One ray, two queries. q=pawn: the capsule's collision profile with simple collision (what
-- stops the pawn). q=vis: the Visibility channel with complex collision (near the drawn shape).
-- ctx is the pawn, and bIgnoreSelf=true keeps its own capsule out of the result.
local function navRay(ctx, prof, head, name, from, to)
    for _, q in ipairs({"pawn", "vis"}) do
        if q == "vis" or prof ~= nil then
            navTry("hits.trace", function()
                local out, hit = {}, false
                if q == "pawn" then
                    hit = navKsl():LineTraceSingleByProfile(ctx, from, to, prof, false, {}, 0, out, true,
                        NAV_HITS.color, NAV_HITS.color, 0.0)
                else
                    hit = navKsl():LineTraceSingle(ctx, from, to, 0, true, {}, 0, out, true,
                        NAV_HITS.color, NAV_HITS.color, 0.0)
                end
                navLog(string.format("NAV HIT %s ray=%s q=%s from=%s to=%s %s", head, name, q, navV(from),
                    navV(to), hit and navHitStr(out) or "hit=0"))
            end)
        end
    end
end
-- Capsule, movement mode and the floor under the pawn. Gives the collision profile name.
local function navFloor(head, pawn)
    local cap, cmc = pawn.CapsuleComponent, pawn.CharacterMovement
    local prof = cap:GetCollisionProfileName()
    local f = cmc.CurrentFloor
    navLog(string.format("NAV FLOOR %s prof=%s half=%.0f rad=%.0f mode=%s walk_deg=%.1f step=%.0f walk=%d "
        .. "fdist=%.1f %s", head, navSafe(navStr(prof)), cap:GetScaledCapsuleHalfHeight(),
        cap:GetScaledCapsuleRadius(), navEnum(NAV_MOVEMODE, cmc.MovementMode), cmc.WalkableFloorAngle,
        cmc.MaxStepHeight, f.bWalkableFloor and 1 or 0, f.FloorDist, navHitStr(f.HitResult)))
    return prof
end
-- At a stall: the segment to the next path point, level rays toward it at 3 heights, a ray down.
local function navHitsStall(n, t)
    local a, c, imm = n.actor, {X = n.cx, Y = n.cy, Z = n.cz}, n.imm
    local head = string.format("t=%d key=%s why=stall n=%d", t, n.key, n.sn)
    local prof = navTry("hits.floor", function() return navFloor(head, a) end)
    local yaw, src = nil, "imm"
    if imm and (imm.X - c.X) ^ 2 + (imm.Y - c.Y) ^ 2 >= 900 then
        yaw = math.deg(math.atan(imm.Y - c.Y, imm.X - c.X))
    else
        yaw, src = navTry("hits.yaw", function() return a:K2_GetActorRotation().Yaw end), "facing"
    end
    if not yaw then return end
    navLog(string.format("NAV STALL %s p=%s imm=%s dir=%.0f dir_from=%s still_ticks=%d", head, navV(c),
        navV(imm), yaw, src, t - n.st))
    local L, z = NAVTRACE_HITS_LEN, NAV_HITS.lift
    if imm then navRay(a, prof, head, "next", c, imm) end
    navRay(a, prof, head, "fwdlo", {X = c.X, Y = c.Y, Z = c.Z - z}, navAt(c, yaw, 0, L, -z))
    navRay(a, prof, head, "fwd", c, navAt(c, yaw, 0, L))
    navRay(a, prof, head, "fwdhi", {X = c.X, Y = c.Y, Z = c.Z + z}, navAt(c, yaw, 0, L, z))
    navRay(a, prof, head, "down", c, {X = c.X, Y = c.Y, Z = c.Z - NAV_HITS.down})
end
-- At a player cast: a level fan (azimuth), a rising fan (elevation) along the view, a ray down.
local function navHitsCast(f, t)
    local pc = UEHelpers.GetPlayerController()
    local p = navValid(pc) and pc:K2_GetPawn() or nil
    if not navValid(p) then navErr("hits.pawn", "no player pawn"); return end
    local c = {X = f.pos[1], Y = f.pos[2], Z = f.pos[3]}
    local head = string.format("t=%d key=player why=cast mark=%d", t, f.mark)
    local prof = navTry("hits.floor", function() return navFloor(head, p) end)
    navLog(string.format("NAV FAN %s p=%s dir=%.0f", head, navV(c), f.yaw))
    local L = NAVTRACE_HITS_LEN
    for _, az in ipairs({-40, -20, 0, 20, 40}) do navRay(p, prof, head, "az" .. az, c, navAt(c, f.yaw + az, 0, L)) end
    for _, el in ipairs({-20, 15, 30, 45, 60, 75}) do navRay(p, prof, head, "el" .. el, c, navAt(c, f.yaw, el, 2 * L)) end
    navRay(p, prof, head, "down", c, {X = c.X, Y = c.Y, Z = c.Z - NAV_HITS.down})
end

local function navNpcAi(n, ctrl, world, t, idx)
    local key = n.key
    -- P2-P4: package (open check C4: struct field and weak pointer reads)
    local pkg = navTry("pkg.read", function()
        local p = ctrl.CurrentPackage
        local fid = string.format("%08X", p.PackageFormID % 4294967296)
        if fid ~= "00000000" and not NT.pkgSeen[key .. fid] then
            NT.pkgSeen[key .. fid] = true
            navLog(string.format("NAV PKG key=%s pkg=%s ptype=%s radius=%.0f run=%d loc_ref=%s loc=%s "
                .. "tgt_ref=%s tgt=%s", key, fid, navEnum(NAV_PTYPE, p.PackageType), p.Radius,
                p.bAlwaysRun and 1 or 0, navRef(p.LocationRefComponent), navV(p.LocationPosition),
                navRef(p.TargetRefComponent), navV(p.TargetPosition)))
        end
        return {fid = fid, loc = navVec(p.LocationPosition), tgt = navVec(p.TargetPosition)}
    end)
    if pkg then n.pkgLoc, n.pkgTgt = pkg.loc, pkg.tgt end
    -- P5, P6: procedure and live target (each read alone, so one failure keeps the rest)
    local proc = navTry("ai.proc", function() return navEnum(NAV_PROC, ctrl.CurrentProcedureType) end) or "?"
    local execObj, execCls = nil, nil
    local exec = navTry("ai.exec", function()
        local e = ctrl.CurrentProcedureExecution
        if not navValid(e) then return "none" end
        execObj, execCls = e, e:GetClass():GetFName():ToString()
        return navSafe(execCls)
    end) or "?"
    -- acc (v1.4, folder 17 section 6): GetAcceptanceRadius of the TRAVEL object. Wander keeps
    -- it in InternalTravelProcedure. -1 = no TRAVEL object, -2 = error, off = switch false.
    local acc = "off"
    if NAVTRACE_ACC_RADIUS then
        acc = navTry("ai.acc", function()
            local tr = (execCls == "VAIProcedureExecution_TRAVEL" and execObj)
                or (execCls == "VAIProcedureExecution_Wander" and execObj.InternalTravelProcedure) or nil
            if not navValid(tr) then return "-1" end
            return string.format("%.1f", tr:GetAcceptanceRadius())
        end) or "-2"
    end
    local ovr = navTry("ai.ovr", function() return navValid(ctrl.CurrentPackageExecutionOverride) and 1 or 0 end) or -1
    local dyn = navTry("ai.dyn", function() return navRef(ctrl.DynamicTargetRefComponent) end) or "?"
    local mtgt = navTry("ai.mtgt", function()
        local m = ctrl.MovementActorTarget
        return navValid(m) and navShort(m) or "none"
    end) or "?"
    local gloc = navTry("ai.gloc", function() return navRef(ctrl.GenericLocationRefComponent) end) or "?"
    local ai = string.format("key=%s proc=%s pkg=%s exec=%s ovr=%d dyn=%s mtgt=%s gloc=%s acc=%s", key,
        proc, pkg and pkg.fid or "?", exec, ovr, dyn, mtgt, gloc, acc)
    if ai ~= n.ai or t % 60 == 0 then n.ai = ai; navLog(string.format("NAV AI t=%d %s", t, ai)) end
    -- P7-P9: path follower
    navTry("path.read", function()
        local ms = navEnum(NAV_MS, ctrl:GetMoveStatus())
        local partial = ctrl:HasPartialPath() and 1 or 0
        local imm = ctrl:GetImmediateMoveDestination()
        local pfc = ctrl.AltarPathFollowingComponent
        if not navValid(pfc) then pfc = ctrl:GetPathFollowingComponent() end
        local dest = navValid(pfc) and pfc:GetPathDestination() or nil
        n.dest = dest and navVec(dest) or nil
        n.ms, n.imm = ms, imm and imm.X and navVec(imm) or nil   -- for the stall hits (v1.5)
        local sig = ms .. partial
        -- O1 (v1.4): print also when dest moves more than 50 uu from the last printed dest.
        -- Then a new goal inside one Moving stretch shows.
        local moved = (n.dest == nil) ~= (n.pathDest == nil)
            or (n.dest ~= nil and navDist(n.dest, n.pathDest) > 50)
        if sig ~= n.path or moved or t % 60 == 0 then
            n.path, n.pathDest = sig, n.dest
            -- p = NPC position of this tick. d2 = 2D distance NPC to dest, -1 with no goal.
            local g = n.dest
            local d2 = (g and n.cx and (g.X ~= 0 or g.Y ~= 0 or g.Z ~= 0))
                and math.sqrt((g.X - n.cx) ^ 2 + (g.Y - n.cy) ^ 2) or -1
            navLog(string.format("NAV PATH t=%d key=%s ms=%s partial=%d imm=%s dest=%s p=%s d2=%.0f", t,
                key, ms, partial, navV(imm), navV(dest),
                n.cx and string.format("%.0f,%.0f,%.0f", n.cx, n.cy, n.cz) or "none", d2))
        end
    end)
    -- Hits (v1.5): traces at a stall in the ring. n.sp and n.st come from navNpc.
    if NAVTRACE_HITS and n.inRing and n.ms == "Moving" and n.st and n.sn < NAV_HITS.max and NT.hitBudget > 0
            and t - n.st >= (n.sn == 0 and NAV_HITS.first or NAV_HITS.again) then
        NT.hitBudget, n.sn = NT.hitBudget - 1, n.sn + 1
        navTry("hits.stall", function() navHitsStall(n, t) end)
    end
    -- P10, P11: live path and navmesh raycast, each NPC every 4 ticks, goals in turn
    if not NAVTRACE_LIVE_QUERIES or (t + idx) % 4 ~= 0 or not n.lp then return end
    local goals = {}
    for _, g in ipairs({{"dest", n.dest}, {"pkgloc", n.pkgLoc}, {"pkgtgt", n.pkgTgt}}) do
        local v = g[2]
        if v and v.X and (v.X ~= 0 or v.Y ~= 0 or v.Z ~= 0) then goals[#goals + 1] = g end
    end
    if #goals == 0 then return end
    n.goal = (n.goal or 0) % #goals + 1
    local gname, goal = goals[n.goal][1], goals[n.goal][2]
    local from = {X = n.lp[1], Y = n.lp[2], Z = n.lp[3]}
    navTry("qpath", function()
        local r = navPath(world, from, goal, ctrl)
        navLog(string.format("NAV QPATH t=%d key=%s goal=%s valid=%d partial=%d len=%.0f npts=%d end=%s end_gap=%.0f",
            t, key, gname, r.valid, r.partial, r.len, #r.pts, navV(r.pts[#r.pts]), navDist(r.pts[#r.pts], goal)))
    end)
    navTry("ray", function()
        local out = {}
        local hit = navLib():NavigationRaycast(world, from, navVec(goal), out, nil, ctrl)
        navLog(string.format("NAV RAY t=%d key=%s to=%s hit=%d at=%s d=%.0f", t, key, gname,
            hit and 1 or 0, hit and navV(out) or "none", hit and navDist(from, out) or -1))
    end)
end

-- P1, P12 and the ring test for one tracked NPC, then its AI reads.
local function navNpc(n, world, t, idx)
    local a = n.actor
    if a == nil then return end
    if not a:IsValid() then
        n.actor = nil
        if n.present then
            n.present = false
            navLog(string.format("NAV GONE t=%d key=%s last=%s", t, n.key,
                n.lp and string.format("%.0f,%.0f,%.0f", n.lp[1], n.lp[2], n.lp[3]) or "none"))
        end
        return
    end
    local l = a:K2_GetActorLocation()
    n.cx, n.cy, n.cz = l.X, l.Y, l.Z   -- position of this tick, for p= and d2= on NAV PATH (v1.4)
    -- Stall anchor (v1.5): reset when the NPC moved more than 30 uu from it.
    if not n.sp or (l.X - n.sp.X) ^ 2 + (l.Y - n.sp.Y) ^ 2 + (l.Z - n.sp.Z) ^ 2 > NAV_HITS.moveSq then
        n.sp, n.st, n.sn = navVec(l), t, 0
    end
    local moved = not n.lp or (l.X - n.lp[1]) ^ 2 + (l.Y - n.lp[2]) ^ 2 + (l.Z - n.lp[3]) ^ 2 >= 25
    if moved or t % 10 == 0 then
        n.lp = {l.X, l.Y, l.Z}
        -- ref= (v1.3): the run-time reference for the console (getpos) at each log moment.
        -- The census writes it only on entry to the camp ring.
        navLog(string.format("NAV POS t=%d key=%s p=%s ref=%s", t, n.key, navV(l), n.ref or "none"))
    end
    local inRing = (l.X - NAVTRACE_CAMP_X) ^ 2 + (l.Y - NAVTRACE_CAMP_Y) ^ 2 < NAVTRACE_CENSUS_R ^ 2
    if inRing and not n.inRing then
        navLog(string.format("NAV CENSUS t=%d key=%s ref=%s cls=%s p=%s", t, n.key, n.ref, n.cls, navV(l)))
    end
    n.inRing = inRing
    local ctrl = navTry("ai.ctrl", function() return a.Controller end)
    if navValid(ctrl) then navNpcAi(n, ctrl, world, t, idx) end
end

-- R3, R5, P12: census of the characters in the ring, player not included. A tracked
-- NPC stays tracked at any distance (sticky). force: after a START or a RESTART.
local function navCensus(t, force)
    if not navValid(NAV_CHAR) then NAV_CHAR = StaticFindObject("/Script/Engine.Character") end
    local seen = {}
    for _, a in ipairs(FindAllOf("Actor") or {}) do
      navTry("census.actor", function()   -- one bad actor must not stop the census
        if navValid(a) and (not navValid(NAV_CHAR) or a:IsA(NAV_CHAR)) then
            local key = navShort(a)
            -- Not the player, and not BP_InventoryPlayer_C (the inventory preview copy of
            -- the player, about 8000 UU under the camp: census noise in SMHC-T3).
            if not key:find("BP_OblivionPlayerCharacter_C", 1, true)
                    and not key:find("BP_InventoryPlayer", 1, true) then
                local l = a:K2_GetActorLocation()
                local inRing = (l.X - NAVTRACE_CAMP_X) ^ 2 + (l.Y - NAVTRACE_CAMP_Y) ^ 2 < NAVTRACE_CENSUS_R ^ 2
                local n = NT.npcs[key]
                if not n and inRing then
                    n = {key = key, present = true, ref = "none",
                         cls = navSafe(a:GetClass():GetFName():ToString())}
                    n.ref = navTry("census.ref", function() return navRef(a.TESRefComponent) end) or "none"
                    NT.npcs[key] = n
                    NT.order[#NT.order + 1] = key
                end
                if n then
                    seen[key] = true
                    n.actor = a
                    if not n.present then
                        n.present = true
                        navLog(string.format("NAV BACK t=%d key=%s p=%s", t, key, navV(l)))
                    end
                    if inRing then
                        navLog(string.format("NAV CENSUS t=%d key=%s ref=%s cls=%s p=%s", t, key, n.ref, n.cls, navV(l)))
                    end
                    n.inRing = inRing
                end
            end
        end
      end)
    end
    if force then   -- after a restart the old pointers are gone: report each NPC not found
        for _, key in ipairs(NT.order) do
            local n = NT.npcs[key]
            if not seen[key] and n.present then
                n.present, n.actor = false, nil
                navLog(string.format("NAV GONE t=%d key=%s last=%s", t, key,
                    n.lp and string.format("%.0f,%.0f,%.0f", n.lp[1], n.lp[2], n.lp[3]) or "none"))
            end
        end
    end
end

local function navPlayerAtCamp()
    local pc = UEHelpers.GetPlayerController()
    local p = navValid(pc) and pc:K2_GetPawn() or nil
    if not navValid(p) then return false end
    local l = p:K2_GetActorLocation()
    return (l.X - NAVTRACE_CAMP_X) ^ 2 + (l.Y - NAVTRACE_CAMP_Y) ^ 2 < NAVTRACE_CENSUS_R ^ 2
end

-- One NavTrace tick, in the game thread.
local function navTick(gen)
    if gen ~= NT.gen or not NT.on then return end
    -- Freeze guard: no tick work while a cast hook runs (a stale flag ends after 10 s).
    if NT.castAt ~= 0 and os.time() - NT.castAt < 10 then return end
    if restartSeq ~= NT.seenRestart then   -- a RESTART: the actor pointers can be freed
        NT.seenRestart = restartSeq
        for _, n in pairs(NT.npcs) do n.actor = nil end
        NT.due.session, NT.due.census, NT.due.routeIfCamp = true, true, true
    end
    -- Save-load grace of the Begone level probe (and 1 s after a cell change): no UE call.
    if os.time() - lastRestartTime < math.max(lastRestartGrace, 1) then NT.t = NT.t + 1; return end
    -- World context object of the nav calls: the player controller, as in NavProbe
    -- (validated in the game, docs/phase9-exterior-navmesh.md, AWNAV-T1 try 2).
    local world = UEHelpers.GetPlayerController()
    if not navValid(world) then NT.t = NT.t + 1; return end
    local t, due = NT.t, NT.due
    if due.session then
        due.session = false
        navTry("date", function() navDate(true) end)
        navTry("clock", navClock)
        navTry("navstate", function() navState(world) end)
        navTry("chunk", function() navChunks(true) end)
        navTry("fprint.pass", function() navFprint(world) end)
    end
    if due.grid then due.grid = false; navGridBuild() end
    if due.route then due.route = false; navRouteQueue() end
    if due.routeIfCamp then
        due.routeIfCamp = false
        if navTry("route.camp", navPlayerAtCamp) then navRouteQueue() end
    end
    if due.census or t % NAVTRACE_CENSUS_EVERY == 0 then
        navTry("census", function() navCensus(t, due.census) end)
        due.census = false
        navTry("date", function() navDate(false) end)
        navTry("clock", navClock)
        navTry("chunk", function() navChunks(false) end)
    end
    navTry("navbuild", function()
        local b = navLib():IsNavigationBeingBuilt(world) and 1 or 0
        local lk = navLib():IsNavigationBeingBuiltOrLocked(world) and 1 or 0
        local sig = b .. "," .. lk
        if sig ~= NT.navBuild then
            if NT.navBuild then due.fprint = true end
            NT.navBuild = sig
            navLog(string.format("NAV NAVBUILD t=%d building=%d locked=%d", t, b, lk))
        end
    end)
    NT.hitBudget = 1   -- hits (v1.5): at most 1 stall per tick
    if due.fan then   -- hits (v1.5): the fan of the last cast, one tick after the cast hook
        local f = due.fan
        due.fan = nil
        navTry("hits.cast", function() navHitsCast(f, t) end)
    end
    if t > 0 and t % 120 == 0 then navTry("navstate", function() navState(world) end) end
    if due.fprint or (t > 0 and t % 60 == 0) then
        due.fprint = false
        navTry("fprint.pass", function() navFprint(world) end)
    end
    for idx, key in ipairs(NT.order) do
        navTry("npc", function() navNpc(NT.npcs[key], world, t, idx) end)
    end
    navTry("grid", function() navGridSlice(world) end)
    navTry("route", function() navRouteStep(world) end)
    NT.t = t + 1
end

local function navStop(reason)
    if not NT.on then return end   -- F7 while NavTrace is off does nothing (D6)
    NT.on, navtrace_recording = false, false
    if NT.handle and CancelDelayedAction then pcall(CancelDelayedAction, NT.handle) end
    NT.handle = nil
    navConsole(string.format("NAV STOP t=%d reason=%s", NT.t, reason))
end

local function navStart(reason)
    NT.on, NT.t, NT.gen = true, 0, NT.gen + 1
    -- O2 (v1.4): pkgSeen clears at each start, so each start writes NAV PKG again.
    NT.npcs, NT.order, NT.grid, NT.routeQ, NT.pkgSeen = {}, {}, nil, {}, {}
    NT.navBuild, NT.chunkSig, NT.date = nil, nil, nil
    NT.seenRestart = restartSeq
    NT.due = {session = true, census = true, grid = true, route = true}
    navConsole(string.format("NAV START t=0 reason=%s", reason))
    local gen = NT.gen
    -- Timer in the game thread (UE4SS LoopInGameThreadWithDelay), not LoopAsync: so NavTrace
    -- runs no Lua on the UE4SS async thread (second freeze, README section 9).
    navtrace_recording = true
    NT.handle = LoopInGameThreadWithDelay(NAVTRACE_PERIOD_MS, function()
        if gen ~= NT.gen or not NT.on then return end   -- navStop also cancels the handle
        local ok, err = pcall(navTick, gen)
        if not ok then navErr("tick", err) end
    end)
end

-- Sites (v1.7): the main site (navtrace_camp, navtrace_fire ...) and each navtrace_sites entry.
-- A cast picks the site whose camp point is nearest the player. A new site stops NavTrace, sets
-- the site values and starts NavTrace again. So one settings file serves several camps.
local NAV_SITES = {{name = "main", camp = {X = NAVTRACE_CAMP_X, Y = NAVTRACE_CAMP_Y}, fire = NAV_FIRE,
    marker = NAV_MARKER, targets = NAV_TARGETS, fprint = NAV_FPRINT, census = NAVTRACE_CENSUS_R}}
for _, s in ipairs(S.navtrace_sites) do
    NAV_SITES[#NAV_SITES + 1] = {name = s.name, camp = s.camp, fire = s.fire, marker = s.marker,
        targets = s.targets, fprint = {}, census = s.census or NAVTRACE_CENSUS_R}
end
local navSite = NAV_SITES[1]

local function navPickSite(pos)
    if pos and NAVTRACE_CAMP_X then
        local best, bd = navSite, nil
        for _, s in ipairs(NAV_SITES) do
            local d = (pos[1] - s.camp.X) ^ 2 + (pos[2] - s.camp.Y) ^ 2
            if not bd or d < bd then best, bd = s, d end
        end
        if best ~= navSite then
            navStop("site")
            navSite = best
            NAVTRACE_CAMP_X, NAVTRACE_CAMP_Y, NAVTRACE_CENSUS_R = best.camp.X, best.camp.Y, best.census
            NAV_FIRE, NAV_MARKER, NAV_TARGETS, NAV_FPRINT = best.fire, best.marker, best.targets, best.fprint
        end
    end
    if not NT.on then
        navStart("cast")
        navLog(string.format("NAV SITE name=%s camp=%.0f,%.0f census=%.0f targets=%d", navSite.name,
            NAVTRACE_CAMP_X, NAVTRACE_CAMP_Y, NAVTRACE_CENSUS_R, #NAV_TARGETS))
    end
end

-- Called at the end of the cast hook, after the Begone lines of the same cast.
-- It makes no UE call: it uses the position that the hook already read.
local function navOnCast(pos, yaw)
    navPickSite(pos)
    NT.marks = NT.marks + 1
    navLog(string.format("NAV MARK n=%d t=%d player=%s", NT.marks, NT.t,
        pos and string.format("%.0f,%.0f,%.0f", pos[1], pos[2], pos[3]) or "none"))
    -- Hits (v1.5): the next tick traces the fan from this position and view yaw.
    if NAVTRACE_HITS and pos and yaw then NT.due.fan = {pos = pos, yaw = yaw, mark = NT.marks} end
end

if NAVTRACE_ENABLED then RegisterKeyBind(Key.F7, function() navStop("key") end) end

-- --- Action hook: spell cast -------------------------------------------------
-- Fires on VPairedPawn:SendSpellCast for every pawn (player + NPCs).
-- Filtered to BP_OblivionPlayerCharacter_C only.
-- Logs: ACTION [spell]  pos=X=... Y=... Z=...  heading=NE(45°)
-- Heading conversion: UE5 yaw=0 -> East in TES4 coords (UE5 Y = -TES4 Y).
-- TES4 bearing = (yaw + 90) mod 360; 0=N 90=E 180=S 270=W.
local function yawToCompass(yaw)
    local bearing = (yaw + 90) % 360
    local dirs = {"N","NE","E","SE","S","SW","W","NW"}
    local idx = math.floor((bearing + 22.5) / 45) % 8
    return string.format("%s(%.0f°)", dirs[idx + 1], bearing)
end
if SEND_SPELL_CAST_ENABLED then
RegisterHook("/Script/Altar.VPairedPawn:SendSpellCast", function(self)
    -- Guard: VPairedPawn:SendSpellCast fires for ALL pawns (player + NPCs);
    -- a stale/dying pawn ptr faults in GetInternalIndex (native AV pcall can't catch).
    local obj = self:get()
    if not (obj and obj:IsValid()) then return end
    local ok_fn, fn = pcall(function() return obj:GetFullName() end)
    if not (ok_fn and fn and fn:find("BP_OblivionPlayerCharacter_C", 1, true)) then return end
    NT.castAt = os.time()   -- NavTrace freeze guard: the tick waits until this hook ends
    local pos_str = "pos=unknown"
    local nav_pos = nil   -- NavTrace uses this position, so it makes no UE call of its own
    local ok_loc, loc = pcall(function() return obj:K2_GetActorLocation() end)
    if ok_loc and loc then
        pos_str = string.format("X=%.1f Y=%.1f Z=%.1f", loc.X, loc.Y, loc.Z)
        nav_pos = {loc.X, loc.Y, loc.Z}
    end
    local heading_str = "heading=unknown"
    local ok_rot, rot = pcall(function() return obj:K2_GetActorRotation() end)
    if ok_rot and rot then heading_str = "heading=" .. yawToCompass(rot.Yaw) end
    local ok_ws, depth = pcall(function()
        local ws = FindFirstOf("WaterSubsystem")
        if ws and ws:IsValid() then return ws:GetCameraUnderwaterDepth() end
        return "no_ws"
    end)
    local depth_str = ok_ws and tostring(depth) or "ERR"
    -- Update is_underwater from depth (-1.0 = above water, >0 = submerged).
    -- Works in both interior and exterior; replaces WeatherControl as source of truth.
    if ok_ws and type(depth) == "number" then
        is_underwater = depth > 0
    end
    -- apparent_surface = Z + depth when submerged; tells us the effective hull ceiling.
    -- Should equal XCLW * 1.4162 (UE5 water surface) if all systems are in sync.
    local surf_str
    if ok_ws and type(depth) == "number" and depth > 0 and ok_loc and loc then
        surf_str = string.format("%.1f", loc.Z + depth)
    else
        surf_str = "--"
    end
    local overlaps = {}
    if in_WaterBodyLake then table.insert(overlaps, "WaterBodyLake") end
    if in_VWaterVolume  then table.insert(overlaps, "VWaterVolume") end
    log(string.format("ACTION [SendSpellCast]  %s  %s  underwater=%s  depth=%s  surf=%s  overlap=%s",
        pos_str, heading_str, tostring(is_underwater), depth_str, surf_str, #overlaps > 0 and table.concat(overlaps, ",") or "none"))
    -- T44 diagnostic A: log live water-actor presence + first WBL world location.
    -- Determines whether WaterBodyLake actor is instantiated at runtime in DCC.
    do
        local ok_w, wbl = pcall(function() return FindAllOf("WaterBodyLake") end)
        local ok_v, vwv = pcall(function() return FindAllOf("VWaterVolume") end)
        local wn = (ok_w and wbl) and #wbl or 0
        local vn = (ok_v and vwv) and #vwv or 0
        local wloc = "n/a"
        if wn > 0 and wbl[1] and wbl[1]:IsValid() then
            local ok_l, l = pcall(function() return wbl[1]:K2_GetActorLocation() end)
            if ok_l and l then wloc = string.format("X=%.1f Y=%.1f Z=%.1f", l.X, l.Y, l.Z) end
        end
        log(string.format("PROBE [water_actors]  WBL_count=%d  VWV_count=%d  WBL_loc=%s", wn, vn, wloc))
        -- T44 issue #3: apparent surface (≈Z=66) disagrees with WBC.Z (141.6).
        -- Log world Z of each WBL child component to find which one the depth
        -- query reads from. WMC, WBL_InfoMesh, Dilated_InfoMesh, LCC.
        for _, cc in ipairs({"WaterMeshComponent","WaterBodyInfoMeshComponent",
                             "DilatedWaterInfoMeshComponent","LakeCollisionComponent"}) do
            local ok_c, comps = pcall(function() return FindAllOf(cc) end)
            if ok_c and comps and comps[1] and comps[1]:IsValid() then
                local ok_l, cl = pcall(function() return comps[1]:K2_GetComponentLocation() end)
                if ok_l and cl then
                    log(string.format("  COMP [%s]  X=%.1f  Y=%.1f  Z=%.1f", cc, cl.X, cl.Y, cl.Z))
                end
            end
        end
        -- T46/T50: VWV actor location + root-component (brush) location.
        -- Going through vwv[1]:GetRootComponent() is safe (no global brush
        -- scan) — avoids the FindAllOf("BrushComponent") SEH window from
        -- crash_2026_04_26_15_06_36.dmp.  Logs both so we can see whether
        -- the brush has its own RelativeLocation offset from the actor.
        if vn > 0 and vwv and vwv[1] and vwv[1]:IsValid() then
            local ok_va, va = pcall(function() return vwv[1]:K2_GetActorLocation() end)
            if ok_va and va then
                log(string.format("  COMP [VWaterVolume_actor]  X=%.1f  Y=%.1f  Z=%.1f", va.X, va.Y, va.Z))
            end
            local ok_root, root = pcall(function() return vwv[1]:GetRootComponent() end)
            if ok_root and root and root:IsValid() then
                local ok_rl, rl = pcall(function() return root:K2_GetComponentLocation() end)
                if ok_rl and rl then
                    log(string.format("  COMP [VWV_root_world]    X=%.1f  Y=%.1f  Z=%.1f", rl.X, rl.Y, rl.Z))
                end
                local ok_cn, cn = pcall(function() return root:GetClass():GetFName():ToString() end)
                if ok_cn and cn then
                    log(string.format("  COMP [VWV_root_class]    %s", cn))
                end
            end
        end
    end
    -- T52 (REJECTED 2026-04-26 by user): WaterSubsystem + CharacterMovement
    -- swim-state probes.  Reason: any new Lua hook calls into UE5 from inside
    -- Begone must first be safely tested in the FindHooks mod (the harness
    -- specifically built for that purpose) before being added to Begone.  The
    -- T46 BrushComponent probe CTD'd via process_delayed_actions on a stale
    -- UObject pointer — we don't repeat that pattern.  Code preserved here as
    -- a record of what was tried; do NOT uncomment without first verifying
    -- IsLocationInWater / IsCharacterUnderwater / GetCharacterMovement /
    -- MovementMode access via FindHooks.
    --
    -- if ok_loc and loc then
    --     local ok_ws2, ws2 = pcall(function() return FindFirstOf("WaterSubsystem") end)
    --     if ok_ws2 and ws2 and ws2:IsValid() then
    --         local ok_isw, isw = pcall(function() return ws2:IsLocationInWater(loc) end)
    --         local ok_isuw, isuw = pcall(function() return ws2:IsCharacterUnderwater() end)
    --         log(string.format("  PROBE [WaterSub] IsLocationInWater=%s IsCharacterUnderwater=%s",
    --             ok_isw and tostring(isw) or "n/a",
    --             ok_isuw and tostring(isuw) or "n/a"))
    --     end
    -- end
    -- local ok_cm, cm = pcall(function() return self:get():GetCharacterMovement() end)
    -- if ok_cm and cm and cm:IsValid() then
    --     local ok_mm, mm = pcall(function() return cm.MovementMode end)
    --     local ok_isw2, isw2 = pcall(function() return cm:IsSwimming() end)
    --     log(string.format("  PROBE [PlayerMove] MovementMode=%s IsSwimming=%s",
    --         ok_mm and tostring(mm) or "n/a",
    --         ok_isw2 and tostring(isw2) or "n/a"))
    -- end
    -- NavTrace freeze guard: with the switch true, these dumps run only if NAVTRACE_CAST_DUMPS.
    if DUMP_NEARBY_ACTORS and (not NAVTRACE_ENABLED or NAVTRACE_CAST_DUMPS) and ok_loc and loc then
        local px, py, pz = loc.X, loc.Y, loc.Z
        local R = NEARBY_RADIUS
        -- BP_ class names present in L_UndertowCavern02 (FModel export).
        -- Also include base classes that may have plain (non-BP) instances.
        local dump_classes = {
            "BP_CNCorner01A_C","BP_CNCorner01B_C","BP_CNHall01A_C","BP_CNHall01B_C",
            "BP_CNRampLong01B_C",
            "BP_CRmCornerInExitN01A_C","BP_CRmCornerInExitN01B_C","BP_CRmCornerInExitN01C_C",
            "BP_CRmCornerInside01A_C","BP_CRmCornerInside01B_C",
            "BP_CRmCornerInside01C_C","BP_CRmCornerInside01D_C",
            "BP_CRmCornerInside02B_C","BP_CRmCornerInside02C_C","BP_CRmCornerInside02D_C",
            "BP_CRmExitNarrow01A_C","BP_CRmExitNarrow01C_C",
            "BP_CRmExitWide01B_C","BP_CRmExitWide01D_C",
            "BP_CRmWall01A_C","BP_CRmWall01C_C","BP_CRmWall02A_C",
            "BP_CRmWall02D_C","BP_CRmWall03C_C","BP_CRmWall04B_C",
            "BP_CRock01_C","BP_CRock02_C","BP_CRock03_C",
            "BP_CRock04_C","BP_CRock05_C","BP_CRock06_C",
            "BP_GodRay_C","BP_Root03_C","BP_Root04_C","BP_RootCluster01_C",
            "BP_Water_Decal_C","BP_ReferenceHolder_C",
            "StaticMeshActor","DecalActor",
        }
        -- Resolve the StaticMeshComponent UClass ONCE (not per actor).  nil-safe:
        -- if the lookup fails, smc_class stays nil and the component dump is skipped.
        -- v2 (2026-08-30): v1 used FindFirstOf("StaticMeshComponent"):GetClass() and
        -- silently produced ZERO COMP_SM lines in-game (smc_class resolved nil).
        -- StaticFindObject on the script path returns the UClass directly and does not
        -- depend on an instance existing.  FindFirstOf kept as fallback.  The resolution
        -- result is now LOGGED so a second silent failure is impossible to miss.
        local smc_class = nil
        if DUMP_ACTOR_COMPONENTS then
            local ok_a, ca = pcall(function()
                return StaticFindObject("/Script/Engine.StaticMeshComponent") end)
            if ok_a and ca then smc_class = ca end
            if not smc_class then
                local ok_b, cb = pcall(function()
                    local proto = FindFirstOf("StaticMeshComponent")
                    if proto and proto:IsValid() then return proto:GetClass() end
                    return nil
                end)
                if ok_b then smc_class = cb end
            end
            log(string.format("  PROBE [comp_dump] smc_class=%s",
                smc_class and "resolved" or "NIL (component dump disabled)"))
        end
        for _, cls in ipairs(dump_classes) do
            local ok2, all2 = pcall(function() return FindAllOf(cls) end)
            if ok2 and all2 then
                for _, a in ipairs(all2) do
                    if a and a:IsValid() then
                        local ok3, al = pcall(function() return a:K2_GetActorLocation() end)
                        if ok3 and al then
                            local dx, dy = al.X-px, al.Y-py
                            if (dx*dx+dy*dy) < R*R then
                                local ok4, fn = pcall(function() return a:GetFullName() end)
                                if ok4 and fn then
                                    local sname = fn:match("%.([^%.]+)$") or fn
                                    log(string.format("  NEARBY_ACTOR d=%4.0f z=%7.1f  %s  [%s]",
                                        math.sqrt(dx*dx+dy*dy), al.Z, sname, cls))
                                    -- Per-component transforms (see DUMP_ACTOR_COMPONENTS note).
                                    if DUMP_ACTOR_COMPONENTS and smc_class then
                                        -- v3 (2026-08-30): v2 resolved smc_class fine
                                        -- ("smc_class=resolved") yet still emitted ZERO
                                        -- COMP_SM lines.  Cause: GetComponentsByClass returns
                                        -- a UE4SS TArray *userdata*, and ipairs() on userdata
                                        -- iterates zero times SILENTLY.  Build a plain Lua
                                        -- list via GetArrayNum()+index, and for AStaticMeshActor
                                        -- also take its direct .StaticMeshComponent property
                                        -- (the actor we actually care about here).
                                        local clist = {}
                                        pcall(function()
                                            local direct = a.StaticMeshComponent
                                            if direct and direct:IsValid() then
                                                clist[#clist+1] = direct
                                            end
                                        end)
                                        local ok_cs, comps = pcall(function()
                                            return a:GetComponentsByClass(smc_class) end)
                                        local n_arr = 0
                                        if ok_cs and comps then
                                            pcall(function() n_arr = comps:GetArrayNum() end)
                                            if n_arr > 0 then
                                                for ci = 1, n_arr do
                                                    local ok_e, e = pcall(function() return comps[ci] end)
                                                    if ok_e and e then clist[#clist+1] = e end
                                                end
                                            else
                                                for _, e in ipairs(comps) do clist[#clist+1] = e end
                                            end
                                        end
                                        log(string.format("      COMP_ENUM %s arr_num=%d collected=%d",
                                            sname, n_arr, #clist))
                                        if #clist > 0 then
                                            for _, c in ipairs(clist) do
                                                if c and c:IsValid() then
                                                    local ok_cl, cl = pcall(function()
                                                        return c:K2_GetComponentLocation() end)
                                                    local ok_cn, cn = pcall(function()
                                                        return c:GetFName():ToString() end)
                                                    -- Mesh asset + collision mode: identifies WHAT the
                                                    -- component is (rock? blocker?) and whether it can
                                                    -- be the barrier.  CollisionEnabled 0=NoCollision,
                                                    -- 1=QueryOnly, 2=PhysicsOnly, 3=QueryAndPhysics.
                                                    local ok_ms, ms = pcall(function()
                                                        local sm = c.StaticMesh
                                                        if sm and sm:IsValid() then
                                                            return sm:GetFName():ToString()
                                                        end
                                                        return nil
                                                    end)
                                                    local ok_ce, ce = pcall(function()
                                                        return c.BodyInstance.CollisionEnabled end)
                                                    if ok_cl and cl then
                                                        local ex, ey = cl.X-px, cl.Y-py
                                                        log(string.format(
                                                            "      COMP_SM d=%4.0f  X=%8.1f Y=%8.1f Z=%8.1f  %s  mesh=%s coll=%s",
                                                            math.sqrt(ex*ex+ey*ey), cl.X, cl.Y, cl.Z,
                                                            ok_cn and cn or "?",
                                                            (ok_ms and ms) or "?",
                                                            ok_ce and tostring(ce) or "?"))
                                                    end
                                                end
                                            end
                                        end
                                    end
                                end
                            end
                        end
                    end
                end
            end
        end
        -- Camp probe (2026-11-08): log each actor within CAMP_RADIUS of the player, then the
        -- world position of each scene component.  It measures where the injected campfire
        -- flames, the light and the sleeping NPCs render.  Components come from
        -- GetComponentsByClass on each actor, never from a global FindAllOf on a component class.
        if DUMP_CAMP_ACTORS then
            local scn = nil
            pcall(function() scn = StaticFindObject("/Script/Engine.SceneComponent") end)
            local ok_all, all = pcall(function() return FindAllOf("Actor") end)
            log(string.format("  PROBE [camp] actors=%s scene_class=%s",
                (ok_all and all) and tostring(#all) or "n/a", scn and "resolved" or "NIL"))
            for _, a in ipairs((ok_all and all) or {}) do
                local ok_l, al = pcall(function() return a:K2_GetActorLocation() end)
                if ok_l and al and (al.X-px)^2 + (al.Y-py)^2 < CAMP_RADIUS^2 then
                    local ok_n, fn = pcall(function() return a:GetFullName() end)
                    local ok_r, ar = pcall(function() return a:K2_GetActorRotation() end)
                    log(string.format("  CAMP_ACTOR X=%9.1f Y=%9.1f Z=%8.1f yaw=%6.1f  %s",
                        al.X, al.Y, al.Z, (ok_r and ar) and ar.Yaw or 0, ok_n and fn or "?"))
                    local n, comps = 0, nil
                    if scn then
                        local ok_c, cs = pcall(function() return a:GetComponentsByClass(scn) end)
                        if ok_c and cs then comps = cs; pcall(function() n = cs:GetArrayNum() end) end
                    end
                    -- Campfire (2026-11-12): read the blueprint component variables by name, because
                    -- GetComponentsByClass returned 0 in the 2026-11-08 casts.
                    if ok_n and fn and fn:find("Campfire", 1, true) then
                        for _, cn in ipairs({"RootComponent", "Light", "1_PointLight", "NS_FireBrazier",
                                             "Niagara_System_Component", "StaticMesh_Component"}) do
                            pcall(function()
                                local c = a[cn]
                                local cl = c:K2_GetComponentLocation()
                                local extra = ""
                                if cn == "1_PointLight" then
                                    extra = string.format("  I=%.0f AR=%.0f SR=%.0f vis=%s",
                                        c.Intensity, c.AttenuationRadius, c.SourceRadius, tostring(c:IsVisible()))
                                end
                                log(string.format("      CAMP_FIRE X=%9.1f Y=%9.1f Z=%8.1f  %s%s",
                                    cl.X, cl.Y, cl.Z, cn, extra))
                            end)
                        end
                    end
                    for ci = 1, n do
                        pcall(function()
                            local c = comps[ci]
                            local cl = c:K2_GetComponentLocation()
                            log(string.format("      CAMP_COMP X=%9.1f Y=%9.1f Z=%8.1f  %s [%s]",
                                cl.X, cl.Y, cl.Z, c:GetFName():ToString(),
                                c:GetClass():GetFName():ToString()))
                        end)
                    end
                end
            end
        end
        -- ProceduralInstanceActor: actor pivot is at world origin; check ISM components directly.
        local ok_pia, pias = pcall(function() return FindAllOf("ProceduralInstanceActor") end)
        if ok_pia and pias then
            for _, pia in ipairs(pias) do
                if pia and pia:IsValid() then
                    local ok_fn, pia_fn = pcall(function() return pia:GetFullName() end)
                    if ok_fn and pia_fn then
                        local ok_cc, comps = pcall(function() return pia:GetComponentsByClass(FindFirstOf("InstancedStaticMeshComponent"):GetClass()) end)
                        -- fallback: just log the actor once so we know it exists
                        log(string.format("  PIA_FOUND  %s", pia_fn:match("%.([^%.]+)$") or pia_fn))
                    end
                end
            end
        end
    end
    -- NavTrace (temporary diagnostic): after all Begone lines of this cast (design 3.3).
    if NAVTRACE_ENABLED then navOnCast(nav_pos, ok_rot and rot and rot.Yaw or nil) end
    NT.castAt = 0
    -- NOTE: Do NOT call probeLoop() here. The SendSpellCast hook fires on the
    -- GameThread synchronously. If VWV water-system activation is in progress
    -- (e.g. entering DeepCoverCave with injected VWaterVolume), ULevelStreaming
    -- pointers in world.StreamingLevels may be transiently stale. Calling
    -- getAllInteriorLevels() -> sl:IsValid() during that window is a C++ SEH
    -- crash that pcall cannot catch. The 1s periodic probeLoop() timer
    -- handles zone detection safely. (crash_2026_04_19_15_18_05.dmp, 91s in)
end)
end

-- --- Action hooks: water (exterior only) -----------------------------------
-- BP_WeatherControl only exists in exterior world -- these won't fire inside caves.
-- OnCameraUnderWater: fires once when camera crosses below water surface.
-- OnCameraOverWater:  fires once when camera comes back above water surface.
local function waterPos(self)
    -- Guard: stale ptr faults in GetInternalIndex (native AV, pcall can't catch).
    local obj = self:get()
    if not (obj and obj:IsValid()) then return "pos=unknown" end
    local ok, loc = pcall(function() return obj:K2_GetActorLocation() end)
    if ok and loc then return string.format("X=%.1f Y=%.1f Z=%.1f", loc.X, loc.Y, loc.Z) end
    return "pos=unknown"
end
pcall(function()
    RegisterHook("/Game/Art/FX/_Shared/Blueprints/BP_WeatherControl.BP_WeatherControl_C:OnCameraUnderWater", function(self)
        is_underwater = true
        log(string.format("ACTION [OnCameraUnderWater]  %s", waterPos(self)))
    end)
end)
pcall(function()
    RegisterHook("/Game/Art/FX/_Shared/Blueprints/BP_WeatherControl.BP_WeatherControl_C:OnCameraOverWater", function(self)
        is_underwater = false
        log(string.format("ACTION [OnCameraOverWater]  %s", waterPos(self)))
    end)
end)

-- --- Hook --------------------------------------------------------------------
-- 6 full-scan passes at increasing intervals cover the initial cell load.
-- probeLoop [CHANGED] handles subsequent zone transitions with targeted passes.
RegisterHook("/Script/Engine.PlayerController:ClientRestart", function()
    restartSeq = restartSeq + 1
    local seq = restartSeq
    logged_done  = {}
    NT.errs      = {}      -- NavTrace: one NAV ERR line per label per RESTART
    last_set     = {}      -- reset: next [CHANGED] fires on full initial vis set
    last_vis_str = "NONE"
    is_underwater    = false  -- clear stale exterior water state on cell transition
    in_water_cave    = false  -- probeLoop will re-set if entering a water cave
    in_WaterBodyLake = false
    in_VWaterVolume  = false
    -- Detect save-game load: two restarts within 5 s -> grace=8 s (freed UObjects).
    -- Cell transitions fire only once -> grace=0 (500 ms delay already sufficient).
    local now = os.time()
    lastRestartGrace = (lastRestartTime > 0 and now - lastRestartTime < 5) and 8 or 0
    lastRestartTime  = now
    log(string.format("RESTART  seq=%d  grace=%d", seq, lastRestartGrace))
    -- Register overlap hooks once (deferred 1s to avoid pawn-spawn crash window).
    if not overlap_hooks_registered then
        gameLoop(1000, function()
            if overlap_hooks_registered then return true end
            if navtrace_recording then return end
            pcall(function()
                RegisterHook("/Game/Dev/PlayerBlueprints/BP_OblivionPlayerCharacter.BP_OblivionPlayerCharacter_C:ReceiveActorBeginOverlap",
                    function(_, other_actor)
                        if not in_water_cave then return end
                        local cls = get_cls(other_actor)
                        if cls == "WaterBodyLake" then in_WaterBodyLake = true end
                        if cls == "VWaterVolume"  then in_VWaterVolume  = true end
                        if cls == "VWaterVolume" or cls == "WaterBodyLake" then
                            is_underwater = true
                            probeLog("water_enter", cls, nil)
                        end
                    end)
                RegisterHook("/Game/Dev/PlayerBlueprints/BP_OblivionPlayerCharacter.BP_OblivionPlayerCharacter_C:ReceiveActorEndOverlap",
                    function(_, other_actor)
                        if not in_water_cave then return end
                        local cls = get_cls(other_actor)
                        if cls == "WaterBodyLake" then in_WaterBodyLake = false end
                        if cls == "VWaterVolume"  then in_VWaterVolume  = false end
                        if cls == "VWaterVolume" or cls == "WaterBodyLake" then
                            is_underwater = false
                            probeLog("water_exit", cls, nil)
                        end
                    end)
            end)
            overlap_hooks_registered = true
            return true
        end)
    end
    -- NOTE: Do NOT call getAllInteriorLevels() here synchronously.
    -- On cell exit, StreamingLevels entries for the old cell are being freed;
    -- sl:IsValid() on a stale UObject triggers GetInternalIndex() -> C++ SEH
    -- crash that Lua pcall cannot catch.  The gameOnce(500) below handles
    -- probing/suppress safely after the transition completes.
    for _, ms in ipairs({500, 2000, 5000, 10000, 20000, 30000}) do
        gameOnce(ms, function()
            if navtrace_recording or restartSeq ~= seq then return end
            -- Use cached last_vis_str instead of getAllInteriorLevels() to avoid
            -- sl:IsValid() SEH crash on stale ULevelStreaming ptrs (water activation).
            local zones = {}
            if last_vis_str and last_vis_str ~= "NONE" then
                for name in last_vis_str:gmatch("[^|]+") do
                    if SUPPRESS[name] then table.insert(zones, name) end
                end
            end
            if #zones > 0 then runSuppressPass(zones, true) end
        end)
    end
    gameLoop(30000, function()
        if restartSeq ~= seq then return true end     -- the next cell load has its own loop
        if not navtrace_recording then periodicSuppress(seq) end
    end)
end)

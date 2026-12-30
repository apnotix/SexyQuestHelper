<div align="center">

# 📜 SexyQuestHelper

**Does your whole group have the same quests? Find out at a glance.**
Compares the quests of your current zone with every group member who also runs the addon and shows exactly what is missing for whom. Share a quest with one click.

![WoW Forever](https://img.shields.io/badge/WoW-Forever-e8c26a?style=for-the-badge)
![Interface](https://img.shields.io/badge/Interface-120100%20%7C%2016001-3b2b12?style=for-the-badge)

[🇩🇪 Deutsche Version](README.md)

</div>

---

## ✨ What SexyQuestHelper does

- 🪟 **Only shows up when it matters:** the window opens by itself as soon as quests differ (after a few seconds, so quests both players accept at the same time don't cause a false alarm). If everyone is in sync, it stays away.
- 👥 **One card per player:** class icon, class-colored name and a label: "In sync" (green), "N differences" (amber) or "different zone" (grey).
- 🔎 **Clear differences:** red **"You lack"** for quests the other player has and you don't. Blue **"Lacks"** for quests you have and the other player doesn't.
- 📤 **Share button:** on "Lacks" rows you can send the quest to the group with one click.
- 🧠 **No false differences:** quests the other player cannot accept (missing prerequisite, level too low, already further in the quest chain) or has already turned in are hidden and get no Share button. The addon also learns from the error message after a share attempt. With the optional **QuestieDB** addon it works before the first attempt.
- 🎒 **Quest items:** In your bags, items a quest in your log needs carry a yellow "!" (default bags, Baganator, Daylight UI). Quest items whose quests are done, or that have no quest at all, glow red (needs QuestieDB); anything needed now or later never glows. Both can be turned off on the page "Quest items". An item tooltip lists the quests for it with their zone: in your log with progress, started by the item, needed later, rewarding it, or done (needs QuestieDB; without it only the item goals from your quest log).
- 🏷️ **Tooltip and click:** hover a quest for its tooltip. Click opens it in your quest log, Shift-click puts the link in chat.
- 🗺️ **Zone based:** only quests of your current zone are compared. The zone is shown as a badge in the title band. The comparison uses the map ID instead of the name, so it also works between clients in different languages.
- 🔄 **Versions at a glance:** `/sqh version` shows who runs which addon version and whether it is up to date.
- 🎨 **Consistent look:** dark brown surface, gold frame, title band with a zone badge. Fonts: **Morpheus** (game font) for the title, **Inter** for all other text (bundled, SIL Open Font License).
- 🤝 **Help your group:** a second window lists quests you have already finished (or only have to hand in) that a member still has, with their progress (single goals and percent). Click the name to whisper (left) or target (right). Optional: turn it on in Edit Mode and it opens by itself; `/sqh help` toggles it either way.
- 📍 **Quests nearby:** a third window lists your open quests whose goals are within range (default 60 yards, adjustable), with the single goals and the distance. The goal positions come from the **QuestieDB** addon (creatures, objects, items via their drop sources, explore areas). It also learns while you play: when the progress of a quest rises (e.g. after the first kill) your position counts as an area of that quest, so it works without QuestieDB as well. Optional, turn it on in Edit Mode, `/sqh near` toggles it. Quests that show up everywhere (e.g. the pages of "The Green Hills of Stranglethorn", which drop from almost every enemy) can be hidden with a right-click; the button "Hidden: N" at the top of the window opens the list of hidden quests with a "Show" button (also in the Edit Mode dialog), or use `/sqh hidden` and `/sqh show <ID|all>`. Right-click hiding also works in the main window and in "Help your group" (one shared list for all windows). On the right of each goal, directly before your own progress, small badges with the class icon show the progress of your group members running the addon (e.g. "3/8" or a check mark, hover for the name); members without the addon show a grey "?" (can be turned off in Edit Mode). Beyond a set height (default 400 px) the list scrolls with the mouse wheel.
- 🎉 **Everyone done:** when you and every group member with the quest have finished a goal, its row in "Quests nearby" glows briefly; when the whole quest is done for everyone, a chat line says so. Optional sound.
- ❓ **Turn-in hint:** with QuestieDB a finished quest appears in "Quests nearby" once its turn-in NPC is close (150 yards): "Turn in at …" with the distance. The tooltip of a quest names the turn-in NPC.
- 🧭 **Direction arrow:** in "Quests nearby" an arrow in front of every distance points to the nearest goal spot, for finished quests to the turn-in NPC. It turns with you.
- 🛡️ **Group and elite:** group, elite and dungeon quests carry a red label ("Elite", "Group 3") in "Quests nearby" and the main window.
- 🔗 **Prequests of members:** the main window shows for a group member which of your quests he cannot accept yet and which prequest (or level) he still needs (needs QuestieDB). This does not count as a difference.
- 🎲 **Quest items in rolls:** SexyLoot shows on the roll card who still needs the item for a quest ("Quest: Anna needs 2").
- 📊 **Quest ledger:** a window like the ledger of SexyLoot. Choose the period (Session, Today, Yesterday, 7 days, 30 days) and the character; on top quests turned in, experience, experience per hour played and gold from quests. Views: **Trend** (experience per hour or day, the part from quests in gold, the number of quests above), **Zones** and **Quests** (every quest turned in with time, zone, experience and gold). Open it with `/sqh ledger`, Shift-click on the minimap button or the page "Quest ledger"; the minimap button tooltip shows the session. There is also a **ledger button** like the disenchant button of SexyLoot (place it in Edit Mode): a click opens the ledger, hovering shows the session, the corner shows the number of quests turned in.
- 🧹 **Clean up:** the page "Clean up" (`/sqh cleanup`) lists quests that are gray for your level and abandons them with two clicks.
- ⚙️ **Adjustable in Edit Mode:** delay before it appears, close automatically, sound, hide the zone in the title.
- 🛡️ **No sharing in combat:** the Share button is greyed out and reads "Combat".
- 🖱️ **Movable:** drag the window wherever you like or adjust it in **Edit Mode** (position, size 50-200 %, visibility; it shows sample data there). The position is saved. Close it and it only returns when the differences change.
- 🌍 **English and German.**
- 🪶 **Lightweight:** no libraries, addon messages only when something changes.

## 🔧 How it works

Every player running the addon sends the quest IDs of the current zone to the group over hidden addon messages. Each client compares its own list with the received ones. In addition, players tell each other which quests from the other's list they have already turned in or cannot accept. Group members without the addon cannot be compared, `/sqh version` lists them as "no addon / no data".

---

## 🎨 Shared style
With the tick **"Use the shared style (SexyEditMode)"** at the top of the look settings, fonts, title size, bar texture, window border, border and background color and opacity of the three windows come from SexyEditMode (/sem › SexyEditMode › Shared style). The font size of the content stays your own. The own options for the rest are hidden then and apply again once the tick is off.

---

## 🧭 First-time setup

After the first start a window with tiles opens: quest comparison, quests nearby, help your group and quest actions with their preview (click = on/off) and the markers in the world (both, quest giver, area, off). Small tiles switch the map icons and the tracking alert (Alt+click an entry in Quest actions). `/sem setup SexyQuestHelper` brings it back any time.

Tracked mobs have their own key (Options > Key Bindings > AddOns > SexyQuestHelper): it targets, marks and pings the last reported one.

## 📥 Installation

1. Copy the `SexyQuestHelper` folder into your `Interface/AddOns` directory of the Forever client.
2. Start the game or `/reload`.
3. Every group member needs the addon, otherwise they cannot be compared.

## ⌨️ Commands

| Command | Effect |
| --- | --- |
| `/sqh` | Show or hide the window. Opened manually it shows all players, even without differences |
| `/sqh refresh` | Re-scan your quest log and send it to the group (also `/sqh scan`) |
| `/sqh test` | Toggle a simulated group member to preview the display |
| `/sqh version` | Addon version of every group member and whether they are up to date (also `/sqh v`) |
| `/sqh ledger` | Open or close the quest ledger (also `/sqh stats`; `/sqh stats reset` starts a new session) |
| `/sqh cleanup` | Open the page "Clean up": abandon gray quests |
| `/sqh check <questID>` | Show whether you can accept a quest, with its prerequisite data (needs QuestieDB) |
| `/sqh debug` | Diagnostics: detected zone, quests, addon message counters (`/sqh debug log` also lists the quest log) |

Long form: `/sexyquesthelper`

---

## ⚠️ Good to know

- 📚 Quests are matched by the quest log category that has the same name as your current zone.
- 🧩 Without QuestieDB the addon cannot know in advance whether someone can accept a quest. The Share button then appears first, and after an error message the addon remembers the result.
- 🔢 The version lives in the `.toc`. It is raised automatically on every push to `main` (see `.github/workflows/release.yml`).

## 🐞 Reporting bugs

Please report bugs and requests as an [issue on GitHub](https://github.com/apnotix/SexyQuestHelper/issues). Enable `/console scriptErrors 1` first and include the Lua error message, ideally together with the output of `/sqh debug`.

## 🙏 Credits

- Fonts [Marcellus](https://fonts.google.com/specimen/Marcellus) and [Inter](https://fonts.google.com/specimen/Inter) (SIL Open Font License 1.1, license texts in `media/fonts`)
- Optional: **QuestieDB** to check whether a quest can be accepted

---

<div align="center">

Made by **apnotix** · Also by me: **SexyLoot**, **SexyInterrupter**

</div>

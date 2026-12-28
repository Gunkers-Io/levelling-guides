# Levelling guides for WoW Forever

Three interactive guides, one page each: **Druid**, **Paladin** and **Priest**. Set your level and everything follows it: talents, rotation, gear, trainer list and route.

**Live: https://gunkers-io.github.io/levelling-guides/**

## What is in here

| Folder | What it holds |
|---|---|
| `guides/<class>/` | The page for each class (`app.html`) and its icons |
| `shared/` | Used by all three: the twinked kit (`twink.js`, `twink.css`), class settings (`config.py`), the 3D figure (`hero3d.js`, `figures.js`) |
| `data/` | The buyable gear path, its icons, and the quests used by the model |
| `model/` | The levelling speed model behind the hours in the guides |
| `site/` | What the website serves. `index.html` (the start page) is edited by hand; the three guides are built |

## Change something

1. Edit `guides/`, or `shared/config.py` for enchants, buffs, travel speed and hours.
2. `python3 tools/build.py`
3. `pip install playwright && playwright install chromium && python3 tools/check.py` opens every tab at levels 1, 20, 35 and 60, on desktop and phone.

4. Push to `main`: the website updates by itself.

Only when the 3D figure changes: `npm i && npm run bundle`, then build again and run `python3 tools/figures.py` for the start page pictures.

New game data: `python3 tools/gen_twink.py <wowsims/forever>/assets/database/db.json`, then `python3 tools/geticons.py <clone of Gethe/wow-ui-textures>`.

## The model

Solo hours from 20 to 60, fully twinked and questing. For comparing classes, not a forecast: nothing has been timed in game.

| | No world buffs | Dragonslayer and Warchief's |
|---|---|---|
| Feral Druid | 74 | 69 |
| Ret Paladin | 76 | 69 |
| Shadow Priest | 78 | 74 |

Treat these as close to a tie. Run it with a clone of [wowsims/forever](https://github.com/wowsims/forever):

```
export WSF=path/to/forever
cd model && python3 parse.py && python3 quest.py
```

`all9.py` covers kill speed for all nine classes and `q2.py` the stress tests. Quest objectives and distances come from the Classic 1.12 database, [cmangos/classic-db](https://github.com/cmangos/classic-db); `quest_db.py` extracts them. They are Classic quests, not Forever's own.

## Credit and licence

The 3D figures are the ones from [Raid ghost](https://github.com/Gunkers-Io/gunkers-io.github.io), so this project is GPL-3.0 too: see [LICENSE](LICENSE). [three.js](https://threejs.org) is MIT. Gear data is from [WoWSims Forever](https://github.com/wowsims/forever). Sources for each guide are listed at the foot of its Gear tab. World of Warcraft belongs to Blizzard Entertainment. This is a fan project with no link to them.

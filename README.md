# Phenix Rebirth

**Version 2.0.1**

A modern, ultra-responsive PC remake of the classic arcade shooter **Phoenix** (1978 / 1980).

Free to play · Open source · MIT License

> **Unofficial fan project.** *Phenix Rebirth* is inspired by the arcade game *Phoenix*.
> It is **not** an official port, sequel, or product of Amstar Electronics, Centuri, Taito,
> or any related rights holder.

---

![Phenix Rebirth](docs/media/PhenixRebirth-loop.gif)

## New in 2.0.1

- Scramble's Bastion bases have a second wall of moving Rubis plates. Shoot through both layers and time your shots as gaps pass the commander. The wall reverses direction from raid five onward.
- Adventure adds three asteroid families, Spectre scouts, animated planets and new Space War torpedoes. Damaged mothership equipment burns differently depending on what was hit.
- Reusable artwork speeds up startup, mission selection and retries. The game rebuilds missing or damaged entries in `.art-cache` automatically.
- End-of-run notices now leave room for the mission list on the Adventure map.

## New in 2.0.0

- The mothership now has a Titane hull with 151 destructible parts, a two-row Rubis shield and animated Spectre equipment. Follow the seams to open a firing lane.
- Reworked flight, enemies, explosions, planets, comets, black holes, landing sites and Raid caves.
- Redesigned menus, HUD and Adventure screens. Choose static or animated bezels and optionally change the theme at the start of each run.

## Screenshots

| Boss Phenix | Lunar Lander (Titan) |
|:-----------:|:--------------------:|
| ![Boss Phenix](docs/screenshots/02_boss_phenix.png) | ![Lunar Lander on Titan](docs/screenshots/06_lander_titan.png) |
| Raid (Deimos) | Gargoyles |
| ![Raid in the Deimos cave](docs/screenshots/07_raid_caverne_deimos.png) | ![Gargoyles under the Shield dome](docs/screenshots/04_gargouilles_dome.png) |
| Shield dome | Avioid base |
| ![Shield under the dome](docs/screenshots/03_boss_shield_dome.png) | ![Raid on the Avioid base](docs/screenshots/08_raid_base_avioide.png) |

## Trailer

[![Phenix Rebirth v1.7.1 trailer](docs/media/PhenixRebirth-v1.7.1-trailer-thumb.jpg)](https://youtu.be/VDkJAUCjeW8)

[Watch on YouTube](https://youtu.be/VDkJAUCjeW8) · [Play on itch.io](https://kraran.itch.io/phenix-rebirth)

## Features

- **Main menu**: Play, Adventure, Extras, Options, Quit. *Play* opens the arcade game screen (mode: 1 player / hot seat / coop, difficulty) before the ship select; *Extras* gathers High Scores, Achievements, Jukebox, Credits, Help and the Add-On
- **Adventure** — a story mode in three acts and an open ending ("Act IV - No Mercy Left": a scene, a film, the credits, then every mission can be flown again), with a visual novel around Lyra Voss between the missions: Act 1 (the weak Shield, the dome), Act 2 (the Phenix, the paint series, the Avioid commander), Act 3 (the attack of Phobos, the choice of the ship, the final series). 4 save slots, Novice / Normal / Veteran (permanent death), mission map, journal, Bestiary, hangar and workshop, loot items, story scenes in pictures and video, a French spoken introduction. An Extras tab at its far left opens Achievements, Jukebox, Credits and Options.
- **VIP rescue** (Act 2 BONUS, needs the two-dimensional reactor) — escort a luxury cruise ship across the bottom of the screen while the level 3 birds dive at it (`src/escort.py`); who was on board is told after the victory, then her private concert plays, three songs in a row (films with their sound, `assets/video/`, each one watched again from the journal)
- **Visual novel** (begins after the concert of Lyra Voss) — a scene between the story missions: a film, then a picture with Lyra's words (in pages, with narration) and four answers to choose from (in a random order for scene 1), then Lyra's reaction to the answer. Each answer is worth hidden points that will decide the ending (`src/story_vn.py`). The answer is final and the scene can be watched again from the journal. Scene 1 (the Phobos bar) comes after the concert, scenes 2 (the hangar), 3 (the observation deck), 4 (the refuge) and 5 (leaving for Eloncity) each after the next story mission won; the next ones are to come
- **Adventure intro read aloud** (French; the scenes of Bestiary I and of the VIP rescue too) — the text follows the voice (`assets/story/voice/`, made with `tools/make_intro_voice.py`)
- **Adventure intro in video** — the story slides (Huygens, Phobos, Kamarasov; Kamarasov's death in Veteran mode) are short looping clips in `assets/story/`, like Wallems' workshop
- **Return to base** — a lost mission (Normal mode) is drawn into a blue whirlwind, a flash, and the mission map comes back; Enter / Esc / a pad button skips it (`python tools/make_anchor_sound.py` makes its sound, numpy only)
- **Asteroids belt** (Adventure, the prelude of the main series of each act: 60, 80 then 100 rocks to destroy) — free flight in the spirit of the Atari arcade game; replayable, and its first victory opens the Dome, the Phenix and la Riposte series. Ceinture I / Asteroid belt I opens once Bestiary I - First sortie is won (Sentinelle I the same way)
- **SpaceWar engine** (flown in the Adventure missions *EDF - Silent Sentinels I-IV*; the four TEST - SpaceWar entries of the map were removed once the missions were in) — a remake of the 1977 Cinematronics arcade Spacewar with the ship of the hangar and the birds of the game: Jupiter in the middle pulls the ships (Newtonian gravity, the torpedoes are not pulled; three more levels with Saturn, Uranus or Neptune in the middle, each with its own size and pull, the rings of Saturn do not hurt), total inertia, the screen wraps on its four sides, one life (the ship ends in a big blast of shards, fire and sparks, the same blast as every other explosion of the ship in the game), three levels of birds that fly like you (1 blue / 1 blue and 1 green / 2 blue, 1 green and the small boss saucer that takes three hits and ends the level, faster each time; their torpedoes are slow enough to be dodged), a small asteroid that crosses the screen now and then (it destroys ships), a limited stock of torpedoes; the level ends when you are destroyed or when nobody has a torpedo left (`src/spacewar.py`; the pictures of the planets are made by `tools/make_spacewar_jupiter.py` and `tools/make_spacewar_planets.py`)
- **Lunar Lander** (Adventure: the landings of Acts 1-3 and FINAL BONUS - Lunar Lander once the game is finished; the TEST - Lunar Lander entry was removed) — a remake of Atari's 1979 Lunar Lander: land the ship by its thruster on a flat zone of Titan's ice or an asteroid's rock, with a limited fuel; the ship stays in the middle, the ground scrolls and loops, the view zooms in on three levels as you come down, gravity and inertia, one to three flat zones of three sizes (the smaller, the bigger the bonus), a perfect landing pays 500 points + 50 per unit of fuel left, a rough one 100 + 10, a crash ends in the big blast of the ship (`src/lander.py`)
- **Scramble** (Adventure: the raids on the Avioid bases of Acts 1-3 and FINAL BONUS - Scramble once the game is finished; the TEST - Scramble entry was removed) — a remake of Konami's 1981 Scramble: a side-scrolling flight through the rock of one of the five Lander settings, missile stations, waves of birds and comets (some come from behind, on the left), then the enemy base: its armoured missile casemates (a first shot leaves a wreck that stops your shots, a second one blows it away), its walls and its red Avioid commander (3 to 5 hits, a life bar), whose far cry echoes through the fortress on the way in; the Shield dome and the Phenix mode work there, the launchers and the commander go into the Bestiary (`src/scramble.py`)
- **Landings and raids** (Adventure, optional) — five landings (Deimos, an asteroid, Europa, Titan, Triton; their tanks hold 90, 80, 70, 70 and 60 units of fuel) and five raids on the Avioid bases of the same places, from the gentlest to the full Scramble; their points pay in credits, and those of Deimos, Europa and the asteroid hold the pieces and the bonuses of the escort modules
- **Escort modules** (Adventure) — two gyroscope satellites that fly beside the ship and fire with it (shots ×2, then ×3); assembled at the workshop from the pieces found in the landings and raids (3000 and 5000 PTS), they stand in the way of what would hit the ship and, destroyed, are bought again at half price (`src/gyro.py`)
- **The Guardians** (Adventure: the series *Guardians I-III* and *Bestiary VI*, then as reinforcements in later waves) — their laser goes through the dome and burns the birds below; once *Guardians III* is won, the workshop sells the reflective coating (2000 PTS, once, for both ships; the coated hull gleams gold in the hangar), which lets the dome and the Phenix form split it in two halves that slide around the ship (`src/guardian.py`, `src/laser_split.py`)
- **Defence of Phobos I-III and Sacha** (Adventure, one compulsory mission per act) — the swarm rushes at Phobos in four waves (levels 11, 16, 21), each wave adding a kind, 3 Guardians in the last wave of II and III; Sacha, a young pilot of Phobos, flies beside you in his old EDF-17 C, flown by the computer and a little better each time (`src/wingman.py`): he cannot die, three hits or a collision send him home, his jets smoke more with each hit, and he talks on the radio
- **END BONUS** (Adventure, once the game is finished) — FINAL BONUS - Asteroids, - Guardians, - Lunar Lander, - Scramble, - Space War and - Swarm (Nuée): endless runs that pay their points in credits without a penalty, until the ship is lost, with a record kept for each (Space War: one record per planet, Jupiter, Saturn, Uranus or Neptune, chosen in a menu like Lunar Lander; 20 torpedoes renewed at each level. Swarm: the last wave of Defence of Phobos II without an end, in five versions, alone, with Sacha flown by the computer or by a second player, or at the controls of his EDF-17 C; 10 % of the score in credits, one record per version, `src/swarm_bonus.py`)
- **EDF - Opération Sentinelles silencieuses I-IV** (Adventure) — the SpaceWar level as four real missions, one per gas giant (Jupiter, Saturn, Uranus, Neptune): a briefing over a looping video of the planet, 20 antimatter torpedoes (the plasma is useless in their magnetic fields), one life, 2 or 3 levels each. The birds and the saucers pay their normal points and a failure costs the normal penalty. I opens once Bestiary I - First sortie is won, II and III in Act 2 (each once the one before is won), IV in Act 3; they are flown once each until IV is won, then all four can be played again. Winning IV unlocks the **antimatter missile**: one in every mission of the Adventure (in the arcade game only in the Adventure style, see *Options*), fired straight ahead with M / LB (rebindable); it destroys every enemy within a quarter of the screen of its impact, the Guardians too (the Alpha Guardian loses half its health; on the armour of a boss saucer: plates within 52 pixels of the impact) and is lost if it touches nothing. The workshop sells the **launcher** (5000 PTS, permanent) and the **missiles** (1000 PTS each, consumable; one that is not fired stays for the next mission).
- **Shield ship** — second craft: freeze + explosive barrier (2 s, 5 s cooldown)
- Ship select at start (and P2 in hot-seat); blue tint only when both pick the same hull
- Achievements in two pages, ARCADE (32) and ADVENTURE (32, Acts 1 to 3): a grid of illustrated cards (the frame's metal is the tier: steel, bronze, silver, gold; grey when locked) and a panel that tells how to get the one under the cursor, its tiers and the date; some are secret until found. The cursor turns the page at the edges of the grid (Tab / LB / RB: High Scores, Jukebox). The pictures are made by `tools/make_achievement_art.py`. The banners of the achievements just unlocked come one after the other
- Jukebox: the whole list in groups (Phenix, Lyra Voss - Eternal Dawn, the intro video), the card of the track playing (cover, LED rack from the PHEQ1 files, seek bar) and the lyrics of the six songs of Lyra Voss, synced on her voice and translated in the 13 languages; in the style of the station of Phobos when opened from the Adventure
- In-game music picker (Off, the soundtrack themes, the songs of Lyra Voss, and your own tracks dropped in the `musique_perso` folder next to the game)
- Announcer up to level 31
- Stereo SFX panned to the event
- Seasonal title overlay (Christmas 1 Dec–6 Jan, Halloween 24 Oct–1 Nov)
- April Fools logo gag (1 April, once per boot)
- Rare animated comet in the starfield (once per stage cycle, never spawned on the boss)

## Manuals

Player manuals (PDF, v2.0.1): [Manuel FR](docs/PhenixRebirth-Manuel-FR.pdf) · [Manual EN](docs/PhenixRebirth-Manual-EN.pdf).
They are built from `docs/manual/manual_FR.txt` and `manual_EN.txt` by `python docs/manual/build_manual.py` (needs
`reportlab`, for this tool only). The list of the Adventure missions, [docs/STORY_MISSIONS.md](docs/STORY_MISSIONS.md), is
written from the code by `python docs/manual/make_story_missions.py`.

## Requirements

- Python **3.10+** (3.11 / 3.12 / 3.13 recommended)
- [Pygame](https://www.pygame.org/) 2.5+
- NumPy and ModernGL (included in `requirements.txt`)
- [imageio-ffmpeg](https://pypi.org/project/imageio-ffmpeg/) (brings its own ffmpeg, used for the video clips; a
  `bin/ffmpeg.exe` placed next to the game takes precedence, then the PATH)

## Install

```bash
git clone https://github.com/Kraran/PhenixRebirth.git
cd PhenixRebirth
python -m pip install -r requirements.txt
```

## Video clips

Scenes can play a short looping video behind their text. Turn any video into a clip (no sound, H.264, seamless loop):

```bash
python tools/encode_clip.py my_video.mp4 picture_name
```

This writes `assets/story/picture_name.mp4` and, if there is none yet, the poster `picture_name.jpg`. The scene whose
slide uses `picture_name` plays the clip by itself. Without ffmpeg the poster is shown instead.

The boot intro and the jukebox video are one more clip, `assets/video/intro.mp4`, with its music `assets/video/intro.ogg`
(`python tools/encode_clip.py my_intro.mp4 intro --no-loop --no-poster --crf 23 --out-dir assets/video`).

## Phenix frames

The Phenix flight frames are drawn on a canvas larger than the ship (`src/phenix_art.py`): the margin holds the wing tips.
Always scale a frame by the size of the ship (`phenix_art.ship_size`), never by the size of the picture. The wing tips were
added to the original frames by `python tools/extend_wings.py ORIGINAL_DIR OUT_DIR` (needs only pygame and numpy).

The transformation (ship to Phenix and back) is the few pictures drawn by hand plus cross-dissolves between them, made when the
ship is chosen (`phenix_art.morph_sequence`, needs numpy: without it the drawn pictures are used as they are); the pace is `PHENIX_MORPH_IN_SEC` / `PHENIX_MORPH_OUT_SEC`.
The pictures between the drawn ones move the details along a flow calculated once (`assets/sprites/morph_flow.npz`, made by
`python tools/bake_morph_flow.py`, which needs OpenCV; the game needs only numpy), so the hull does not show through the wings as a ghost.
A flash (lighter ship and a halo, in the colour of the Phenix's fire) peaks when the wings open (`FLASH_*` in the same file).
The Shield dome forms and goes away the same way, from its drawn pictures with cross-dissolves between them (`dissolve`, `SHIELD_*`).

## Run

```bash
python main.py
```

**Windows** — Double-click `lancer.bat` after installing the requirements. The launcher
checks the project's `.venv`, Python installations on PATH and common per-user
installations. It selects an interpreter that can import the game dependencies.
Run `lancer.bat --smoke-test` to check intro decoding, the menu and a gameplay
frame without a window or sound. The check uses temporary save files.

To build the Windows game, install PyInstaller in the same environment
(`python -m pip install pyinstaller`) and run `build_exe.bat`. The script uses
`PhenixRebirth.spec` and tests the build before copying it into
`dist\PhenixRebirth`. Keep the executable and its `_internal` folder together.

## Controls

| Action | Keyboard | Gamepad |
|--------|----------|---------|
| Move | Arrow keys (keyboard 2) · W/Z A/Q S D (keyboard 1) | Left stick / D-Pad |
| Fire | Space / Right Ctrl (keyboard 2) · Left Ctrl (keyboard 1) | A (or face buttons) |
| **PHENIX** / Shield activate | Right Shift (keyboard 2) · Left Shift (keyboard 1) | **B** |
| Antimatter missile (Adventure, once unlocked) | M (keyboard 2) · E (keyboard 1) | LB |
| Pause | Esc | Start |
| Menus | Arrows + Enter | Stick / D-Pad + A · B = back |

These are the defaults. In *Options > Game > Touches et boutons* every key (two per action, on two keyboards) and
every pad button can be changed; in solo the last device used flies the ship, and in coop each player can be given
a keyboard half or a pad.

Xbox, PlayStation (DualShock, DualSense) and Nintendo (Switch Pro, Joy-Con) pads all work the same way: the buttons
go by their place (the bottom face button confirms and fires: A, Cross, or B on a Nintendo pad; LB = L1 = L;
Start = Options = +), and the menus, the help bar and the *Keys and buttons* screen show the symbols of the pad in use
(`src/pad_map.py`, `src/pad_style.py`).

- One player shot on screen at a time (classic Phoenix rule); dual shots only in PHENIX form.
- PHENIX gauge: **+1** per valid kill, **−1** per miss; activate from **3**. Cancel early with B / Shift to keep remaining gauge.

## Stages (cycle 1–5, then faster loops)

| Stage | Enemies | Points (Normal, levels 1–5) |
|-------|---------|----------------------|
| 1 | Dark birds | 10 |
| 2 | Green / khaki birds | 20 |
| 3 | Gargoyles | 30 (body only; wings neutral) |
| 4 | Violet / dark-red gargoyles | 40 |
| 5 | Boss saucer + escort birds | Core 500 · cells 1 · decorations 50 |

- Level bonus: levels 1–5 pay the prices above. From level 6 every enemy, the boss core and the saucer decorations
  get **+10 in levels 6–10, +20 in 11–15**, and so on (a 10-point bird is worth 20 at level 6, 30 at level 11).
  Armor cells stay at 1.
- Veteran: bird scores **+10**, boss core **1000**.
- Novice: slower enemies, 5 lives, no high-score entry; PHENIX lasts longer.
- Bonus lives at **1 337** and **8 086** points.

## Options

Five tabs: **Game**, **Gameplay**, **Audio**, **Display**, **Advanced** (Tab / Page Up / Page Down on the keyboard, LB / RB on the pad, or Left / Right on the row of tabs). Persisted in `settings.json` (created at runtime, **not** shipped in the repo):

- Control (Auto / keyboard / pad), the control of each coop player, key and button bindings, display (window / fullscreen / borderless)
- Gameplay: the play style of a solo arcade game, *Classic* or *Adventure* (escort modules, antimatter missiles, the 2D reactor, and *Guardians*: as in FINAL BONUS - Guardians, Guardians come with the birds on every level, the boss levels too, 1 to 5 of them, one more each level, then from level 6 one more Alpha Guardian every five levels; off by default; no high score; the game always starts in Classic)
- SFX & music volume, rumble, autofire
- Language (13 locales, each with its flag; at the very first start the game takes the language of the system, or English)
- FPS counter, scanlines OFF / 1 / 2 / 3
- GPU render, VSync, refresh cap (60 / 75 / 120 / 144)
- Bezel style (fullscreen ultrawide)
- Reset high scores
- Focused-option help panel on the Options screen

Manual advanced key (edit `settings.json` when the game is closed): `monitor_index` for multi-monitor fullscreen.

## Project layout

```
PhenixRebirth/
├── main.py
├── lancer.bat
├── build_exe.bat
├── requirements.txt
├── LICENSE
├── VERSION
├── assets/          # sprites, music, SFX, logo, fonts
├── docs/screenshots/
└── src/             # game, player, enemies, boss, i18n…
```

## Development

Franck Fornasari (Kraran)

Music: *Phenix — Eternal Dawn*, *Eternal Dawn (Game Over)*, *Last Coin (Credits)* — created with [Suno](https://suno.com).

Fonts: [Audiowide](https://fonts.google.com/specimen/Audiowide) (titles) and [Play](https://fonts.google.com/specimen/Play) (text), SIL Open Font License 1.1; [DejaVu Sans](https://dejavu-fonts.github.io/) Bold, reduced to Latin, Greek, Cyrillic and symbols, for what they lack (Bitstream Vera licence). The licences ship with them in `assets/fonts`.

Tech: Python 3, Pygame 2 (SCALED GPU present), delta-time action loop.

## License

MIT — see [LICENSE](LICENSE). The fonts in `assets/fonts` keep their own licences (the `.txt` files next to them).

## Disclaimer

This is a fan-made tribute. All trademarks belong to their respective owners.

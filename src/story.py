"""
Story / Adventure hub — Hangar, Mission map, Mission log.

Arcade loop never imports combat rules from here. This module draws the
pre-run screens and handles their input; the rules and the save data
(hangar, shop, missions, story_N.json) live in story_state.py, which has no
drawing code and is tested on its own. Points earned in a mission are
hangar credits.
"""
import math
import os
import random
import re

import pygame
from settings import BASE_WIDTH, BASE_HEIGHT, asset_path
from i18n import t, get_lang
from errlog import log_exc
import announce
import story_feats
import story_items
import bindings
from cheat_keys import cheat_char
import story_state as ss
import lander
import lander_view
import scramble_view
import spacewar
import story_vn
import swarm_bonus
import loot
from text_cache import TextCache
import bestiary_art
import videoclip
import addon as mame_addon
import menu_ui
import extras_art
import phobos_ui
import adventure_art as art
import dialogue_art as dialogue
import outcome_art as outcome
import archive_art as archive
import menu_art
from story_state import MISSIONS, SHOP, log_text   # noqa: F401  (re-exported for the tests)


# The Extras tab, at the far left, holds four screens of the main menu (Achievements, Jukebox, Credits, Options) as
# paragraphs: Up / Down choose, A opens the real screen, B / Esc comes back to the same paragraph. (Left / Right change
# values in those screens, so they could not also change tab.) The order is the one of EXTRAS in the main menu
# (main_menu.EXTRAS: scores, achievements, jukebox, credits, help, add-on), Options where the help is there.
DOORS = ("achievements", "jukebox", "credits", "options")
BAR_DOOR = "addon"             # the fifth paragraph, there only when the Add-On is available: the Phobos station bar
DOOR_TITLES = {BAR_DOOR: "story_door_addon_t"}      # the paragraphs whose title is not the name of the screen
PANES = ("extras", "bestiary", "log", "hangar", "map")
CHEAT_UNLOCK = "UNLK"          # typed on the mission map: play any mission, save nothing
PORTRAIT_H = 124                 # height of a hull portrait in the hangar (the ship select screen uses 168)
GREY_MULT = (80, 80, 90, 160)    # the dimming of the ship select screen for the hull that is not chosen
CHEAT_NIX = "NIX2"             # typed in the hangar: all the Phenix missions won, the Phenix is yours, nothing saved
CHEAT_ACT2 = "2222"            # typed on the mission map: go straight to Act 2, save nothing
CHEAT_ACT3 = "3333"            # typed on the mission map: Acts 1 and 2 won, the attack on Phobos and the choice, save nothing
CHEAT_FINE = "FINE"            # typed on the mission map: the open ending (Act IV) from its first scene, save nothing
CHEAT_LIVE = "LIVE"            # typed on the mission map or in the hangar (or on the high scores): infinite lives, save nothing
CHEAT_PHEN = "PHEN"            # ... the Phenix gauge (or the dome of the Shield) always full, save nothing
LOG_REPLAY_ROWS = 4            # journal: scenes to watch again, shown at once (the cursor moves in them)
LOG_STORY_ROWS = 6             # journal: lines of what happened, shown at once (they scroll)
MODE_COLORS = {"novice": (120, 200, 255), "normal": (140, 220, 160), "veteran": (255, 110, 100)}   # title of each mode card
MAP_ROW_H, MAP_FOCUS_H = 44, 84    # a row of the map, and the row under the cursor with one line of blurb
MAP_NOTE_LINE, MAP_NOTE_MAX = 24, 9  # leave room for the long final bonus descriptions
MAP_HEAD_H = 30                # a group heading of the map (story, hunts, BONUS)
SHOP_WINDOW = 6                # workshop rows shown at once (the line under them describes a loot item)


def _cap_top(font, cy):
    """Top y at which to blit text so its capital letters are centred on `cy`.

    A text surface is taller than its letters (room for accents and descenders),
    so centring the surface makes the letters look too high or too low. This
    centres the capitals instead, the same way for every string of that font.
    """
    try:
        cap = font.metrics("H")[0][3]
    except Exception:
        cap = int(font.get_height() * 0.7)
    return int(round(cy - (font.get_ascent() - cap / 2.0)))


def _wrap(font, text, width):
    """Split text into lines that fit `width` pixels."""
    lines, cur = [], ""
    for word in str(text).split():
        trial = (cur + " " + word).strip()
        if cur and font.size(trial)[0] > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines


def _wrap_nb(font, text, width):
    """Like _wrap, but an unbreakable space (U+00A0) keeps its two words on one line; it is drawn as a plain space."""
    lines, cur = [], ""
    for word in str(text).split(" "):
        if not word:
            continue
        trial = (cur + " " + word).strip()
        if cur and font.size(trial.replace("\u00a0", " "))[0] > width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return [line.replace("\u00a0", " ") for line in lines]


def _italic_runs(line):
    """`a *Phoenix* b` -> (`a Phoenix b`, [False, ..., True, ..., False]) : the text without the stars and, for each of
    its characters, whether it is in italics (the title of a work). A line whose stars do not pair up is left as it is."""
    parts = str(line).split("*")
    if len(parts) < 3 or len(parts) % 2 == 0:
        return str(line), None
    plain, mask = "", []
    for i, part in enumerate(parts):
        plain += part
        mask.extend([i % 2 == 1] * len(part))
    return plain, mask


def _wrap_marked(font, plain, mask, width):
    """Like _wrap, for a line with italics: a list of lines, each a tuple of (italic, text) runs."""
    words = [(m.start(), m.end()) for m in re.finditer(r"\S+", plain)]
    lines, cur = [], []
    for w in words:
        trial = cur + [w]
        text = " ".join(plain[a:b] for a, b in trial)
        if cur and font.size(text)[0] > width:
            lines.append(cur)
            cur = [w]
        else:
            cur = trial
    if cur:
        lines.append(cur)
    out = []
    for line in lines:
        chars = []                                   # (character, italic)
        for k, (a, b) in enumerate(line):
            if k:
                chars.append((" ", mask[a - 1] and mask[a]))     # the space between two words of one title
            chars.extend((plain[i], mask[i]) for i in range(a, b))
        runs = []
        for ch, it in chars:
            if runs and runs[-1][0] == it:
                runs[-1] = (it, runs[-1][1] + ch)
            else:
                runs.append((it, ch))
        out.append(tuple(runs))
    return out


def _render_runs(font, runs, color):
    """One text line made of (italic, text) runs, side by side. A slanted run is wider than the same text upright
    (the slant overhangs on the right); the next run takes that back so the space after a title is a normal one."""
    pieces = []                                       # (picture, shift of the next run)
    try:
        for italic, text in runs:
            font.set_italic(False)
            upright = font.size(text)[0]
            font.set_italic(bool(italic))
            img = font.render(text, True, color)
            pieces.append((img, -(img.get_width() - upright) if italic else 0))
    finally:
        font.set_italic(False)
    width = sum(p.get_width() + d for p, d in pieces)
    img = pygame.Surface((max(1, width), max(p.get_height() for p, _d in pieces)), pygame.SRCALPHA)
    x = 0
    for p, d in pieces:
        img.blit(p, (x, 0))
        x += p.get_width() + d
    return img


MENU_ALPHA = 195                # the panels of the adventure menus let a little of the background through (0..255)
_FILLS = {}


def _fill(surface, color, rect, radius=0, alpha=None):
    """Fill a rounded rectangle slightly see-through (the menu backgrounds)."""
    rect = pygame.Rect(rect)
    a = MENU_ALPHA if alpha is None else int(alpha)
    key = (rect.w, rect.h, tuple(color[:3]), radius, a)
    layer = _FILLS.get(key)
    if layer is None:
        layer = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.rect(layer, (*tuple(color[:3]), a), layer.get_rect(), border_radius=radius)
        if len(_FILLS) > 200:
            _FILLS.clear()
        _FILLS[key] = layer
    surface.blit(layer, rect.topleft)


_TEXTS = TextCache()        # rendered lines: a line is drawn again every frame, rendered once


def _render(font, text, color):
    return _TEXTS.get(font, text, tuple(color[:3]))


def _night_sky():
    """The slide of a scene whose picture is still to come: a dark blue sky with stars (its own random generator:
    the game's one is not touched)."""
    img = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
    for y in range(BASE_HEIGHT):
        f = y / (BASE_HEIGHT - 1)
        img.fill((int(10 * (1 - f) + 3 * f), int(14 * (1 - f) + 4 * f), int(34 * (1 - f) + 10 * f)), (0, y, BASE_WIDTH, 1))
    rnd = random.Random(1969)
    for _ in range(260):
        b = rnd.randrange(80, 220)
        img.set_at((rnd.randrange(BASE_WIDTH), rnd.randrange(BASE_HEIGHT)), (b, b, min(255, b + 25)))
    return img


def _text(surface, font, text, color, cy, left=None, right=None, centerx=None):
    """Draw one line, vertically centred on `cy`, anchored left, right or centre."""
    img = _render(font, text, color)
    if left is not None:
        x = left
    elif right is not None:
        x = right - img.get_width()
    else:
        x = centerx - img.get_width() // 2
    surface.blit(img, (x, _cap_top(font, cy)))
    return img


def mission_blurb(mission):
    """The one line the map shows under a mission; a mission with a `target` (the Asteroids prelude) gives it as {n}."""
    text = t(mission["blurb"])
    return text.format(n=int(mission["target"])) if mission.get("target") else text


def _is_replay(entry):
    """Is this journal line one that replays a scene (the intro, a scene seen, a film seen)?"""
    return isinstance(entry, dict) and bool(entry.get("intro") or entry.get("scene") or entry.get("film")
                                           or entry.get("vn"))


def _text_fit(surface, font, text, color, cy, left, max_w, scale=1.0):
    """A line anchored left, shrunk (never grown) to `scale` and to fit in `max_w` pixels."""
    img = _render(font, text, color)
    k = min(scale, max_w / img.get_width()) if img.get_width() else 1.0
    k = min(1.0, k)
    if k < 1.0:
        img = pygame.transform.smoothscale(img, (max(1, int(img.get_width() * k)), max(1, int(img.get_height() * k))))
    surface.blit(img, (left, int(cy - (cy - _cap_top(font, cy)) * k)))
    return img


# Intro slides (credits-style scroll over a picture)
INTRO_TEXT_W = 860          # width of the scrolling text
INTRO_SPEED = 46.0          # px per second (about the speed of the credits)
INTRO_FAST = 150.0          # Down held: the text rises faster (same feel as the credits)
INTRO_BACK = 140.0          # Up held: the text goes back down
INTRO_EASE = 8.0            # how quickly the speed follows the keys (soft start and stop)
INTRO_DELAY = 0.8           # the picture shows alone for a moment before the text rises
INTRO_FADE = 0.7            # fade in from black at each slide
INTRO_LOCK = 0.4            # a key pressed right at the start of a slide does not skip it
INTRO_END_Y = BASE_HEIGHT - 96    # where the last line comes to rest
# When the intro is read aloud (see story_state.intro_voice) the text follows the voice: the line being said is kept near
# VOICE_READ_Y, the text first rises into place while the voice has not started.
VOICE_DELAY = 1.6           # seconds after the slide appears before the voice starts
VOICE_LEAD = 3.2            # seconds the text takes to rise into place
VOICE_READ_Y = 380          # where on the screen the line being said is kept at the start...
VOICE_READ_END_Y = 500      # ...and at the end of the voice (it comes down slowly, so the last lines end in the lower half)
VOICE_CATCH = 0.25          # seconds in which the text catches up with the voice after the keys moved it
VOICE_MAX_SPEED = 220.0     # px/s, the fastest the text goes to catch up
VOICE_VOLUME = 0.92


class StoryHub:
    """Three-pane hub. Left = log, center = hangar, right = map."""

    def __init__(self, sounds=None):
        self.slot_no = None            # save slot (1..4) being played; None before one is opened
        self.sound_events = []         # sounds the hub asks for (the game plays them, see take_sounds)
        self.state = ss.default_state()
        self.screen = "slots"          # slots | delete | leave | name | mode | intro | hub
        self.sel = 0                   # slot cursor on the slot list (0..2)
        self.col = 0                   # 0 = the slot, 1 = its DELETE button
        self.del_yes = False            # the lit button of the YES / NO questions (delete a slot, leave the Adventure)
        self.mode_index = ss.MODES.index(ss.DEFAULT_MODE)    # 0 novice, 1 normal, 2 veteran
        self.entry = None              # NameEntry while typing a pilot name
        self.new_name = ""
        self.msg = ""
        self.summaries = []
        self.pane = "hangar"
        self.zone = "slots"   # slots | shop
        self.shop_index = 0
        self.paint_mode = False        # the paint shop is open (choosing a colour)
        self.choice_index = 0          # Act 3: the hull that keeps the anchor (0 Shield, 1 Phenix, ss.HULLS)
        self.choice_ask = False        # its question "keep it? the other one will be lost" is on screen
        self.paint_choice = 0
        self.map_index = 0
        self.map_page = 0              # rows of the map shown at once (set when it is drawn)
        self.toast = ""
        self.toast_kind = "info"       # its colour type (announce.TOAST_COLOR)
        self.report = None
        self._ships = {}               # small pictures (the paint shop)
        self._portraits = {}           # the hangar portraits, as on the ship select screen
        self._greyed = {}              # the same, dimmed (the hull that is not selected)
        self._loaded_img = False
        self.intro_slides = []         # [(picture, text key)] of the intro being shown
        self.intro_index = 0
        self.intro_t = 0.0             # seconds since the current slide appeared
        self.intro_pos = 0.0           # how far the text has risen (px)
        self.intro_speed = 0.0         # current rising speed (px/s), eased
        self.intro_return = "hangar"   # pane to go back to when the intro ends
        self.log_scroll = 0            # first journal line shown (only the replay lines are selectable)
        self.log_cursor = 0            # which replay line (the intro, then the scenes seen) is selected
        self.scene_id = None           # mission whose scene is being shown (None: the story intro)
        self.scene_launch = False      # the scene came before a launch: A on the last slide flies the mission
        self.scene_door = None         # the scene is told for the first time and ends in this screen of the main menu
        self.scene_closing = False     # A was pressed on its last slide: the game fades out and opens that screen
        self._door_request = None      # B / Esc on such a scene: the same request, taken by take_door_request
        self._launch_request = None    # B / Esc on the scene of a launch: the mission flies at once (take_launch_request)
        self.addon_ready = mame_addon.addon_ready      # (replaced in the tests) is the Add-On available?
        self.cheat_buf = ""            # last letters typed on the mission map
        self.cheat_unlock = False      # UNLK: every mission can be played, nothing is saved any more
        self.cheat_act2 = False        # ACT2: the save jumped to Act 2, nothing is saved any more
        self.cheat_vn = False          # VNOV (typed on the high scores): every scene of the visual novel, nothing saved
        self.cheat_end = False         # FINE: the ending was started by the code, nothing is saved any more
        self.cheat_live = False        # LIVE: the missions are flown with infinite lives, nothing is saved any more
        self.cheat_phen = False        # PHEN: the Phenix gauge (the dome of the Shield) is always full, nothing saved
        self.pending_cheats = []       # the story codes typed on the high scores: they work on the next slot opened
        self.ending = False            # the open ending is under way: scene, film, credits (its music plays on throughout)
        self.ending_credits = False    # ... and its credits are on screen (the game opened them)
        self.film_wait = False         # a film that `hold`s has shown its last picture and waits for a key / button
        self.film_wait_t = 0.0
        self.film_closing = False      # ... and it was pressed: the game fades out to the credits
        self.vn_pick = None            # the answer given in the scene on screen (the reaction of Lyra follows it)
        self.best_index = 0            # cursor in the Bestiary list
        self.extras_index = 0          # which paragraph of the Extras tab is chosen
        self.anim_t = 0.0              # seconds, drives the Bestiary animation
        self._intro_bg = {}
        self._clip = None              # videoclip.ClipPlayer of the slide on screen, if it is a video
        self.film_id = None            # the film on screen (screen "film", story_state.FILMS)
        self.film_return = "map"       # pane to go back to when it is over
        self._film = None              # its videoclip.ClipPlayer
        self._film_sound = None        # path of its sound, until the sound has started
        self.film_t = 0.0              # seconds since it started
        self.vn_id = None              # the visual novel scene on screen (screen "vn", story_vn.VN_SCENES)
        self.vn_index = 0              # the answer under the cursor
        self.vn_t = 0.0                # seconds since the scene appeared (fade in, then the text is typed)
        self.vn_review = False         # the scene is answered already: shown again, nothing can change
        self.vn_return = "map"         # pane to go back to when it is over
        self.vn_phase = "ask"          # "ask": the text and the answers, then "react": what Lyra says to the answer given
        self.vn_credit_delta = None
        self.vn_choice_wait = 0.0
        self.first_help_spec = None
        self.first_help_t = 0.0
        self.lander_index = 0          # BONUS FINAL - Lunar Lander: the setting under the cursor (screen "lander_pick", lander.MENU_ORDER)
        self.pick_for = "lander"       # ... the same menu chooses Scramble ("scramble") or Space War ("spacewar")
        self.vn_cheat_picks = {}       # VNOV: the answers given in this session (they decide the ending told, nothing is saved)
        self.vn_page = 0               # the page of the text on screen (an empty line of the text cuts a new page)
        self.vn_order = [0, 1, 2, 3]   # the indexes of the answers in the order they are shown (random in some scenes)
        self._clip_name = None
        self._clip_shade = None
        self._clip_paths = {}          # picture name -> its clip file (None: a still)
        self._intro_blocks = {}
        self._intro_mask = None
        self._intro_edges = {}
        self._intro_black = None
        self._intro_limit = None
        self.sounds = sounds           # the SoundManager: the intro is read aloud (None: no voice)
        self._intro_spans = {}         # text key -> (y0, y1) of each line of the text, in the tall picture
        self._voice = None             # the voice of the slide on screen (story_state.intro_voice), once it is playing
        self._voice_t = 0.0            # seconds the voice has been speaking
        self._voice_curve = None       # [(second, y in the text)] of the voice of the slide on screen (made when drawn)
        self._voice_given_up = False   # the voice could not start on this slide: the text goes at its own speed
        self._intro_key = None         # key of the tall text picture last asked for
        self._voice_found = {}         # (text key, language) -> its voice, or None

    # --- intro ---
    def start_intro(self, back_to="hangar"):
        """Show the story slides (new adventure, a save that never saw them, or a replay)."""
        self.intro_slides = ss.intro_slides(self.state.get("mode"))
        self.intro_index = 0
        self._reset_slide()
        self.intro_return = back_to
        self.scene_id = None
        self.scene_launch = False
        self.screen = "intro"

    def start_scene(self, mission_id, back_to="map", launch=False, door=None):
        """Show the scene of a mission (the first time it is launched, or from the journal). `door`: the screen of the
        main menu to open when it is over (the scene of the Phobos bar, told for the first time)."""
        scene = ss.scene_of(mission_id)
        if not scene:
            return False
        self.intro_slides = ss.scene_slides(mission_id, self.state.get("mode"))
        self.intro_index = 0
        self._reset_slide()
        self.intro_return = back_to
        self.scene_id = mission_id
        self.scene_launch = bool(launch)
        self.scene_door = door
        self.scene_closing = False
        self.screen = "intro"
        return True

    # --- the Extras tab: the screens of the main menu, and the bar of Phobos once the Add-On is there ---
    def doors(self):
        """The paragraphs of the Extras tab: Achievements, Jukebox, Credits, Options, and the Phobos bar (the Add-On menu)
        when the Add-On is available."""
        return DOORS + ((BAR_DOOR,) if self._addon_available() else ())

    def _addon_available(self):
        try:
            return bool(self.addon_ready())
        except Exception:
            log_exc("story._addon_available")
            return False

    def bar_due(self):
        """True when the scene of the Phobos bar has to be told now (Add-On available, not seen in this save)."""
        return ss.bar_due(self.state, self._addon_available())

    def take_door_request(self):
        """The game asks every frame: has the player skipped the scene that ends in a screen of the main menu? (Then
        the same fade to black and the same screen as at the end of the scene.) Returns the request once, or None."""
        req, self._door_request = self._door_request, None
        return req

    def take_launch_request(self):
        """The game asks after every B / Esc: was it a scene read before a launch, skipped? Then the mission flies at
        once, like at the end of the scene (nobody has to press again). Returns the launch spec once, or None."""
        req, self._launch_request = self._launch_request, None
        return req

    def scene_music(self):
        """(theme, level) of the music kept under the scene being read, or None. The level is a share of the normal
        volume: low while the text goes by, back to normal when the scene is closed. A scene of the visual novel may
        have its own too (story_vn.scene_music: When We Looked Up (Unplugged) under scenes 3 and 4)."""
        if self.screen == "vn" and self.vn_id:
            return story_vn.scene_music(self.vn_id)
        if self.screen != "intro" or not self.scene_id:
            return None
        key = (ss.scene_of(self.scene_id) or {}).get("music")
        if not key:
            return None
        return key, (1.0 if self.scene_closing else ss.BAR_MUSIC_LEVEL)

    def _reset_slide(self):
        self._stop_clip()                 # a video starts over with its slide
        self._stop_film_backdrop()
        self._stop_voice()                # and so does the voice
        self.intro_t = 0.0
        self.intro_pos = 0.0
        self.intro_speed = 0.0

    def _maybe_intro(self):
        if not ss.intro_seen(self.state):
            self.start_intro(back_to="map")          # the story first, then the map: the first sortie waits there

    def _intro_next(self):
        """A on a slide: the next one; after the last, the story goes on (a scene before a launch flies the
        mission: the launch spec is returned)."""
        if self.intro_t < INTRO_LOCK or self.scene_closing:
            return None
        if self.intro_index + 1 < len(self.intro_slides):
            self.intro_index += 1
            self._reset_slide()
            return None
        if self.scene_door:
            # the player has read it: the game fades to black, then calls finish_scene() and opens the screen
            self.scene_closing = True
            return {"door": self.scene_door, "scene": True}
        launch = self.scene_launch
        self._end_intro()
        if launch:
            return self._launch_selected()
        return None

    def _end_intro(self):
        """Last slide done, or skipped: remember it and go back (the hangar, the map or the journal). After the attack
        on Phobos, the choice of the hull comes next (it cannot be skipped)."""
        self._stop_clip()
        self._stop_film_backdrop()
        self._stop_voice()
        choose = self.scene_id == ss.ACT3_ATTACK and ss.act3_pending(self.state)
        film = ss.film_after(self.scene_id) if self.scene_id else None
        if film and ss.film_seen(self.state, film):
            film = None                            # (watched again from the journal: the scene alone)
        if self.scene_id:
            ss.mark_scene_seen(self.state, self.scene_id)
        else:
            ss.mark_intro_seen(self.state)
        self.save()
        self.scene_id = None
        self.scene_launch = False
        self.scene_door = None
        self.scene_closing = False
        self.screen = "hub"
        self.pane = self.intro_return
        self.zone = "slots"
        self.intro_return = "hangar"
        if self.ending and not self.start_film(ss.ENDING_FILM, back_to="hangar"):
            self._ending_to_credits()              # (no picture to show: the credits come at once)
        elif self.ending:
            pass
        elif choose:
            self.open_choice()
        elif film:
            self.start_film(film, back_to=self.pane)    # the concert right after the scene of the VIP rescue

    # --- the open ending (Act IV - No Mercy Left): scene -> film "theend" (waits for a key) -> credits -> the hangar ---
    def start_ending(self):
        """The scene of Alcyone, then the film and the credits; the music of Lyra Voss plays throughout (see game.py)."""
        self.ending = True
        self.ending_credits = False
        self.film_closing = False
        self.start_scene(ss.ENDING_MISSION, back_to="hangar")

    def _ending_to_credits(self):
        """The film is over (a key was pressed) or skipped: fade out, the game opens the credits (take_door_request)."""
        if self.film_closing:
            return
        self.film_closing = True
        self._door_request = {"door": "credits", "scene": True}

    def film_waiting(self):
        """The last picture of a film that waits for a key or a button is on screen and may be pressed."""
        return (self.screen == "film" and self.film_wait and not self.film_closing
                and self.film_wait_t >= self.FILM_PRESS_LOCK)

    def press(self):
        """Any key or button while the film waits: it is over."""
        if self.film_waiting():
            self._end_film()
            return True
        return False

    def finish_ending_scene(self):
        """The fade to black is done: the film is closed and the credits open (the game does it). The ending counts as
        told (once): all the acts are on the map and every mission can be flown again."""
        if self._film is not None:
            ss.mark_film_seen(self.state, self.film_id or ss.ENDING_FILM)
        self._stop_film()
        self.film_id = None
        self.film_wait = False
        self.film_closing = False
        self.ending_credits = True
        self.screen = "hub"
        self.pane = "hangar"
        self.zone = "slots"
        if not self.cheating:
            ss.complete_ending(self.state)
            self.save()

    def finish_ending(self):
        """The credits have been left: back to the workshop, and the music of the menus comes back."""
        self.ending = False
        self.ending_credits = False
        self.screen = "hub"
        self.pane = "hangar"
        self.zone = "slots"
        self.map_index = 0
        self.focus_next()

    # --- films: a video with its sound, full screen (story_state.FILMS) ---
    def start_film(self, film_id, back_to="map"):
        """Show a film. False (and nothing on screen) when its files are missing or there is no ffmpeg; it then
        counts as seen, so the journal still lists it once the files are there."""
        files = ss.film_files(film_id)
        clip = None
        if files is not None:
            try:
                clip = videoclip.ClipPlayer(files[0], (BASE_WIDTH, BASE_HEIGHT), fit="contain", loop=False,
                                            hard_clock=True)
            except Exception:
                log_exc("story.start_film")
                clip = None
        if clip is None or clip.failed:
            if clip is not None:
                clip.close()
            ss.mark_film_seen(self.state, film_id)
            self.save()
            vn = story_vn.scene_of_film(film_id)
            if vn:
                self.start_vn(vn, back_to=back_to)       # no film to show: the scene comes straight away
            return False
        self._stop_film()
        self.film_id = film_id
        self.film_return = back_to
        self._film = clip
        self._film_sound = None if (ss.FILMS.get(film_id) or {}).get("silent") else files[1]   # (it starts with the first picture, see _tick_film)
        self.film_t = 0.0
        self.film_wait = False
        self.film_wait_t = 0.0
        self.film_closing = False
        self.screen = "film"
        return True

    def film_playing(self):
        """A film is on screen (or a scene whose picture is a film with its sound): the game leaves the music to it."""
        return self.screen == "film" or (self.screen == "intro" and self._scene_film() is not None)

    # --- a scene whose picture is a film played once, with its sound (story_state.film_bg: the concert of Lyra Voss) ---
    def _scene_film(self):
        if not self.scene_id:
            return None
        cache = self.__dict__.setdefault("_film_bg_found", {})
        if self.scene_id not in cache:
            cache[self.scene_id] = ss.film_bg(self.scene_id)
        return cache[self.scene_id]

    def _film_backdrop(self, spec):
        """The frame of the film of the scene, or None while the picture shows alone: for its first `still` seconds, and
        once the film is over (or when it cannot play). Its sound starts with its first picture."""
        if self.intro_t < spec["still"] or getattr(self, "_bg_film_over", False):
            return None
        clip = getattr(self, "_bg_film", None)
        if clip is None:
            try:
                clip = videoclip.ClipPlayer(spec["files"][0], (BASE_WIDTH, BASE_HEIGHT), self._reading_shade(),
                                            loop=False, fit="cover", hard_clock=True)
            except Exception:
                log_exc("story._film_backdrop")
                clip = None
            if clip is None or clip.failed:
                if clip is not None:
                    clip.close()
                self._bg_film_over = True
                return None
            self._bg_film = clip
            self._bg_film_sound = spec["files"][1]
        if clip.failed or clip.ended:
            self._stop_film_backdrop(keep_sound=True)       # (the song ends with the film: the picture comes back)
            self._bg_film_over = True
            return None
        if self._bg_film_sound is not None and clip.ready:
            self._start_film_sound(self._bg_film_sound)
            self._bg_film_sound = None
            self._bg_film_heard = True
        clip.pump()
        return clip.surface if clip.playing else None

    def _stop_film_backdrop(self, keep_sound=False):
        clip = getattr(self, "_bg_film", None)
        if clip is not None:
            clip.close()
        self._bg_film = None
        self._bg_film_sound = None
        if not keep_sound and getattr(self, "_bg_film_heard", False):
            try:
                pygame.mixer.music.stop()                  # (skipped or closed before its end: the song stops with it)
            except Exception:
                log_exc("story._stop_film_backdrop")
        if not keep_sound:
            self._bg_film_heard = False
            self._bg_film_over = False

    def _reading_shade(self):
        if self._clip_shade is None:
            band = INTRO_TEXT_W + 120                          # the same shade and reading band as a still
            self._clip_shade = videoclip.make_shade(
                (BASE_WIDTH, BASE_HEIGHT), [(0, BASE_WIDTH, 70), ((BASE_WIDTH - band) // 2, band, 120)])
        return self._clip_shade

    def _tick_film(self, dt):
        clip = self._film
        if self.film_closing:
            return                                 # (the fade to the credits: the last picture stays)
        if clip is None or clip.failed:
            self._end_film()
            return
        if self.film_wait:
            self.film_wait_t += dt                 # waiting for a key or a button
            return
        if self._film_sound is not None:
            if not clip.ready:
                return                             # picture and sound start together
            self._start_film_sound(self._film_sound)
            self._film_sound = None
        self.film_t += dt
        clip.pump()
        if clip.ended:
            if (ss.FILMS.get(self.film_id) or {}).get("hold"):
                self.film_wait = True              # no loop: the last picture stays until a key / button is pressed
                self.film_wait_t = 0.0
            else:
                self._end_film()

    def _start_film_sound(self, path):
        snd = self.sounds
        volume = float(getattr(snd, "music_volume", 0.4) or 0.0) if snd is not None else 0.4
        try:
            pygame.mixer.music.stop()
            pygame.mixer.music.load(path)
            pygame.mixer.music.set_volume(max(0.0, min(1.0, volume)))
            pygame.mixer.music.play(0)
            if snd is not None:
                snd._current_music = "film"        # the menu theme must not come back over it
        except Exception:
            log_exc("story._start_film_sound")

    def _stop_film(self):
        if self._film is not None:
            self._film.close()
        self._film = None
        self._film_sound = None

    def _end_film(self):
        """The film is over, or skipped: it counts as seen, the journal keeps it, the music of the menus comes back. The
        first time, the film that follows it comes next (the songs of the concert); B / Esc skips one song."""
        film = self.film_id
        if self.ending and film == ss.ENDING_FILM:
            self._ending_to_credits()              # the music goes on, the last picture stays under the fade
            return
        self._stop_film()
        try:
            if pygame.mixer.get_init():
                pygame.mixer.music.stop()
        except Exception:
            log_exc("story._end_film")
        if self.sounds is not None and getattr(self.sounds, "_current_music", None) == "film":
            self.sounds._current_music = None      # the game starts the menu theme again
        nxt = ss.film_after(film) if film else None
        if film:
            first = not ss.film_seen(self.state, film)
            ss.mark_film_seen(self.state, film)
            self.save()
            if not first or (nxt and ss.film_seen(self.state, nxt)):
                nxt = None                         # (watched again from the journal: that film alone)
        self.film_id = None
        self.screen = "hub"
        self.pane = self.film_return
        self.zone = "slots"
        if nxt:
            self.start_film(nxt, back_to=self.film_return)     # the next song of the concert
        elif film and story_vn.scene_of_film(film):
            self.start_vn(story_vn.scene_of_film(film), back_to=self.film_return)   # the film of a visual novel scene

    # --- the visual novel: a picture, a text and the answers to choose from (story_vn.VN_SCENES) ---
    VN_FADE = 0.8                  # seconds of black fading away when the scene appears
    VN_CHOICE_DELAY = 0.6          # real time after the answer list becomes visible
    VN_TYPE_CPS = 52.0             # characters of the text shown per second

    def start_vn(self, scene_id, back_to="map"):
        """Show a scene of the visual novel. Answered already (watched again from the journal): the answer given is lit
        and nothing can change."""
        sc = story_vn.scene(scene_id)
        if sc is None:
            return False
        self.vn_id = scene_id
        pick = None if self.cheat_vn else story_vn.pick(self.state, scene_id)      # (VNOV: always told afresh)
        self.vn_review = pick is not None
        self.vn_pick = pick
        self.vn_order = story_vn.order(scene_id, shuffled=not self.vn_review)   # (watched again: the order of the list)
        self.vn_index = pick if pick is not None else self.vn_order[0]
        self.vn_phase = "ask"
        self.vn_choice_wait = self.VN_CHOICE_DELAY
        self.vn_page = 0
        self.vn_t = 0.0
        self.vn_return = back_to
        self.screen = "vn"
        return True

    def vn_pages(self):
        """The pages of the text on screen: the question of the scene, then (after the answer) the reaction to it."""
        sc = story_vn.scene(self.vn_id)
        if sc is None:
            return []
        if self.vn_phase == "end":                       # the ending of the visual novel, on the picture of its last scene
            return story_vn.ending_pages(self._vn_ending_state(), self.state.get("name"))
        if self.vn_phase == "react":
            key = story_vn.reaction(self.vn_id, self.vn_pick)
            return story_vn.pages(t(key)) if key else []
        return story_vn.pages(t(sc["text"]))

    def vn_typed(self):
        """How many characters of the page are on screen (the whole page once it has been typed)."""
        sc = story_vn.scene(self.vn_id) or {}
        return max(0, int((self.vn_t - self.VN_FADE) * self.VN_TYPE_CPS)) if sc else 0

    def _vn_page(self):
        pages = self.vn_pages()
        return pages[min(self.vn_page, len(pages) - 1)] if pages else []

    def vn_page_done(self):
        """The page on screen is complete."""
        return story_vn.scene(self.vn_id) is not None and self.vn_typed() >= story_vn.page_length(self._vn_page())

    def vn_last_page(self):
        return self.vn_page >= len(self.vn_pages()) - 1

    def vn_ready(self):
        """The last page of the text is complete: the answers can be chosen (or, after the answer, the scene closed)."""
        return self.vn_page_done() and self.vn_last_page()

    def _vn_react(self):
        """After the answer: what Lyra says to it (nothing for a scene without reactions)."""
        self.vn_phase = "react"
        self.vn_page = 0
        self.vn_t = self.VN_FADE
        if not self.vn_pages():
            self._vn_ending_or_end()

    def _vn_ending_or_end(self):
        """The last scene is over: its ending follows (the gift is paid once, nothing under the cheat VNOV)."""
        if story_vn.scene(self.vn_id).get("ending") and story_vn.ending_id(self._vn_ending_state()) is not None \
                and self.vn_phase != "end":
            self._vn_start_ending()
        else:
            self._end_vn()

    def _vn_ending_state(self):
        """The save the ending is worked out from. Under VNOV the answers given in this session count too (nothing is
        saved): a copy of the save, never the save itself."""
        if not self.cheat_vn:
            return self.state
        vn = story_vn.clean(self.state.get("vn"))
        vn["picks"].update(self.vn_cheat_picks)
        return dict(self.state, vn=vn)

    def _vn_start_ending(self):
        self.vn_phase = "end"
        self.vn_page = 0
        self.vn_t = self.VN_FADE
        self.vn_credit_delta = None
        if not self.cheat_vn:
            previous = self.state.get("credits", 0)
            if story_vn.tell_ending(self.state):        # the gift is paid once, up to the credit limit
                self.vn_credit_delta = self.state.get("credits", 0) - previous
            self.save()

    def start_vn_ending(self, back_to="map"):
        """Tell the ending alone (a save that answered the last scene before the endings existed)."""
        sid = story_vn.last_scene()
        if sid is None or story_vn.ending_id(self.state) is None or not self.start_vn(sid, back_to=back_to):
            return False
        self.vn_pick = story_vn.pick(self.state, sid)
        self.vn_review = True
        self._vn_start_ending()
        self.vn_t = 0.0                                  # (it fades in from black like a scene)
        return True

    def _vn_confirm(self):
        sc = story_vn.scene(self.vn_id)
        if sc is None:
            self._end_vn()
        elif not self.vn_page_done():                    # A shows the whole page at once
            self.vn_t = self.VN_FADE + story_vn.page_length(self._vn_page()) / self.VN_TYPE_CPS + 0.01
        elif not self.vn_last_page():
            self.vn_page += 1
            self.vn_t = self.VN_FADE
        elif self.vn_phase == "react":
            self._vn_ending_or_end()
        elif self.vn_phase == "end":
            self._vn_close_ending()
        elif self.vn_review:
            self._vn_react()
        elif self.vn_choice_wait > 0:
            return  # repeated confirms may reveal text, never immediately commit an answer
        elif self.cheat_vn:                              # VNOV: the answer is not kept, Lyra answers all the same
            self.vn_pick = self.vn_index
            self.vn_cheat_picks[self.vn_id] = self.vn_index
            self._vn_react()
        elif story_vn.choose(self.state, self.vn_id, self.vn_index, ss.story_wins(self.state)):
            self.save()
            self.vn_pick = self.vn_index
            self._vn_react()

    def _vn_close_ending(self):
        """The ending has been read: the two best ones go on with the concert of Lyra Voss (a scene with its film,
        story_state.CONCERT_SCENES); the others close the visual novel."""
        concert = ss.concert_of_ending(story_vn.ending_id(self._vn_ending_state()))
        back = self.vn_return
        self._end_vn()
        if concert:
            self.start_scene(concert, back_to=back)

    def _end_vn(self):
        self.vn_id = None
        self.screen = "hub"
        self.pane = self.vn_return
        self.zone = "slots"

    def _maybe_vn(self):
        """The concert is over and a scene of the visual novel was not told (a save made before it, or the game left
        in the middle): it comes now, with its film when that was not watched."""
        if self.state is None or self.screen not in ("hub",) or self.paint_mode or self.cheating:
            return
        if story_vn.ensure_marks(self.state, ss.story_wins(self.state)):
            self.save()
        sid = ss.vn_due(self.state)
        if not sid:
            if ss.vn_ending_due(self.state):
                self.start_vn_ending(back_to="map")      # (answered before the endings existed: told after the next mission)
            return
        film = story_vn.scene(sid).get("film")
        if not film or ss.film_seen(self.state, film):
            self.start_vn(sid, back_to="map")
        else:
            self.start_film(film, back_to="map")

    # --- Act 3: the choice of the hull that keeps the quantum anchor ---
    def _maybe_act3(self):
        """Act 2 is won and the hull is not chosen yet: the attack on Phobos is told (again), then the choice."""
        if self.state is not None and ss.act3_pending(self.state) and self.screen != "intro":
            self.start_scene(ss.ACT3_ATTACK, back_to="map")

    def open_choice(self):
        slots = self.state.get("slots") or []
        cur = slots[int(ss._num(self.state.get("selected_slot"), 0))] if slots else {}
        self.choice_index = ss.HULLS.index(cur.get("id")) if cur.get("id") in ss.HULLS else 0
        self.choice_ask = False
        self.del_yes = False
        self.screen = "choice"

    def _choice_confirm(self):
        if not self.choice_ask:
            self.choice_ask = True                       # "Keep the Shield? The Phenix will be lost." NO is lit
            self.del_yes = False
            return
        self.choice_ask = False
        if not self.del_yes:
            return
        hull = ss.HULLS[self.choice_index % len(ss.HULLS)]
        if ss.choose_act3_ship(self.state, hull):
            self.save()
            self.map_index = 0
            self.toast = t("story_act3_start")
            self.toast_kind = "info"
            self.start_scene(ss.loss_scene(hull), back_to="map")      # the other one is lost: told now

    def finish_scene(self, door=None):
        """The fade to black is done: the scene is over and the Adventure is back on its Extras paragraph."""
        if self.ending and door == "credits":
            self.finish_ending_scene()                   # the end of the film: the credits, not the Extras tab
            return
        self._end_intro()
        self.pane = "extras"
        if door in self.doors():
            self.extras_index = self.doors().index(door)

    def update(self, dt, scroll=0):
        """Time passes. `scroll` is the speed control of the intro: +1 faster (Down), -1 back (Up)."""
        self.anim_t += max(0.0, min(0.25, float(dt)))
        if self.screen == "first_help":
            self.first_help_t += max(0.0, min(0.25, float(dt)))
            return
        if self.screen == "film":
            self._tick_film(max(0.0, min(0.25, float(dt))))
            return
        if self.screen == "vn":
            was_ready = self.vn_ready()
            self.vn_t += max(0.0, min(0.25, float(dt)))
            if was_ready and self.vn_phase == "ask":
                self.vn_choice_wait = max(0.0, self.vn_choice_wait - max(0.0, min(0.25, float(dt))))
            return
        if self.screen == "hub":
            self._maybe_vn()                       # a scene of the visual novel comes back with the map, after a mission
        if self._film is not None:
            self._stop_film()
        if self.screen != "intro":
            if self._clip is not None:
                self._stop_clip()
            self._stop_voice()
            return
        dt = max(0.0, min(0.25, float(dt)))
        self.intro_t += dt
        self._tick_voice(dt)
        if scroll > 0:
            target = INTRO_FAST
        elif scroll < 0:
            target = -INTRO_BACK
        elif self._voice is not None or self._voice_expected():
            target = self._voice_scroll()    # the text follows the voice (before it starts, the text rises into place)
        elif self.intro_t >= INTRO_DELAY:
            target = INTRO_SPEED
        else:
            target = 0.0                  # the picture shows alone for a moment
        self.intro_speed += (target - self.intro_speed) * min(1.0, INTRO_EASE * dt)
        self.intro_pos += self.intro_speed * dt
        if self.intro_pos < 0.0:
            self.intro_pos = 0.0
            self.intro_speed = max(0.0, self.intro_speed)
        limit = getattr(self, "_intro_limit", None)
        if self._voice is not None:
            limit = None                  # the voice leads: the text goes up as far as the last line it says
        if limit is not None and self.intro_pos > limit:
            self.intro_pos = limit
            self.intro_speed = min(0.0, self.intro_speed)

    # --- the voice of the intro (story_state.intro_voice): the text is kept in step with it ---
    def _slide_voice(self):
        """The voice of the slide on screen, or None (no recording, another language, or no sound)."""
        if self.sounds is None or not getattr(self.sounds, "enabled", False) or getattr(self.sounds, "sfx_muted", False):
            return None
        try:
            key = (self.intro_slides[self.intro_index][1], get_lang())
        except (IndexError, TypeError):
            return None
        if key not in self._voice_found:
            self._voice_found[key] = ss.intro_voice(*key)
        return self._voice_found[key]

    def _voice_expected(self):
        """True from the moment the slide appears until its voice has started or has been given up."""
        return self._voice is None and not self._voice_given_up and self._slide_voice() is not None

    def _tick_voice(self, dt):
        if self._voice is not None:
            self._voice_t += dt
            if not self.sounds.narration_busy():
                self._voice_t = max(self._voice_t, self._voice["length"])
            return
        if self.intro_t < VOICE_DELAY or self._voice_given_up:
            return
        voice = self._slide_voice()
        if voice is None or not self.sounds.play_narration(voice["path"], VOICE_VOLUME):
            self._voice_given_up = True                    # no voice: the text goes at its own speed
            return
        self._voice = voice
        self._voice_t = self.intro_t - VOICE_DELAY          # (the frame that started it may be late)
        self._voice_curve = None

    def _stop_voice(self):
        if self.sounds is not None and self._voice is not None:
            try:
                self.sounds.stop_narration()
            except Exception:
                log_exc("story._stop_voice")
        self._voice = None
        self._voice_t = 0.0
        self._voice_curve = None
        self._voice_given_up = False

    def _voice_target(self, t, v):
        """Where the text should be (intro_pos, in px) `t` seconds after the slide appeared, the voice having spoken for `v`
        seconds (negative: it has not started)."""
        curve = self._voice_curve
        if curve:
            if v <= curve[0][0]:
                y = curve[0][1]
            elif v >= curve[-1][0]:
                y = curve[-1][1]
            else:
                y = curve[-1][1]
                for (t0, y0), (t1, y1) in zip(curve, curve[1:]):
                    if t0 <= v <= t1:
                        y = y0 + (y1 - y0) * ((v - t0) / (t1 - t0) if t1 > t0 else 1.0)
                        break
        else:
            y = 0.0
        x = max(0.0, min(1.0, t / VOICE_LEAD))
        length = self._voice["length"] if self._voice is not None else 1.0
        read_y = VOICE_READ_Y + (VOICE_READ_END_Y - VOICE_READ_Y) * max(0.0, min(1.0, v / max(1.0, length)))
        lead = (BASE_HEIGHT - read_y) * (1.0 - x * x * (3.0 - 2.0 * x))           # the text rises into place
        return max(0.0, BASE_HEIGHT - read_y + y - lead)

    def _voice_scroll(self):
        """The rising speed (px/s) that brings the text to where the voice is, a moment ahead."""
        v = (self._voice_t if self._voice is not None else self.intro_t - VOICE_DELAY) + VOICE_CATCH
        want = self._voice_target(self.intro_t + VOICE_CATCH, v)
        speed = (want - self.intro_pos) / VOICE_CATCH
        return max(-VOICE_MAX_SPEED, min(VOICE_MAX_SPEED, speed))

    def _make_voice_curve(self, key, spans, height):
        """[(second, y)]: the line being said, as a place in the tall text, from the marks of the recording."""
        voice = self._voice
        curve = []
        for line, start, end in voice["marks"]:
            span = spans.get(line)
            if span is None:
                continue
            curve.append((start, float(span[0])))
            curve.append((end, float(span[1])))
        if curve and curve[0][0] > 0.0:
            curve.insert(0, (0.0, curve[0][1]))
        return curve

    # --- save slots ---
    def open_slots(self):
        """Entry point of the Adventure menu: the list of the 4 save slots."""
        self.screen = "slots"
        self.col = 0
        self.msg = ""
        self.summaries = ss.all_summaries()
        self.sel = max(0, min(ss.SLOT_COUNT - 1, self.sel))

    def open_slot(self, slot_no):
        """Load slot 1..4 and go to its hangar (a missing file starts a fresh one)."""
        state = ss.load_state(ss.story_path(slot_no))
        self.state = state if state is not None else ss.default_state()
        self.slot_no = int(slot_no)
        self.cheat_unlock = False                 # loading a save always starts clean
        self.cheat_act2 = False
        self.cheat_end = False
        self.cheat_live = False
        self.cheat_phen = False
        self.ending = False
        self.cheat_buf = ""
        self.log_scroll = 0
        self.log_cursor = 0
        self.scene_id = None
        self.scene_launch = False
        slots = self.state.get("slots") or []
        cur = int(ss._num(self.state.get("selected_slot"), 0))
        if not (0 <= cur < len(slots) and slots[cur].get("owned")):
            self.state["selected_slot"] = 0       # never rest on a hull the pilot does not own yet
        self.screen = "hub"
        self.pane = "hangar"
        self.zone = "slots"
        self.paint_mode = False
        self.shop_index = 0
        self.focus_next()                         # the map opens on the mission to fly next
        self.toast = ""
        self.report = None
        story_feats.check(self.state)             # a save made before the Adventure page gets what it has earned
        self._maybe_act3()                        # Act 2 won and no hull chosen yet: the attack on Phobos
        self._maybe_vn()                          # the concert is over, the visual novel has not begun

    def save(self):
        if self.slot_no is None or self.cheating:
            return                                # a cheated adventure is never written (and earns nothing)
        try:
            ss.save_state(ss.story_path(self.slot_no), self.state)
        except Exception:
            log_exc("story.save")
        story_feats.check(self.state)             # the achievements of the Adventure page

    def _ensure_art(self):
        if self._loaded_img:
            return
        self._loaded_img = True
        mapping = {
            "shield": "sprites/player_ship_shield.png",
            "shield_red": "sprites/player_ship_shield.png",
            "shield_green": "sprites/player_ship_shield_green.png",
            "shield_violet": "sprites/player_ship_shield_violet.png",
            "phoenix": "sprites/player_ship.png",
            "phoenix_argent": "sprites/player_ship.png",
            "phoenix_blue": "sprites/player_ship_blue.png",
            "phoenix_gold": "sprites/player_ship_gold.png",
        }
        for key, rel in mapping.items():
            fp = asset_path(*rel.split("/"))
            try:
                raw = pygame.image.load(fp).convert_alpha()
                self._ships[key] = pygame.transform.smoothscale(raw, (150, 90))
                scale = PORTRAIT_H / max(1, raw.get_height())
                big = pygame.transform.smoothscale(
                    raw, (max(1, int(raw.get_width() * scale)), PORTRAIT_H))
                self._portraits[key] = big
                dim = big.copy()
                dim.fill(GREY_MULT, special_flags=pygame.BLEND_RGBA_MULT)     # same dimming as the ship select
                self._greyed[key] = dim
            except Exception:
                self._ships[key] = None

    def flag(self, name):
        return ss.flag(self.state, name)

    def _slot(self):
        return ss.selected_slot(self.state)

    def loadout(self, force_ship=None):
        """Hull the mission actually launches: the selected one (or the one the mission imposes)."""
        return ss.loadout(self.state, force_ship)

    @property
    def cheating(self):
        """A cheat code is on: nothing is written to the save until it is loaded again."""
        return bool(self.cheat_unlock or self.cheat_act2 or self.cheat_vn or self.cheat_end or self.cheat_live
                    or self.cheat_phen)

    def missions(self):
        """The missions of the map: those of the current act (every one under the UNLK cheat)."""
        return ss.visible_missions(self.state, self.cheat_unlock)

    def shop_rows(self):
        """Workshop rows of the selected hull."""
        return ss.shop_for(self.state)

    def focus_next(self):
        """Put the map cursor on the mission the map suggests (the first one that can be flown and is not won yet),
        or on the first row when there is none."""
        rows = self.missions()
        nxt = ss.next_mission(self.state, rows)
        self.map_index = next((i for i, m in enumerate(rows) if nxt is not None and m["id"] == nxt["id"]), 0)

    def _mission(self, index=None):
        i = self.map_index if index is None else index
        rows = self.missions()
        if 0 <= i < len(rows):
            return rows[i]
        return None

    def mission_open(self, mission):
        if self.cheat_unlock:
            return bool(mission)
        return ss.mission_open(self.state, mission)

    def mission_playable(self, mission):
        return ss.mission_playable(self.state, mission, cheat=self.cheat_unlock)

    # --- input: every screen answers to the same four calls ---
    def type_key(self, event):
        """Real keyboard while typing a name. True when the key was used."""
        if self.screen == "hub" and self.pane in ("map", "hangar"):
            ch = cheat_char(event)                # (the digits of 2222 / 3333 / NIX2 come from the physical key)
            if getattr(self, "_cheat_pane", None) != self.pane:
                self._cheat_pane = self.pane
                self.cheat_buf = ""               # a code is typed on one screen, not across two
            if ch:
                self.feed_cheat(ch)               # the letters still work as menu keys
            return False
        if self.screen != "name" or self.entry is None:
            return False
        if event.key == pygame.K_BACKSPACE:
            self.entry.backspace()
            self.msg = ""
            return True
        if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
            self._submit_name()      # Enter on the real keyboard means "OK"
            return True
        ch = getattr(event, "unicode", "")
        if ch and ch.isprintable():
            self.entry.type_char(ch)
            self.msg = ""
            return True
        return False

    CHEAT_PANE = {CHEAT_UNLOCK: "map", CHEAT_ACT2: "map", CHEAT_ACT3: "map", CHEAT_FINE: "map", CHEAT_NIX: "hangar",
                  CHEAT_LIVE: "map", CHEAT_PHEN: "map"}

    def _apply_pending_cheats(self):
        """The story codes typed on the high-score screen (see Game._feed_cheat) take effect once a slot is open, as if they
        were typed on the screen they belong to."""
        codes, self.pending_cheats = list(self.pending_cheats), []
        for code in codes:
            if self.screen == "intro" and code != CHEAT_FINE:
                continue                           # (the story of a new pilot is being told: the code waits no more)
            self.pane = self.CHEAT_PANE[code]
            self.cheat_buf = ""
            for ch in code:
                self.feed_cheat(ch)
        self.cheat_buf = ""

    def feed_cheat(self, ch):
        """Secret code typed on the mission map. Returns True when UNLK was just completed."""
        self.cheat_buf = (self.cheat_buf + str(ch).upper())[-max(len(CHEAT_UNLOCK), len(CHEAT_ACT2), len(CHEAT_NIX),
                                                                    len(CHEAT_FINE)):]
        if self.cheat_buf in (CHEAT_LIVE, CHEAT_PHEN) and self.pane in ("map", "hangar"):
            live = self.cheat_buf == CHEAT_LIVE
            self.cheat_buf = ""
            if live:
                self.cheat_live = True            # (src/game.py, _begin_adventure: every mission flown from now on)
            else:
                self.cheat_phen = True
            self.toast = t("cheat_live" if live else "cheat_phen")
            self.toast_kind = "special"
            return True
        if self.cheat_buf == CHEAT_FINE and self.pane == "map" and self.screen == "hub":
            self.cheat_buf = ""
            self.cheat_end = True                 # nothing is saved any more
            self.toast = t("story_cheat_fine")
            self.toast_kind = "special"
            self.start_ending()
            return True
        if self.cheat_buf == CHEAT_ACT3 and self.pane == "map":
            self.cheat_buf = ""
            if int(ss._num(self.state.get("act"), 1)) < 3:
                ss.jump_to_act3(self.state)
            self.cheat_act2 = True                # nothing is saved any more
            self.map_index = 0
            self.toast = t("story_cheat_act3")
            self.toast_kind = "special"
            self._maybe_act3()                    # the attack on Phobos is told now
            return True
        if self.cheat_buf == CHEAT_NIX and self.pane == "hangar":
            self.cheat_buf = ""
            ss.grant_phenix(self.state)
            self.cheat_act2 = True                # nothing is saved any more
            self.map_index = 0
            self.toast = t("story_cheat_nix")
            self.toast_kind = "special"
            return True
        if self.cheat_buf == CHEAT_ACT2 and self.pane == "map":
            self.cheat_buf = ""
            if int(ss._num(self.state.get("act"), 1)) < 2:
                ss.jump_to_act2(self.state)
            self.cheat_act2 = True
            self.map_index = 0                    # the Act 2 map is a different list
            self.toast = t("story_cheat_act2")
            self.toast_kind = "special"
            return True
        if self.cheat_buf == CHEAT_UNLOCK and not self.cheat_unlock and self.pane == "map":
            here = self._mission()
            self.cheat_unlock = True
            self.cheat_buf = ""
            if here is not None:                  # the list now holds every mission: stay on the same one
                ids = [m["id"] for m in self.missions()]
                self.map_index = ids.index(here["id"]) if here["id"] in ids else 0
            self.toast = t("story_cheat_on")
            self.toast_kind = "special"
            return True
        return False

    def _submit_name(self):
        if not self.entry.name:
            self.msg = t("story_name_empty")
            return
        self.new_name = self.entry.name
        self.mode_index = ss.MODES.index(ss.DEFAULT_MODE)       # Normal is lit first
        self.screen = "mode"
        self.msg = ""

    def key_delete(self):
        """Delete key on the slot list: ask to delete the slot under the cursor."""
        if self.screen == "slots" and self._summary().get("status") != "missing":
            self.col = 1
            self.confirm()

    def _summary(self):
        if 0 <= self.sel < len(self.summaries):
            return self.summaries[self.sel]
        return {"status": "missing"}

    def nav_h(self, direction):
        if self.screen == "hub":
            return self._hub_nav_h(direction)
        if self.screen == "slots":
            self.msg = ""
            self.col = max(0, min(1, self.col + direction)) if self._summary().get("status") != "missing" else 0
        elif self.screen in ("delete", "leave"):
            self.del_yes = direction > 0
        elif self.screen == "lander_pick":
            self._lander_move(direction)
        elif self.screen == "choice":
            if self.choice_ask:
                self.del_yes = direction > 0
            else:
                self.choice_index = max(0, min(len(ss.HULLS) - 1, self.choice_index + (1 if direction > 0 else -1)))
        elif self.screen == "name":
            self.entry.move(1 if direction > 0 else -1, 0)
            self.msg = ""
        elif self.screen == "mode":
            self.mode_index = max(0, min(len(ss.MODES) - 1, self.mode_index + (1 if direction > 0 else -1)))

    def nav_v(self, direction):
        if self.screen == "hub":
            return self._hub_nav_v(direction)
        if self.screen == "slots":
            self.msg = ""
            self.sel = max(0, min(ss.SLOT_COUNT - 1, self.sel + direction))
            if self._summary().get("status") == "missing":
                self.col = 0
        elif self.screen in ("delete", "leave"):
            self.del_yes = direction > 0
        elif self.screen == "vn":
            sc = story_vn.scene(self.vn_id)
            if sc is not None and self.vn_ready() and not self.vn_review and self.vn_phase == "ask":
                pos = self.vn_order.index(self.vn_index) if self.vn_index in self.vn_order else 0
                pos = max(0, min(len(self.vn_order) - 1, pos + (1 if direction > 0 else -1)))
                self.vn_index = self.vn_order[pos]
        elif self.screen == "lander_pick":
            self._lander_move(direction)
        elif self.screen == "name":
            self.entry.move(0, 1 if direction > 0 else -1)
        elif self.screen == "mode":
            self.mode_index = max(0, min(len(ss.MODES) - 1, self.mode_index + (1 if direction > 0 else -1)))

    def confirm(self):
        """Hub: shop buy, or a launch spec when a map node is confirmed. Other screens: None."""
        if self.screen == "hub":
            if self.paint_mode:
                self._paint_confirm()
                return None
            return self._hub_confirm()
        if self.screen == "slots":
            info = self._summary()
            if self.col == 1 and info.get("status") != "missing":
                self.screen = "delete"
                self.del_yes = False
            elif info.get("status") == "missing":
                self.entry = ss.NameEntry()
                self.screen = "name"
                self.msg = ""
            elif info.get("status") == "damaged":
                self.msg = t("story_slot_damaged_msg")
            elif info.get("fallen"):
                self.msg = t("story_slot_fallen_msg")
            else:
                self.open_slot(self.sel + 1)
                self._maybe_intro()
                self._apply_pending_cheats()
        elif self.screen == "first_help":
            if self.first_help_t >= 0.5 and self.first_help_spec is not None:
                spec = self.first_help_spec
                self.first_help_spec = None
                self.screen = "hub"
                return dict(spec, first_help_read=True)
        elif self.screen == "intro":
            return self._intro_next()
        elif self.screen == "choice":
            self._choice_confirm()
        elif self.screen == "lander_pick":
            return self._lander_confirm()
        elif self.screen == "vn":
            self._vn_confirm()
        elif self.screen == "film":
            self.press()                                 # (a film that waits for a key; A does nothing in the others)
        elif self.screen == "delete":
            if self.del_yes:
                ss.delete_slot(self.sel + 1)
                self.open_slots()
            else:
                self.screen = "slots"
        elif self.screen == "leave":
            self.screen = "slots"                        # whatever the answer, the slot list is what is left behind
            if self.del_yes:
                self.del_yes = False
                return {"leave": True}                   # the game goes back to its main menu
        elif self.screen == "name":
            res = self.entry.press()
            if res == "ok":
                self._submit_name()
            elif res == "empty":
                self.msg = t("story_name_empty")
            else:
                self.msg = ""
        elif self.screen == "mode":
            slot = self.sel + 1
            ss.create_slot(slot, self.new_name, ss.MODES[self.mode_index])
            self.open_slot(slot)
            self.start_intro(back_to="map")
        return None

    def back(self):
        """B / Esc. Always handled here: on the slot list it asks whether to leave the Adventure (the answer comes
        back from confirm() as {"leave": True}); B / Esc on that question cancels it."""
        if self.screen == "first_help":
            self.first_help_spec = None
            self.screen = "hub"
            self.pane = "map"
        elif self.screen == "lander_pick":
            self.screen = "hub"                          # nothing is launched
        elif self.screen == "slots":
            self.screen = "leave"
            self.del_yes = False                         # NO is lit: a second B / Esc does not leave by accident
            self.msg = ""
        elif self.screen == "hub":
            if self.paint_mode:
                self.paint_mode = False                  # B closes the paint shop, nothing is spent
                return True
            self.open_slots()
        elif self.screen in ("delete", "leave", "name"):
            self.screen = "slots"
            self.msg = ""
        elif self.screen == "mode":
            self.screen = "name"
        elif self.screen == "choice":
            self.choice_ask = False                      # the choice itself cannot be skipped
        elif self.screen == "vn":
            if self.vn_review:
                self._end_vn()                           # watched again: B / Esc closes it
            elif not self.vn_ready() or self.vn_phase in ("react", "end"):
                self._vn_confirm()                       # the answer cannot be skipped: B only shows the text (next page)
        elif self.screen == "film":
            self._end_film()                             # B / Esc: the film is skipped (A does nothing: no accident)
        elif self.screen == "intro":
            if self.scene_door:
                if not self.scene_closing:       # skipped: the same way out as at the end (the scene counts as seen)
                    self.scene_closing = True
                    self._door_request = {"door": self.scene_door, "scene": True}
            else:
                launch = self.scene_launch
                self._end_intro()
                if launch:
                    self._launch_request = self._launch_selected()      # skipping the scene is not cancelling the sortie
        else:
            return False
        return True

    # --- hub input ---
    def _hub_nav_h(self, direction):
        """Left / right. Slots when hangar+slots, else change pane."""
        if self.paint_mode:
            n = len(ss.paint_tints(self.state))
            self.paint_choice = (self.paint_choice + direction) % n
            return
        if self.pane == "hangar" and self.zone == "slots":
            slots = self.state["slots"]
            cur = int(self.state.get("selected_slot", 0))
            nxt = max(0, min(len(slots) - 1, cur + direction))
            if nxt != cur and slots[nxt].get("owned"):
                self.state["selected_slot"] = nxt
                return
        idx = PANES.index(self.pane)
        self.paint_mode = False
        self.pane = PANES[max(0, min(len(PANES) - 1, idx + direction))]
        self.zone = "slots"
        self.toast = ""

    def replay_entries(self):
        """The journal lines that replay a story scene: the intro first, then each scene seen."""
        return [e for e in self.log_entries() if _is_replay(e)]

    def story_entries(self):
        """The journal lines that tell what happened (the replay lines are shown apart, above them)."""
        return [e for e in self.log_entries() if not _is_replay(e)]

    def log_entries(self):
        """The journal as a list: first the story intro (always there), then what happened."""
        return ss.journal_entries(self.state, cheat_vn=self.cheat_vn)

    def _hub_nav_v(self, direction):
        if self.paint_mode:
            return
        if self.pane == "map":
            self.map_index = max(0, min(len(self.missions()) - 1, self.map_index + direction))
            self.toast = ""
            return
        if self.pane == "log":
            # only the replay lines at the top (the intro, then the scenes seen) can be selected: Down goes
            # through them, then scrolls the rest; Up scrolls back first, then goes up through them
            top = max(0, len(self.story_entries()) - LOG_STORY_ROWS)
            last = len(self.replay_entries()) - 1
            if direction > 0 and self.log_cursor < last:
                self.log_cursor += 1
            elif direction < 0 and self.log_scroll == 0 and self.log_cursor > 0:
                self.log_cursor -= 1
            else:
                self.log_scroll = max(0, min(top, self.log_scroll + direction))
            return
        if self.pane == "extras":
            self.extras_index = max(0, min(len(self.doors()) - 1, self.extras_index + direction))
            return
        if self.pane == "bestiary":
            n = len(ss.bestiary_entries(self.state))
            self.best_index = max(0, min(max(0, n - 1), self.best_index + direction))
            return
        if self.pane != "hangar":
            return
        if self.zone == "slots" and direction > 0:
            self.zone = "shop"
            self.shop_index = 0
            return
        if self.zone == "shop" and direction < 0 and self.shop_index == 0:
            self.zone = "slots"
            return
        if self.zone == "shop":
            self.shop_index = max(0, min(len(self.shop_rows()) - 1, self.shop_index + direction))

    def page_v(self, direction):
        """Page up / Page down (LB / RB on the pad): a page of the list at once, on the mission map and in the journal. With
        less than a page left (or in all) the cursor goes to the very end."""
        if self.screen != "hub" or self.paint_mode:
            return
        direction = 1 if direction > 0 else -1
        if self.pane == "map":
            page = max(1, int(getattr(self, "map_page", 0) or 0))
            last = len(self.missions()) - 1
            self.map_index = max(0, min(last, self.map_index + direction * page))
            self.toast = ""
        elif self.pane == "log":
            top = max(0, len(self.story_entries()) - LOG_STORY_ROWS)
            last = len(self.replay_entries()) - 1
            if direction > 0:
                if self.log_cursor < last:
                    self.log_cursor = min(last, self.log_cursor + LOG_REPLAY_ROWS)
                else:
                    self.log_scroll = min(top, self.log_scroll + LOG_STORY_ROWS)
            else:
                if self.log_scroll > 0:
                    self.log_scroll = max(0, self.log_scroll - LOG_STORY_ROWS)
                else:
                    self.log_cursor = max(0, self.log_cursor - LOG_REPLAY_ROWS)

    def _hub_confirm(self):
        """Shop buy, or a launch spec dict when a map node is confirmed."""
        if self.pane == "map":
            mission = self._mission()
            if mission and mission.get("ending") and self.mission_playable(mission):
                self.start_ending()                   # no sortie: the scene, the film "theend", the credits
                return None
            if (self.mission_playable(mission) and ss.scene_of(mission["id"])
                    and not ss.scene_seen(self.state, mission["id"])):
                self.start_scene(mission["id"], back_to="map", launch=True)       # the story comes first
                return None
            if mission and mission.get("lander") and not mission.get("body") and self.mission_playable(mission):
                self.lander_index = 0                 # BONUS FINAL - Lunar Lander: the setting is chosen first
                self.screen = "lander_pick"
                self.pick_for = "lander"
                self.pick_load = "lander"             # (the Game shows a loading bar while the first picture is made, then
                return None                           # the other four are made in the background: Game._load_pick_menu)
            if mission and mission.get("scramble") and not mission.get("body") and self.mission_playable(mission):
                self.lander_index = 0                 # BONUS FINAL - Scramble: the same choice of the setting (the same five)
                self.screen = "lander_pick"
                self.pick_for = "scramble"
                self.pick_load = "scramble"           # (the same loading bar: Game._load_pick_menu)
                return None
            if mission and mission.get("swarm_bonus") and self.mission_playable(mission):
                self.lander_index = 0                 # BONUS FINAL - Nuée: who flies is chosen first (swarm_bonus.VARIANTS)
                self.screen = "lander_pick"
                self.pick_for = "swarm"
                self.pick_load = "swarm"
                return None
            if mission and mission.get("spacewar") and not mission.get("planet") and self.mission_playable(mission):
                self.lander_index = 0                 # BONUS FINAL - Space War: the gas giant is chosen first
                self.screen = "lander_pick"
                self.pick_for = "spacewar"
                self.pick_load = "spacewar"
                return None
            return self._launch_selected()
        if self.pane == "extras":
            doors = self.doors()
            door = doors[max(0, min(len(doors) - 1, self.extras_index))]
            if door == BAR_DOOR and self.bar_due():
                # the first time the Phobos bar is opened (it is only there with the Add-On) its scene is told first
                self.start_scene(ss.BAR_SCENE, back_to="extras", door=BAR_DOOR)
                return None
            return {"door": door}   # the game opens the screen and brings us back here
        if self.pane == "log":
            replay = self.replay_entries()
            entry = replay[max(0, min(len(replay) - 1, self.log_cursor))]
            if entry.get("scene"):
                self.start_scene(entry["scene"], back_to="log")       # watch a scene again
            elif entry.get("film"):
                self.start_film(entry["film"], back_to="log")         # a film again (the concert)
            elif entry.get("vn"):
                self.start_vn(entry["vn"], back_to="log")             # a scene of the visual novel again
            else:
                self.start_intro(back_to="log")          # watch the introduction again
            return None
        if self.pane != "hangar" or self.zone != "shop":
            return None
        rows = self.shop_rows()
        row = rows[max(0, min(len(rows) - 1, self.shop_index))]
        if row[0] == "paint":
            self._open_paint()
            return None
        self._buy(row)
        return None

    def take_sounds(self):
        """The sounds asked for since the last call (names known to the Sounds object), then forgotten."""
        out, self.sound_events = self.sound_events, []
        return out

    def _open_paint(self):
        """The paint shop row: opens the colour choice when a change is waiting."""
        if not ss.paint_state(self.state)["token"]:
            self.toast = t("story_paint_locked")
            self.toast_kind = "danger"
            return
        if not ss.paint_affordable(self.state):
            hull = (ss.paint_target(self.state) or {}).get("id") or "shield"        # (the Shield, or the hull kept in Act 3)
            self.toast = t("story_paint_poor").format(pts=ss.paint_cost(self.state), ship=t("ship_" + hull).title())
            self.toast_kind = "danger"
            return
        tints = ss.paint_tints(self.state)
        self.paint_choice = tints.index(ss.worn_tint(self.state))
        self.paint_mode = True
        self.toast = ""

    def _paint_confirm(self):
        """A on the colour choice: wear it (spends the change) or, if it is the current colour, just close."""
        tints = ss.paint_tints(self.state)
        tint = tints[self.paint_choice % len(tints)]
        if ss.paint_change(self.state, tint):
            self.save()
            self.toast = t("story_paint_done")
            self.toast_kind = "reward"
            self.sound_events.append("paint_fanfare")            # trumpets for the new colour
        self.paint_mode = False

    # --- BONUS FINAL - Lunar Lander / Scramble / Space War: the choice of the setting (or of the planet) ---
    def _pick_kind(self):
        return getattr(self, "pick_for", "lander")

    def _pick_order(self):
        """The rows of the pick menu: the five Lander/Scramble settings, the four Space War planets, or the five versions
        of BONUS FINAL - Nuée."""
        if self._pick_kind() == "spacewar":
            return spacewar.MENU_ORDER
        if self._pick_kind() == "swarm":
            return swarm_bonus.VARIANTS
        return lander.MENU_ORDER

    def _lander_move(self, direction):
        n = len(self._pick_order())
        self.lander_index = (self.lander_index + (1 if direction > 0 else -1)) % n

    def _lander_confirm(self):
        """The setting or the planet is chosen: the launch spec of the mission, with it."""
        self.screen = "hub"
        key = self._pick_order()[self.lander_index % len(self._pick_order())]
        if self._pick_kind() == "spacewar":
            return self._launch_selected(planet=key)
        if self._pick_kind() == "swarm":
            return self._launch_selected(variant=key)
        return self._launch_selected(body=key)

    def _pick_scramble(self):
        return self.screen == "lander_pick" and self._pick_kind() == "scramble"

    def _pick_spacewar(self):
        return self.screen == "lander_pick" and self._pick_kind() == "spacewar"

    def show_first_help(self, spec):
        """A quiet briefing before the first flight; no combat or timers run."""
        self.first_help_spec = dict(spec)
        self.first_help_t = 0.0
        self.screen = "first_help"

    def _draw_first_help(self, surface, font, small):
        import help_screen
        if not hasattr(self, "_training_sky"):
            self._training_sky = _night_sky()
        surface.blit(self._training_sky, (0,0))
        surface.blit(menu_art.horizon(False), (0,0))
        cx = BASE_WIDTH//2
        title = t("story_m_sortie")
        menu_art.rule(surface, 138, font.size(title)[0])
        _text(surface, font, title, menu_ui.TITLE, 138, centerx=cx)
        lines = [_wrap_nb(small,line,948) for line in help_screen.help_lines("story_first_help")]
        step = small.get_linesize()+10
        height = sum(len(group)*step+24 for group in lines)
        y = 356-height//2
        for i,group in enumerate(lines):
            panel = pygame.Rect(94,y,1092,len(group)*step+12)
            menu_ui.panel(surface,panel,alpha=236)
            menu_art.glyph(surface, "play" if i==0 else "options", 136, panel.centery, art.ICE)
            for j,wrapped in enumerate(group):
                _text(surface, small, wrapped, menu_ui.TEXT, panel.y+6+step//2+j*step, left=178)
            y = panel.bottom+12

    def _launch_selected(self, body=None, planet=None, variant=None):
        mission = self._mission()
        if not self.mission_playable(mission):
            return None
        ship = mission.get("ship")
        if mission.get("needs_reactor"):
            ship = ss.reactor_hull(self.state)        # the VIP rescue: a hull with its two-dimensional reactor
        spec = {
            "launch": True,
            "id": mission["id"],
            "title": mission["title"],
            "content": int(mission["content"]),
            "speed": float(mission.get("speed") or 1.0),
            "dome": bool(self.loadout(ship).get("dome")),
            "items": story_items.installed(self.state),       # bought in the hangar: they work in this mission only
        }
        if mission.get("guardians_at"):
            spec["guardians_at"] = {int(k): int(v) for k, v in mission["guardians_at"].items()}   # Guardians in a wave
        for key in ("volley", "birds_keep", "alpha_at"):
            if mission.get(key):
                spec[key] = mission[key]            # the Guardians fire together / fewer birds / the Alpha (src/guardian.py)
        if mission.get("spacewar"):
            chosen = mission.get("planet") or planet
            if chosen not in spacewar.PLANETS:
                chosen = "jupiter"
            spec.update(spacewar=True, items=[],                    # (src/spacewar.py: the plasma is useless, only the torpedoes)
                        planet=chosen)                             # (the planet in the middle: Jupiter, Saturn, Uranus, Neptune)
            if mission.get("sw_levels"):
                spec["sw_levels"] = [list(lv) for lv in mission["sw_levels"]]   # the Sentinelle missions: their own levels
            if mission.get("endless"):
                spec.update(endless=True, level=1)    # BONUS FINAL - Space War: level after level until the ship is lost
        if mission.get("lander"):
            spec.update(lander=True, items=[])                       # (src/lander.py)
            if mission.get("fuel"):
                spec["fuel"] = float(mission["fuel"])               # a landing: its own tank
            body = mission.get("body") or body                      # (a landing has its own setting, no menu)
            if body in lander.BODIES:
                spec["body"] = body                   # the setting chosen in the menu (else drawn at random)
            if mission.get("endless"):
                spec.update(endless=True, level=1)    # BONUS FINAL - Lunar Lander: landing after landing until out of fuel
        if mission.get("scramble"):
            spec.update(scramble=True, items=[])                     # (src/scramble.py)
            if mission.get("raid"):
                spec["raid"] = int(mission["raid"])                 # a raid: its level of difficulty (scramble.LEVELS)
            body = mission.get("body") or body                      # (a raid flies over its own setting, no menu)
            if body in lander.BODIES:
                spec["body"] = body                   # the setting chosen in the menu (else drawn at random)
            if mission.get("endless"):
                spec.update(endless=True, level=1)    # BONUS FINAL - Scramble: course after course until the last life
        if mission.get("wingman"):
            spec["wingman"] = mission["wingman"]             # Sacha flies with the ship (src/wingman.py)...
            spec["wingman_skill"] = int(mission.get("wingman_skill") or 1)     # ... better and better (wingman.SKILLS)
        owned = ss.module_spec(self.state, mission)
        if owned:
            spec["modules"] = owned                  # the escort modules in working order fly with the ship (src/gyro.py)
        if ss.has_coating(self.state):
            spec["reflect"] = True                    # the coating is laid (workshop): the dome and the Phenix form stop the lasers
        if ss.missile_ready(self.state) and not mission.get("scramble") and not mission.get("lander"):
            # (nothing to shoot in a landing: no missile, no reminder)
            spec["antimatter"] = True                 # the launcher is bought and a missile is held: one in this mission
        if ship:
            spec["ship"] = ship                       # a mission that imposes its hull
        waves = ss.mission_waves(mission)
        if waves:
            spec["waves"] = waves                 # several waves in a row, at the speed of their level
        if mission.get("hunt"):
            level = ss.hunt_level(self.state, mission["id"])
            spec["level"] = level
            if level > 1:                         # a won sortie comes back faster, like the next arcade cycle
                spec["waves"] = [ss.hunt_stage(mission, level)]
            if mission.get("hunt_guardians"):
                spec["guardians_each"] = ss.hunt_guardians(level)     # Bestiaire VI: Guardians with every wave
        if ss.is_paint(mission):
            spec["level"] = ss.invader_level(self.state, mission)
            spec["invaders"] = True               # a Space Invaders grid, three levels harder each pass
        if mission.get("hud_title"):
            spec["hud_title"] = mission["hud_title"]          # a shorter name for the top of the screen
        if mission.get("galaga"):
            spec["galaga"] = True                 # waves in chains like Namco's Galaga (src/galaga.py)
            spec["stage"] = int(mission.get("stage") or ss.GALAGA_STAGE)
            if mission.get("fire_mult"):
                spec["fire_mult"] = float(mission["fire_mult"])    # the birds shoot more (the Phenix version)
        if mission.get("reactor"):
            spec["reactor"] = mission["reactor"]      # the hull whose reactor falls in this mission, once
        if mission.get("drop"):
            spec["drop"] = mission["drop"]            # the item that falls once in this BONUS mission (the Singularity Core)
        if mission.get("asteroids"):
            spec["asteroids"] = True                  # the Asteroids level (src/asteroids.py)
            spec["target"] = int(mission.get("target") or 40)
            if mission.get("endless"):
                spec["endless"] = True                # BONUS - Asteroids: level after level until the ship is lost
                spec["level"] = 1
        if mission.get("endless_guardians"):
            spec.update(endless=True, endless_guardians=True, waves=[1], level=1)   # BONUS FINAL - Gardiens: level 1, 2, 3...
        if mission.get("escort"):
            spec["escort"] = True                 # the VIP rescue: the cruise ship to bring across (src/escort.py)
            spec["stage"] = int(mission.get("stage") or 6)
        if mission.get("swarm"):
            spec["swarm"] = True                  # the four enemies together, replaced as they fall
            spec["stage"] = int(mission.get("stage") or 11)
            if mission.get("swarm_screens") is not None:
                spec["swarm_screens"] = float(mission["swarm_screens"])    # a smaller swarm
            if mission.get("swarm_kinds"):
                spec["swarm_kinds"] = [list(k) for k in mission["swarm_kinds"]]   # the kinds of each wave
            if mission.get("swarm_crowd") is not None:
                spec["swarm_crowd"] = float(mission["swarm_crowd"])      # more enemies on screen at once
            if mission.get("swarm_boost"):
                spec["swarm_boost"] = {int(w): {int(k): float(f) for k, f in kf.items()}     # more of one kind in a wave
                                       for w, kf in mission["swarm_boost"].items()}
        if mission.get("guardians_wave"):
            spec["guardians_wave"] = {int(k): int(v) for k, v in mission["guardians_wave"].items()}   # by wave
        if mission.get("swarm_bonus"):
            swarm_bonus.launch_spec(spec, variant)   # BONUS FINAL - Nuée: endless, and who flies (src/swarm_bonus.py)
        return spec

    def apply_result(self, mission_id, score, cleared, kills=None, loot=None, used=None, flawless=False, best_key=None,
                     records=None, pay=None):
        """End of a mission: credits, penalty or fall (see story_state.record_result). `loot` is the item caught
        during the mission, `used` the items that were installed for it; `flawless`: no life was lost."""
        had_missile = ss.has_antimatter(self.state)
        previous = int(self.state.get("credits", 0))
        res = ss.record_result(self.state, mission_id, score, cleared, kills, loot=loot, used=used, best_key=best_key,
                               records=records, pay=pay)
        if res["cleared"] and flawless and not self.cheating:
            story_feats.note_flawless()
            if mission_id == "final_5":
                story_feats.note_untouchable()          # Triton, not a scratch
        if res["cleared"]:
            self.toast = t("story_clear").format(pts=res["score"])
            self.toast_kind = "success"
            fought = ss.mission_by_id(mission_id) or {}
            if fought.get("endless"):
                self.toast = t("story_ast_end").format(pts=res["score"])       # BONUS - Asteroids: the run is over
                if res.get("best"):
                    self.toast += "   " + t("story_ast_new_best")
                    self.toast_kind = "reward"
            if not fought.get("hunt") and not fought.get("endless"):
                self.focus_next()                    # a story mission is won once: the cursor goes on to the next one
            if res.get("act"):
                self.focus_next()                    # a new act has a new map
                self.toast = t("story_act_start").format(n=res["act"])
                self.toast_kind = "info"
            if res.get("paint"):
                self.toast = t("story_paint_done_series")
                self.toast_kind = "reward"
            if res.get("hull") == "phoenix":
                self.toast = t("story_phenix_gift")
                self.toast_kind = "reward"
            if res.get("opened"):
                gift = self.toast if res.get("hull") == "phoenix" else ""     # the Phenix comes with its own BONUS mission
                self.toast = (gift + "   " if gift else "") + t("story_bonus_open")
                self.toast_kind = "reward"
            if res.get("reward"):
                self.toast = t("story_reward").format(pts=res["reward"])     # the parts salvaged from the wreck
                self.toast_kind = "gain"
            if ss.has_antimatter(self.state) and not had_missile:
                keys = bindings.current.keys(bindings.KB2, "missile")       # Silent Sentinels IV: the antimatter missile
                self.toast = t("story_missile_unlocked").format(key=bindings.key_label(keys[0], t) if keys else "—")
                self.toast_kind = "reward"
        elif res.get("no_item"):
            self.toast = t("story_item_missed").format(name=t("item_%s_name" % res["no_item"]))
            self.toast_kind = "info"                 # the BONUS item was not caught: no gain, no loss
        elif res["fallen"]:
            self.toast = t("story_fell_msg").format(name=self.state.get("name") or "")
            self.toast_kind = "danger"
        elif res["lost"]:
            self.toast = t("story_fail_pen").format(pts=res["lost"])
            self.toast_kind = "danger"
        else:
            self.toast = t("story_fail_none")
            self.toast_kind = "danger"
        if res.get("reactor_lost") and not res["fallen"]:
            self.toast += "   " + t("story_reactor_lost")
        if res.get("part"):
            self.toast += "   " + t("story_part_" + res["part"])
            self.toast_kind = "reward"
        if res.get("loot") and not res["fallen"]:
            self.toast += "   " + t("story_item_found").format(name=t("item_%s_name" % res["loot"]))
            if self.toast_kind != "danger":
                self.toast_kind = "gain"
        mission = ss.mission_by_id(mission_id) or {}
        self.report = outcome.Report(mission.get("title","story"), max(0,int(score or 0)), previous,
                                      int(self.state.get("credits",0)), res, self.toast)
        self.pane = "map"
        self.save()
        if res["fallen"]:
            self._show_fall()
        elif res.get("act3"):
            self._maybe_act3()                       # Phobos is attacked: the scene, then the choice of the hull
        elif res.get("epilogue") and res.get("first"):
            self.start_scene(ss.EPILOGUE, back_to="map")       # the end of the Adventure
        elif res.get("win_scene") and res.get("first"):
            self.start_scene(res["win_scene"], back_to="map")  # who was on board (the VIP rescue)

    def _show_fall(self):
        """A fallen Veteran goes back to the slot list, where the save is now a memorial."""
        msg = self.toast
        self.open_slots()
        self.msg = msg

    def resume(self, slot_no, toast="", pane="map", toast_kind="info"):
        """Back from a mission in a new Game object: reload the slot from disk."""
        self.open_slot(slot_no)
        if self.state.get("fallen"):
            self.toast = toast
            self.toast_kind = toast_kind
            self._show_fall()
        else:
            self.pane = pane
            self.toast = toast
            self.toast_kind = toast_kind

    def lose_module(self):
        """An escort module destroyed in a mission: one less in working order, written at once (leaving the mission does not
        give it back)."""
        if ss.lose_module(self.state):
            self.save()

    def use_missile(self):
        """A missile left in a mission: one less in the hangar, written at once (leaving the mission does not give it back)."""
        if ss.use_missile(self.state):
            self.save()

    def _buy(self, row):
        hidden = [m for m in ss.MISSIONS if m.get("secret") and not ss.mission_open(self.state, m)]
        if not ss.buy(self.state, row[0]):
            return False
        if any(ss.mission_open(self.state, m) and ss.mission_in_act(m, self.state.get("act")) for m in hidden):
            self.toast = t("story_bonus_open")               # a reactor installed opens the VIP rescue
            self.toast_kind = "reward"
        if ss.item_of(row[0]) or row[0] in ss.MISSILE_ROWS:
            self.sound_events.append("1up")                  # a loot item is installed for the next mission (or a missile loaded)
        elif not self.cheating:
            story_feats.note_upgrade()                       # a workshop upgrade (achievement "Mécano")
        self.save()
        return True

    def _module_desc(self):
        """The line under the workshop rows of the escort modules: what they do, and the bonuses won."""
        parts = ss.module_parts(self.state)
        text = t("story_desc_module")
        if "bonus_armour" in parts:
            text += "  " + t("story_desc_module_armour")
        if "bonus_cheap" in parts:
            text += "  " + t("story_desc_module_cheap")
        return text

    def _shop_extra(self, sid, cost, locked):
        k = ss.module_of(sid)
        if k is not None and ss.module_status(self.state, k) == "parts":
            return t("story_module_parts").format(n=ss.module_pieces_held(self.state, k), of=2)
        if sid == ss.COATING_ROW and ss.has_coating(self.state):
            return t("story_item_installed")                 # (laid on the ships, not "MAX")
        if sid == "paint":
            if not ss.paint_state(self.state)["token"]:
                return t("story_locked")
            return t("story_paint_ready").format(pts=ss.paint_cost(self.state))
        key = ss.upgrade_note(self.state, sid)
        if key == "story_locked":
            src = ss.shop_after(self.state, sid)
            if src is not None:
                return t("story_unlock_after").format(name=t(src["title"]))     # what to win to open this row
        if key:
            return t(key)
        return f"{cost} PTS"

    def covers_screen(self):
        """True when the current screen paints every pixel itself (the slide pictures), so the
        starfield underneath need not be drawn."""
        if self.screen == "hub":
            return phobos_ui.backdrop(self.pane) is not None        # (the picture of the pane fills the screen)
        if self.screen in ("intro", "film", "vn", "first_help"):
            return True
        return phobos_ui.backdrop("gate") is not None               # (the games, the name, the mode ... share one picture)

    # --- draw ---
    AIRY_TEXT, AIRY_TITLE, AIRY_BODY = 24, 28, 24         # the letters of the hub and of the screens before it (the game's: 28, 32, 28)

    def _airy_fonts(self):
        """The fonts of the hub and of the screens before it: a little smaller than those of the game, so that the
        plates keep a margin around their text. (The scenes, the intro and the films keep the game's.)"""
        import fonts
        return fonts.text(self.AIRY_TEXT), fonts.title(self.AIRY_TITLE), fonts.text(self.AIRY_TEXT), fonts.body(self.AIRY_BODY)

    def draw(self, surface, font, medium, small, body=None):
        """`body`: the font of what is read at length (the story, the descriptions); `font` when not given."""
        self._ensure_art()
        self._body = body or small
        if self.screen == "first_help":
            self._draw_first_help(surface, medium, body or small)
            return
        if self.screen == "intro":
            self._draw_intro(surface, body or font, small)
            return
        if self.screen == "film":
            self._draw_film(surface, medium)
            return
        if self.screen == "vn":
            self._draw_vn(surface, medium, small)
            return
        font, medium, small, body = self._airy_fonts()
        self._body = body
        if self.screen != "hub":
            self._draw_gate(surface, font, medium, small)
            return
        title = {
            "hangar": t("story_hangar"),
            "map": t("story_map"),
            "log": t("story_log"),
            "bestiary": t("story_best"),
            "extras": t("story_extras"),
        }[self.pane]
        picture = phobos_ui.backdrop(self.pane)
        if picture is not None:
            surface.blit(picture, (0, 0))
        phobos_ui.title(surface, medium, title, BASE_WIDTH // 2, 10)

        if self.cheating:
            # small, top left above the pilot name: the title, the credits and the FPS counter own the rest
            _text_fit(surface, small, t("story_cheat_banner"), announce.SPECIAL, 9, 80, 300, scale=0.7)
        if self.state.get("name"):
            mode = t("story_mode_" + str(self.state.get("mode", "normal")))
            phobos_ui.badge(surface, small, f"{self.state['name']}  -  {mode}", (200, 205, 222), 40, left=56, max_w=330)
        if self.pane == "hangar":
            self._draw_hangar(surface, font, medium, small)
        elif self.pane == "map":
            self._draw_map(surface, font, medium, small)
        elif self.pane == "bestiary":
            self._draw_bestiary(surface, font, medium, small)
        elif self.pane == "extras":
            self._draw_extras(surface, medium, small)
        else:
            self._draw_log(surface, font, small)

        self._draw_tabs(surface)

    VN_PANEL = pygame.Rect(40, 52, 700, 0)         # the text and the answers, on the left (the height follows the text)
    VN_PANEL_RIGHT = pygame.Rect(560, 52, 680, 0)  # ... or on the right, when the face of Lyra is on the left

    VN_PANEL_WIDE = 840            # the width of the panel when the answers do not fit in the usual one
    VN_GAP = 12                    # blank space between two paragraphs of the text
    VN_NARRATION = (165, 190, 220) # the color of the narration (the words of the speaker are drawn lighter)

    def _draw_vn(self, surface, medium, small):
        """A scene of the visual novel: its picture, and over it a panel with the speaker, the page of the text (typed)
        and, on the last page of the question, the answers (once the text is complete; the one given is lit when the
        scene is watched again)."""
        sc = story_vn.scene(self.vn_id)
        if sc is None:
            surface.blit(_night_sky(), (0, 0))
            return
        image = self._intro_picture(sc["image"])
        surface.blit(dialogue.stage(image, sc["image"]), (0, 0))
        body = getattr(self, "_body", None) or small
        right = sc.get("panel") == "right"
        base = self.VN_PANEL_RIGHT if right else self.VN_PANEL
        if right and sc.get("panel_x"):                       # a panel narrower still, for a face that is nearer the middle
            base = pygame.Rect(sc["panel_x"], base.y, BASE_WIDTH - 40 - sc["panel_x"], 0)
        asking = self.vn_phase == "ask" and self.vn_last_page()      # the answers come with the last page of the question
        for wide in range(6):
            px, top, width = base.x, base.y, base.w
            if wide:                                      # long answers: a wider panel, higher, so that all of it fits
                width = min(self.VN_PANEL_WIDE, base.w + 60 * wide)         # (as narrow as it can be: the face stays seen)
                px, top = (BASE_WIDTH - 24 - width if right else 24), 20
            x, w = px + 28, width - 56
            paras = [(narration, _wrap_nb(body, words, w)) for narration, words in self._vn_page()]
            n_lines = sum(len(lines) for _n, lines in paras)
            text_h = 34 * n_lines + self.VN_GAP * max(0, len(paras) - 1)
            answers = []
            if asking:
                for pos, k in enumerate(self.vn_order):           # (shown in this order: the number is the place)
                    answers.append((k, _wrap_nb(body, "%d. %s" % (pos + 1, story_vn.tidy(t(sc["answers"][k][0]))), w - 24)))
            # the panel has the height of the whole page from the first moment (it does not grow while the text is typed)
            height = 100 + text_h + 6
            if asking:
                height += 22 + sum(12 + 32 * len(a) + 8 for _k, a in answers)
            if top + height <= BASE_HEIGHT - 16:
                break
        # Leave space for the controls even with a long translation.
        line_gap, answer_gap = 34, 32
        if top + height > 668:
            excess = top + height - 668
            count = n_lines + sum(len(lines) for _, lines in answers)
            squeeze = (excess + count - 1) // max(1, count)
            line_gap -= squeeze
            answer_gap -= squeeze
            text_h -= squeeze*n_lines
            height -= squeeze*count
        r = pygame.Rect(px, top, width, height)
        phobos_ui.holo(surface, r, glass=242)
        ending = self._vn_ending_state() if self.vn_phase == "end" else None
        eid = story_vn.ending_id(ending) if ending else None
        head = t("story_vn_end_t_" + eid) if eid else t(sc["speaker"])
        if eid:
            gift = self.vn_credit_delta if self.vn_ready() else None
            outcome.ending(surface, r, eid, self.anim_t, gift, story_vn.ending_sale(ending))
        shown = self.vn_typed()
        total = len(self.vn_pages())
        fraction = min(1, shown / max(1,story_vn.page_length(self._vn_page())))
        title_ink = outcome.ROUTES[eid][0] if eid else phobos_ui.GOLD
        dialogue.header(surface, r, image, sc["image"], _render(medium,head,title_ink),
                        self.vn_page, total, (self.vn_page+fraction)/max(1,total), self.vn_phase == "end")
        y = r.y + 100
        taken = 0
        for narration, lines in paras:
            first_y = y
            for line in lines:
                if taken < shown:
                    pygame.draw.line(surface, dialogue.STEEL if narration else art.GOLD,
                                     (x-13,y-10 if y == first_y else y-line_gap+10), (x-13,y+10), 3)
                    _text(surface, body, line[:max(0, shown - taken)],
                          self.VN_NARRATION if narration else (232, 232, 245), y, left=x)
                taken += len(line) + 1
                y += line_gap
            y += self.VN_GAP
        if asking and self.vn_ready():                           # the answers, once the text is complete
            y = r.y + 100 + text_h + 22
            for pos, (k, lines) in enumerate(answers, 1):
                h = 12 + answer_gap * len(lines)
                focus = k == self.vn_index
                row = pygame.Rect(x-15, y-(12+answer_gap)//2, w+30, h)
                dialogue.choice(surface, row, pos, focus, self.vn_review)
                col = dialogue.MINT if focus and self.vn_review else menu_ui.TEXT_SEL if focus else menu_ui.TEXT
                for j, line in enumerate(lines):
                    # The leading number counted in wrapping is now in the badge.
                    words = line.removeprefix(f"{pos}. ") if not j else line
                    _text(surface, body, words, col, y + answer_gap*j, left=x+29)
                y += h + 8
        fade = 1.0 - min(1.0, self.vn_t / self.VN_FADE)
        if fade > 0:
            if self._intro_black is None:
                self._intro_black = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
            self._intro_black.set_alpha(int(255 * fade))
            surface.blit(self._intro_black, (0, 0))

    FILM_PRESS_LOCK = 0.6          # seconds a film that waits for a key ignores the press (no accident)
    FILM_TITLE_SEC = 5.0           # the title of a film shows over its first seconds

    def _draw_film(self, surface, medium):
        surface.fill((0, 0, 0))
        clip = self._film
        img = clip.surface if clip is not None else None
        if img is not None:
            surface.blit(img, ((BASE_WIDTH - img.get_width()) // 2, (BASE_HEIGHT - img.get_height()) // 2))
        film = ss.FILMS.get(self.film_id) or {}
        if self.film_waiting():
            prompt = _render(medium, t("story_film_press"), (255, 225, 140))
            pulse = .9 + .1*math.sin(self.film_wait_t*3)
            dialogue.film_caption(surface, prompt, BASE_HEIGHT-53, pulse, prompt=True)
        if film.get("title") and not film.get("quiet") and self.film_t < self.FILM_TITLE_SEC:
            fade = min(1.0, self.film_t / 0.6, (self.FILM_TITLE_SEC - self.film_t) / 0.8)
            title = _render(medium, t(film["title"]), (255, 225, 140))
            dialogue.film_caption(surface, title, 54, fade)

    TAB_KEYS = {"bestiary": "story_tab_best", "log": "story_tab_log", "hangar": "story_tab_hangar",
                "map": "story_tab_map", "extras": "story_extras"}
    TAB_Y = 652                    # centre of the tab strip, just above the help bar

    def _draw_tabs(self, surface):
        """The five tabs as small plates over the help bar; the open one wears the lit frame of the menus."""
        import hint_bar
        font = hint_bar._font(20)
        imgs = [(p, _render(font, t(self.TAB_KEYS[p]), menu_ui.TEXT_SEL if p == self.pane else menu_ui.TEXT))
                for p in PANES]
        pad, gap, h = 16, 10, 28
        total = sum(img.get_width() + pad * 2 for _p, img in imgs) + gap * (len(imgs) - 1)
        x = BASE_WIDTH // 2 - total // 2
        for p, img in imgs:
            r = pygame.Rect(x, self.TAB_Y - h // 2, img.get_width() + pad * 2, h)
            phobos_ui.tab(surface, r, p == self.pane)
            surface.blit(img, (r.centerx - img.get_width() // 2, r.centery - img.get_height() // 2))
            x = r.right + gap

    def help_items(self, pad=False):
        """(pairs, lit) of the help bar for the screen on display (see hint_bar). `lit`: the pair drawn gold."""
        back, choose = ("back", "hint_back"), ("ud", "hint_choose")
        if self.screen == "first_help":
            return ([("ok", "hint_takeoff"), back] if self.first_help_t >= 0.5 else [back]), None
        tab = ("lr", "hint_tab")
        if self.screen == "intro":
            last = self.intro_index + 1 >= len(self.intro_slides)
            if last:
                ok = "hint_takeoff" if self.scene_launch else (
                    "hint_play_addon" if self.scene_door else ("hint_close" if self.scene_id else "hint_start"))
                if self.scene_id == ss.ACT3_ATTACK and ss.act3_pending(self.state):
                    ok = "hint_choose"                   # the choice of the hull comes next
            else:
                ok = "hint_next"
            lit = 0 if getattr(self, "_intro_done", False) and (pygame.time.get_ticks() // 500) % 2 == 0 else None
            return [("ok", ok), ("ud", "hint_speed"), ("back", "hint_skip")], lit
        if self.screen == "film":
            # with the title only: after that the bar would hide the words of the song (the bottom of the picture)
            quiet = (ss.FILMS.get(self.film_id) or {}).get("quiet")
            return ([("back", "hint_skip")] if quiet or self.film_t < self.FILM_TITLE_SEC else []), None
        if self.screen == "vn":
            if not self.vn_ready():
                return [("ok", "hint_next")], None
            if self.vn_phase == "end" or (self.vn_phase == "react" and not (story_vn.scene(self.vn_id) or {}).get("ending")):
                return [("ok", "hint_close")], None
            if self.vn_phase == "react":
                return [("ok", "hint_next")], None
            if self.vn_review:                           # watched again: the reaction (when there is one) comes, then it closes
                return [("ok", "hint_next" if story_vn.reaction(self.vn_id, self.vn_index) else "hint_close")], None
            return ([("ud", "hint_choose")] if self.vn_choice_wait > 0 else
                    [("ud", "hint_choose"), ("ok", "hint_ok")]), None
        if self.screen == "slots":
            if self.col == 1:
                return [choose, ("ok", "hint_delete"), ("l", "hint_back"), back], None
            items = [choose, ("ok", "hint_open")]
            if self._summary().get("status") != "missing":
                items.append(("r", "hint_delete"))
            return items + [back], None
        if self.screen in ("delete", "leave") or (self.screen == "choice" and self.choice_ask):
            return [("lr", "hint_choose"), ("ok", "hint_ok"), ("back", "hint_cancel")], None
        if self.screen == "choice":
            return [("lr", "hint_hull"), ("ok", "hint_ok")], None
        if self.screen == "lander_pick":
            return [choose, ("ok", "hint_takeoff"), back], None
        if self.screen == "name":
            items = [("all", "hint_letters"), ("ok", "hint_ok"), ("back", "hint_cancel")]
            return (items if pad else [(None, "hint_type_name")] + items), None
        if self.screen == "mode":
            return [("lr", "hint_choose"), ("ok", "hint_start"), back], None
        if self.paint_mode:
            return [("lr", "hint_colour"), ("ok", "hint_paint"), ("back", "hint_cancel")], None
        if self.pane == "hangar":
            if self.zone == "shop":
                return [choose, ("ok", "hint_buy"), tab, back], None
            owned = sum(1 for sl in (self.state.get("slots") or []) if sl.get("owned"))
            return [("lr", "hint_hull" if owned > 1 else "hint_tab"), ("ud", "hint_workshop"), back], None
        if self.pane == "map":
            return [choose, ("ok", "hint_launch"), tab, back], None
        if self.pane == "log":
            return [choose, ("ok", "hint_replay"), tab, back], None
        if self.pane == "extras":
            return [choose, ("ok", "hint_open"), tab, back], None
        return [choose, tab, back], None

    # --- intro ---
    def _intro_picture(self, name):
        img = self._intro_bg.get(name)
        if img is None:
            img = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
            path = asset_path("story", name + ".jpg")
            if not os.path.isfile(path):
                img = _night_sky()                # a picture still to come: a dark sky behind the text
                self._intro_bg[name] = img
                return img
            try:
                raw = pygame.image.load(path).convert()
                scale = max(BASE_WIDTH / raw.get_width(), BASE_HEIGHT / raw.get_height())
                size = (int(round(raw.get_width() * scale)), int(round(raw.get_height() * scale)))
                big = pygame.transform.smoothscale(raw, size)
                img.blit(big, ((BASE_WIDTH - size[0]) // 2, (BASE_HEIGHT - size[1]) // 2))
                shade = pygame.Surface(img.get_size())
                shade.set_alpha(70)
                img.blit(shade, (0, 0))          # a little darker so the text reads
            except Exception:
                log_exc("story._intro_picture")
            self._intro_bg[name] = img
        return img

    def _intro_block(self, font):
        """The whole text of the current slide as one tall transparent picture (cached)."""
        _pic, text_key = self.intro_slides[self.intro_index]
        key = (text_key, get_lang(), self.state.get("name"), id(font))
        self._intro_key = key
        hit = self._intro_blocks.get(key)
        if hit is not None:
            return hit
        rows = []                                  # (text, height); text None = a pause
        spans = {}                                 # line number -> (top, bottom) in the tall picture
        pitch = font.get_linesize() + 12
        y_line = 0
        for number, line in enumerate(ss.intro_lines(t, text_key, self.state.get("name"))):
            first = len(rows)
            if not line:
                rows.append((None, pitch // 2))
            else:
                plain, mask = _italic_runs(line)
                if mask is None:
                    rows.extend((piece, pitch) for piece in _wrap(font, line, INTRO_TEXT_W))
                else:        # a title in italics (*Phoenix*): the text goes by runs, a little narrower for the slant
                    rows.extend((runs, pitch) for runs in _wrap_marked(font, plain, mask, INTRO_TEXT_W - 24))
            h_line = sum(h for _txt, h in rows[first:])
            if line:
                spans[number] = (y_line, y_line + h_line - 12)
            y_line += h_line
        self._intro_spans[key] = spans
        height = sum(h for _txt, h in rows)
        block = pygame.Surface((INTRO_TEXT_W, max(1, height)), pygame.SRCALPHA)
        y = 0
        for txt, h in rows:
            if txt:
                if isinstance(txt, tuple):
                    shadow = _render_runs(font, txt, (0, 0, 0))
                    img = _render_runs(font, txt, (230, 232, 244))
                else:
                    shadow = font.render(txt, True, (0, 0, 0))
                    img = font.render(txt, True, (230, 232, 244))
                x = (INTRO_TEXT_W - img.get_width()) // 2
                block.blit(shadow, (x + 2, y + 2))
                block.blit(img, (x, y))
            y += h
        if len(self._intro_blocks) > 16:
            self._intro_blocks.clear()
            self._intro_spans.clear()
            self._intro_spans[key] = spans
        self._intro_blocks[key] = (block, height)
        return block, height

    def _intro_fade_mask(self):
        """White picture whose alpha fades at the top and bottom edges (text slides in and out softly)."""
        if self._intro_mask is None:
            mask = pygame.Surface((INTRO_TEXT_W, BASE_HEIGHT), pygame.SRCALPHA)
            for y in range(BASE_HEIGHT):
                if y < 90:
                    a = y / 90.0
                elif y > INTRO_END_Y:
                    a = max(0.0, 1.0 - (y - INTRO_END_Y) / 52.0)
                else:
                    a = 1.0
                pygame.draw.line(mask, (255, 255, 255, int(255 * a)), (0, y), (INTRO_TEXT_W, y))
            self._intro_mask = mask
        return self._intro_mask

    def intro_finished_scrolling(self, text_height):
        """True once the text has risen to its resting place (with a voice: once the voice has said it all)."""
        if self._voice is not None:
            return self._voice_t >= self._voice["length"] - 0.5
        return self._intro_top(text_height) <= self._intro_rest(text_height)

    @staticmethod
    def _intro_rest(text_height):
        return min((BASE_HEIGHT - text_height) // 2, INTRO_END_Y - text_height)

    def _intro_top(self, text_height):
        if self._voice is not None:
            return BASE_HEIGHT - self.intro_pos          # (the text goes on rising while the voice says it)
        return max(self._intro_rest(text_height), BASE_HEIGHT - self.intro_pos)

    # --- video clip as a slide background (see story_state.clip_path and videoclip.py) ---
    def _stop_clip(self):
        if self._clip is not None:
            self._clip.close()
        self._clip = None
        self._clip_name = None

    def _clip_file(self, name):
        if name not in self._clip_paths:
            self._clip_paths[name] = ss.clip_path(name)
        return self._clip_paths[name]

    def _clip_backdrop(self, name):
        """The video frame of the moment, darkened like the still picture, or None while the video starts
        and whenever it cannot play (then the still shows)."""
        path = self._clip_file(name)
        if not path:
            return None
        if self._clip_name != name:
            self._stop_clip()
            if self._clip_shade is None:
                band = INTRO_TEXT_W + 120                          # the same shade and reading band as a still
                self._clip_shade = videoclip.make_shade(
                    (BASE_WIDTH, BASE_HEIGHT), [(0, BASE_WIDTH, 70), ((BASE_WIDTH - band) // 2, band, 120)])
            self._clip = videoclip.ClipPlayer(path, (BASE_WIDTH, BASE_HEIGHT), self._clip_shade)
            self._clip_name = name
        self._clip.pump()
        return self._clip.surface if self._clip.playing else None

    def _intro_backdrop(self, name):
        """The slide picture with the dark reading band already baked in (cached, opaque)."""
        spec = self._scene_film()
        if spec is not None:
            moving = self._film_backdrop(spec)
            if moving is not None:
                return moving
        elif self._clip_file(name):
            moving = self._clip_backdrop(name)
            if moving is not None:
                return moving
        key = ("band", name)
        img = self._intro_bg.get(key)
        if img is None:
            img = self._intro_picture(name).copy()
            band = pygame.Surface((INTRO_TEXT_W + 120, BASE_HEIGHT), pygame.SRCALPHA)
            band.fill((0, 0, 0, 120))
            img.blit(band, ((BASE_WIDTH - band.get_width()) // 2, 0))
            self._intro_bg[key] = img
        return img

    def _intro_edge(self, which):
        """Scratch picture and fade strip for the top or bottom edge of the text window (cached)."""
        hit = self._intro_edges.get(which)
        if hit is None:
            y0, y1 = (0, 90) if which == "top" else (INTRO_END_Y, BASE_HEIGHT)
            strip = pygame.Surface((INTRO_TEXT_W, y1 - y0), pygame.SRCALPHA)
            hit = (y0, y1, strip)
            self._intro_edges[which] = hit
        return hit

    def _draw_intro_text(self, surface, block, top, x):
        """The scrolling text, faded softly at the top and bottom edges of its window.

        Between the two fade zones the fade is fully opaque, so the text is drawn straight onto the
        picture; only the two thin edge strips go through the mask."""
        mask = self._intro_fade_mask()
        y_top = self._intro_edge("top")[1]
        y_bot = self._intro_edge("bottom")[0]
        keep = surface.get_clip()
        surface.set_clip(pygame.Rect(x, y_top, INTRO_TEXT_W, y_bot - y_top).clip(keep))
        surface.blit(block, (x, top))
        surface.set_clip(keep)
        for which in ("top", "bottom"):
            y0, y1, strip = self._intro_edge(which)
            strip.fill((0, 0, 0, 0))
            strip.blit(block, (0, top - y0))
            strip.blit(mask, (0, 0), area=pygame.Rect(0, y0, INTRO_TEXT_W, y1 - y0),
                       special_flags=pygame.BLEND_RGBA_MULT)
            surface.blit(strip, (x, y0))

    def _draw_intro(self, surface, font, small):
        pic, _key = self.intro_slides[self.intro_index]
        backdrop = self._intro_backdrop(pic)
        surface.blit(backdrop, (0, 0))
        cx = BASE_WIDTH // 2

        block, height = self._intro_block(font)
        self._intro_limit = BASE_HEIGHT - self._intro_rest(height)     # the text cannot rise past this
        if self._voice is not None and self._voice_curve is None:
            self._voice_curve = self._make_voice_curve(self._intro_key, self._intro_spans.get(self._intro_key) or {},
                                                       height)
        top = self._intro_top(height)
        dialogue.light_scene(surface, backdrop, top, INTRO_TEXT_W+120)
        if self.scene_id:
            scene = ss.scene_of(self.scene_id) or {}
            title = t(scene["title"]) if scene.get("title") else ""
            progress = self.intro_pos/max(1,self._intro_limit)
            if self.scene_id in (ss.EPILOGUE, ss.ENDING_MISSION):
                outcome.finale(surface, title, top, progress, self.anim_t, self.scene_id == ss.ENDING_MISSION)
            else:
                art.briefing(surface, self.anim_t, progress, title, top)
        else:
            art.briefing(surface, self.anim_t, self.intro_pos/max(1,self._intro_limit), "", top)
        if pic in dialogue.PORTRAITS:
            dialogue.identity(surface, self._intro_picture(pic), pic, 85, 178, 104)
        self._draw_intro_text(surface, block, top, cx - INTRO_TEXT_W // 2)

        # the help bar (hint_bar, drawn by the game) lights "A" when the text is over
        self._intro_done = self.intro_finished_scrolling(height)
        if len(self.intro_slides) > 1:
            phobos_ui.badge(surface, small, f"{self.intro_index + 1} / {len(self.intro_slides)}", (200, 205, 222), 30,
                            right=BASE_WIDTH - 40)

        fade = 1.0 - min(1.0, self.intro_t / INTRO_FADE)
        if fade > 0:
            if self._intro_black is None:
                self._intro_black = pygame.Surface((BASE_WIDTH, BASE_HEIGHT))
            self._intro_black.set_alpha(int(255 * fade))
            surface.blit(self._intro_black, (0, 0))

    # --- slot list, name, mode, delete ---
    def _draw_gate(self, surface, font, medium, small):
        cx = BASE_WIDTH // 2
        titles = {"slots": "story_gate_title", "delete": "story_delete_title", "leave": "story_leave_title",
                  "name": "story_name_title", "mode": "story_mode_title", "choice": "story_choice_title",
                  "lander_pick": "lander_pick_title_final"}
        picture = phobos_ui.backdrop("gate")
        if picture is not None:
            surface.blit(picture, (0, 0))
        if self.screen == "lander_pick":
            title = {"scramble": "scramble_pick_title_final", "spacewar": "spacewar_pick_title_final",
                     "swarm": "swarm_pick_title_final"}.get(self._pick_kind(), "lander_pick_title_final")
        else:
            title = titles[self.screen]
        phobos_ui.title(surface, medium, t(title), cx, 10)
        getattr(self, "_draw_gate_" + self.screen)(surface, font, medium, small)

    def _caption(self, surface, font, text, colour, cy, centerx=BASE_WIDTH // 2):
        """One line of text on a small steel plate (the picture behind is too busy to read on)."""
        img = _render(font, text, colour)
        r = pygame.Rect(0, 0, min(BASE_WIDTH - 40, img.get_width() + 56), img.get_height() + 16)
        r.center = (centerx, int(cy))
        phobos_ui.plate(surface, r, rivets=False)
        surface.blit(img, (r.centerx - img.get_width() // 2, r.centery - img.get_height() // 2))
        return r

    def _draw_gate_slots(self, surface, font, medium, small):
        card_w = min(BASE_WIDTH - 240, 1100)
        x = (BASE_WIDTH - card_w) // 2
        h, gap, y = 120, 16, 90
        for i, info in enumerate(self.summaries[:ss.SLOT_COUNT]):
            r = pygame.Rect(x, y, card_w, h)
            status = info.get("status")
            focus = i == self.sel
            on_card = focus and self.col == 0
            if on_card:
                phobos_ui.lit(surface, r)
            else:
                phobos_ui.plate(surface, r)
            archive.slot(surface, r, info, on_card)
            _text(surface, medium, str(i + 1), phobos_ui.GOLD if (on_card or status == "missing") else phobos_ui.COPPER,
                  r.centery, centerx=r.x + 52)
            tx = r.x + 118
            if status == "missing":
                _text(surface, small, t("story_slot_empty"), (140, 140, 160), r.centery, left=tx)
            elif status == "damaged":
                _text(surface, small, t("story_slot_damaged"), (255, 90, 80), r.centery, left=tx)
            else:
                _text(surface, medium, info.get("name") or "-", (255, 230, 140) if on_card else (220, 220, 235),
                      r.y + 40, left=tx)
                if info.get("fallen"):
                    line = t("story_slot_fallen")
                    col = (255, 90, 80)
                else:
                    line = "   ".join(p for p in (t("story_slot_act").format(n=info.get("act", 1)),
                                                   info.get("date") or "",
                                                   t("story_mode_" + str(info.get("mode", "normal")))) if p)
                    col = (170, 175, 195)
                _text_fit(surface, small, line, col, r.y + 86, tx, r.right - tx - 345)
            if status != "missing":
                b = pygame.Rect(r.right - 230, r.centery - 26, 206, 52)
                bf = focus and self.col == 1
                if bf:
                    phobos_ui.danger(surface, b)
                else:
                    phobos_ui.plate(surface, b, rivets=False)
                _text(surface, small, t("story_slot_delete"), (255, 230, 140) if bf else (150, 155, 175),
                      b.centery, centerx=b.centerx)
            y += h + gap
        if self.msg and self.report and self.report.result["fallen"] and self.msg == self.report.toast:
            bar = menu_ui.panel(surface, (x, y-6, card_w, 44), edge=outcome.RED)
            art.label(surface, small, self.msg, outcome.RED, bar.centerx-121, bar.centery, card_w-280)
            art.label(surface, small, f"{self.report.score:,} PTS".replace(",", " "), art.GOLD,
                      bar.right-129, bar.centery, 230)
        elif self.msg:
            self._caption(surface, small, self.msg, (255, 220, 120), y + 20)

    def _draw_gate_delete(self, surface, font, medium, small):
        cx = BASE_WIDTH // 2
        info = self._summary()
        phobos_ui.plate(surface, pygame.Rect(cx - 340, 150, 680, 290), hazard=True)
        _text(surface, medium, info.get("name") or t("story_slot_damaged"), (255, 230, 140), 200, centerx=cx)
        _text(surface, small, t("story_delete_warn"), menu_ui.DANGER, 270, centerx=cx)
        self._draw_yes_no(surface, small, cx, danger=True)

    def _draw_gate_leave(self, surface, font, medium, small):
        cx = BASE_WIDTH // 2
        phobos_ui.plate(surface, pygame.Rect(cx - 340, 150, 680, 290), hazard=True)
        _text(surface, medium, t("story_leave_ask"), (255, 230, 140), 200, centerx=cx)
        _text(surface, small, t("story_leave_warn"), (170, 175, 195), 270, centerx=cx)
        self._draw_yes_no(surface, small, cx, danger=False)

    def _draw_gate_lander_pick(self, surface, font, medium, small):
        """BONUS FINAL - Lunar Lander / Scramble / Space War: the settings or the planets in a list, and a picture of
        the one under the cursor with a few words on it."""
        body = getattr(self, "_body", None) or small
        kind = self._pick_kind()
        order = self._pick_order()
        x, y, w, h, gap = 60, 96, 400, 78, 12
        for i, key in enumerate(order):
            r = pygame.Rect(x, y + i * (h + gap), w, h)
            focus = i == self.lander_index
            if focus:
                phobos_ui.lit(surface, r)
            else:
                phobos_ui.plate(surface, r)
            if kind == "spacewar":
                name, sub = t("spacewar_planet_" + key), t("spacewar_planet_sub_" + key)
            elif kind == "swarm":
                name, sub = t("swarm_variant_" + key), t("swarm_variant_sub_" + key)
            else:
                name, sub = t("lander_body_" + key), t("lander_planet_" + key)
            _text(surface, medium, name, (255, 230, 140) if focus else (220, 220, 235), r.y + 27, left=r.x + 32)
            _text(surface, small, sub, (170, 175, 195), r.y + 55, left=r.x + 32)
        key = order[self.lander_index % len(order)]
        if kind == "scramble":
            pic = scramble_view.preview(key)
            info_key = "scramble_info_"
        elif kind == "spacewar":
            pic = spacewar.preview(key)
            info_key = "spacewar_info_"
        elif kind == "swarm":
            pic = swarm_bonus.preview(key, self.loadout())
            info_key = "swarm_info_"
        else:
            pic = lander_view.preview(key)
            info_key = "lander_info_"
        px = 500
        phobos_ui.holo(surface, pygame.Rect(px - 12, y - 12, pic.get_width() + 24, pic.get_height() + 24), True)
        surface.blit(pic, (px, y))
        ty = y + pic.get_height() + 34
        # the wrapping measures every word: done once per text, language and font, not at each frame
        info = t(info_key + key)
        if kind == "swarm":
            info += "  " + swarm_bonus.records_text(self.state, key)      # (the record of this version: two at two)
        cache = self.__dict__.setdefault("_lander_wrap", {})
        ck = (info, id(body), BASE_WIDTH - px - 80)
        lines = cache.get(ck)
        if lines is None:
            lines = cache[ck] = _wrap_nb(body, info, BASE_WIDTH - px - 80)
        phobos_ui.plate(surface, pygame.Rect(px - 12, ty - 28, BASE_WIDTH - px - 32, 32 * len(lines) + 24), rivets=False)
        for line in lines:
            _text(surface, body, line, menu_ui.TEXT, ty, left=px + 12)
            ty += 32

    def _draw_gate_choice(self, surface, font, medium, small):
        """Act 3: which hull keeps the quantum anchor (Veteran: which one the pilot flies). The two hulls side by
        side, as in the hangar; then the question, with NO lit first: the other hull will be lost."""
        cx = BASE_WIDTH // 2
        veteran = self.state.get("mode") == "veteran"
        self._ensure_art()
        if self.choice_ask:
            hull = ss.HULLS[self.choice_index % len(ss.HULLS)]
            other = ss.HULLS[(self.choice_index + 1) % len(ss.HULLS)]
            phobos_ui.plate(surface, pygame.Rect(cx - 400, 150, 800, 290), hazard=True)
            _text(surface, medium, t("story_choice_ask").format(ship=t("ship_" + hull)), (255, 230, 140), 200,
                  centerx=cx)
            _text(surface, small, t("story_choice_warn").format(ship=t("ship_" + other)), menu_ui.DANGER, 270,
                  centerx=cx)
            self._draw_yes_no(surface, small, cx, danger=True)
            return
        self._caption(surface, small, t("story_choice_q_v" if veteran else "story_choice_q"), (220, 220, 235), 84)
        w, h, gap = 440, 400, 40
        x0 = cx - (w * 2 + gap) // 2
        body = getattr(self, "_body", None) or small
        for k, hull in enumerate(ss.HULLS):
            r = pygame.Rect(x0 + k * (w + gap), 116, w, h)
            focus = k == self.choice_index
            phobos_ui.holo(surface, r, focus)
            sl = next((s for s in self.state.get("slots") or [] if s.get("id") == hull), {})
            img = (self._portraits if focus else self._greyed).get(self._hull_key(sl))
            if img is not None:
                bob = int(math.sin(self.anim_t * 3.2) * 4) if focus else 0
                surface.blit(img, (r.centerx - img.get_width() // 2, r.y + 18 + bob))
            _text(surface, medium, t("ship_" + hull), (255, 230, 140) if focus else (160, 160, 180),
                  r.y + 196, centerx=r.centerx)
            for li, line in enumerate(_wrap(body, t("story_choice_%s_d" % hull), r.w - 96)[:5]):
                _text(surface, body, line, (200, 200, 215) if focus else (165, 170, 190), r.y + 252 + li * 30,
                      centerx=r.centerx)
        self._caption(surface, small, t("story_choice_note"), (200, 205, 222), 116 + h + 34)

    def _draw_yes_no(self, surface, small, cx, danger):
        """The NO / YES buttons of a question (NO on the left); `del_yes` tells which one is lit. YES is red when
        the answer destroys something (the delete question)."""
        for k, (label, yes) in enumerate(((t("story_no"), False), (t("story_yes"), True))):
            b = pygame.Rect(cx - 230 + k * 260, 340, 200, 60)
            focus = self.del_yes == yes
            if focus and yes and danger:
                phobos_ui.danger(surface, b)
            elif focus:
                phobos_ui.lit(surface, b)
            else:
                phobos_ui.plate(surface, b, rivets=False)
            _text(surface, small, label, (255, 230, 140) if focus else (150, 155, 175), b.centery, centerx=b.centerx)

    def _draw_gate_name(self, surface, font, medium, small):
        cx = BASE_WIDTH // 2
        box = pygame.Rect(cx - 280, 90, 560, 70)
        phobos_ui.crt(surface, box)
        text = self.entry.text
        shown = text + ("_" if (pygame.time.get_ticks() // 450) % 2 == 0 and len(text) < ss.NAME_MAX else " ")
        _text(surface, medium, shown, phobos_ui.CRT_TEXT, box.centery, left=box.x + 22)
        _text(surface, small, f"{len(text)}/{ss.NAME_MAX}", phobos_ui.CRT_DIM, box.centery, right=box.right - 16)
        cw, ch, cg = 72, 56, 8
        gx = (BASE_WIDTH - (10 * cw + 9 * cg)) // 2
        gy = 190
        labels = {"SPACE": "SPC", "DEL": "DEL", "OK": "OK"}
        for ri, row in enumerate(ss.KEY_ROWS):
            for ci, tok in enumerate(row):
                r = pygame.Rect(gx + ci * (cw + cg), gy + ri * (ch + cg), cw, ch)
                focus = ri == self.entry.row and ci == self.entry.col
                if focus:
                    phobos_ui.lit(surface, r)
                else:
                    phobos_ui.plate(surface, r, rivets=False)
                    if tok in ("OK", "DEL"):                         # the two keys that act: a coloured lamp under the letters
                        surface.fill((90, 200, 120) if tok == "OK" else (210, 100, 85),
                                     pygame.Rect(r.x + 14, r.bottom - 9, r.w - 28, 3))
                _text(surface, small, labels.get(tok, tok), (255, 230, 140) if focus else (200, 200, 215),
                      r.centery, centerx=r.centerx)
        if self.msg:
            self._caption(surface, small, self.msg, (255, 220, 120), gy + 4 * (ch + cg) + 24)

    @staticmethod
    def mode_card_rects():
        """The cards of the mode screen (novice, normal, veteran), side by side and centred."""
        w, h, gap = 376, 270, 24
        x0 = BASE_WIDTH // 2 - (w * len(ss.MODES) + gap * (len(ss.MODES) - 1)) // 2
        return [pygame.Rect(x0 + k * (w + gap), 140, w, h) for k in range(len(ss.MODES))]

    def _draw_gate_mode(self, surface, font, medium, small):
        self._caption(surface, small, f"{t('story_pilot')} : {self.new_name}", (200, 205, 222), 100)
        for k, (key, r) in enumerate(zip(ss.MODES, self.mode_card_rects())):
            focus = k == self.mode_index
            if focus:
                phobos_ui.lit(surface, r)
            else:
                phobos_ui.plate(surface, r, hazard=True)
            col = MODE_COLORS[key]
            _text(surface, medium, t("story_mode_" + key), col if focus else (150, 155, 175), r.y + 46, centerx=r.centerx)
            body = getattr(self, "_body", None) or small
            for li, line in enumerate(_wrap(body, t("story_mode_%s_d" % key), r.w - 80)):
                _text(surface, body, line, (200, 200, 215) if focus else (150, 155, 175), r.y + 118 + li * 34, centerx=r.centerx)

    def _draw_log(self, surface, font, small):
        """The journal in two zones: the scenes to watch again (the cursor is there) and what happened (it scrolls),
        under a line that says what to do next."""
        box = pygame.Rect(80, 78, BASE_WIDTH - 160, BASE_HEIGHT - 168)
        phobos_ui.plate(surface, box, hazard=True)
        art.console(surface, box)
        head_col = phobos_ui.HOLO_TEXT
        arrow_col = (255, 190, 110)
        ax = box.right - 22
        nxt = ss.next_mission(self.state, self.missions())
        if nxt is not None:
            archive.diamond(surface, box.x + 43, box.y + 34, art.GOLD, 11)
            _text_fit(surface, small, t("story_log_goal").format(name=t(nxt["title"])), (255, 230, 140), box.y + 34,
                      box.x + 68, box.w - 104)
        # zone 1: the scenes to watch again
        _text_fit(surface, small, t("story_log_head_scenes"), head_col, box.y + 76, box.x + 36, 400, scale=0.8)
        replay = self.replay_entries()
        if 0 <= self.log_cursor < len(replay):
            archive.preview(surface, replay[self.log_cursor], self.state.get("mode"), box.right - 275, box.y + 92)
        step = 34
        first = max(0, min(self.log_cursor - 1, len(replay) - LOG_REPLAY_ROWS))
        y = box.y + 104
        for i in range(first, min(len(replay), first + LOG_REPLAY_ROWS)):
            entry = replay[i]
            focus = i == self.log_cursor
            if focus:
                phobos_ui.lit(surface, pygame.Rect(box.x + 20, y - step // 2, box.w - 320, step))
            x = box.x + 42
            pygame.draw.polygon(surface, art.GOLD if focus else art.ICE, [(x-5, y-7), (x+6, y), (x-5, y+7)])
            text = t("story_log_intro") if entry.get("intro") else log_text(entry, t)
            _text_fit(surface, small, text, (255, 230, 140) if focus else (255, 190, 90), y, box.x + 66, box.w - 382)
            y += step
        zone2 = box.y + 104 + LOG_REPLAY_ROWS * step
        if first > 0:
            pygame.draw.polygon(surface, arrow_col, [(ax - 7, box.y + 100), (ax + 7, box.y + 100), (ax, box.y + 90)])
        if first + LOG_REPLAY_ROWS < len(replay):
            pygame.draw.polygon(surface, arrow_col, [(ax - 7, zone2 - 18), (ax + 7, zone2 - 18), (ax, zone2 - 8)])
        # zone 2: what happened
        phobos_ui.crt(surface, pygame.Rect(box.x + 12, zone2 + 2, box.w - 24, box.bottom - 10 - (zone2 + 2)))   # a terminal
        _text_fit(surface, small, t("story_log_head_log"), phobos_ui.CRT, zone2 + 28, box.x + 40, 400, scale=0.8)
        entries = self.story_entries()
        rows, step = LOG_STORY_ROWS, 36
        start = self.log_scroll = max(0, min(self.log_scroll, len(entries) - rows))
        y = zone2 + 62
        if not entries:
            _text(surface, small, t("story_log_empty"), phobos_ui.CRT_DIM, y, left=box.x + 40)
        for i in range(start, min(len(entries), start + rows)):
            entry = entries[i]
            indent = 0
            if isinstance(entry, dict) and ("kills" in entry or "level" in entry):
                text = log_text(entry, t)
                col = phobos_ui.CRT_DIM
                indent = 56                                   # sits under its mission line
            else:
                text = log_text(entry, t)
                col = phobos_ui.CRT_TEXT
            x = box.x + 43
            if i > start:
                pygame.draw.line(surface, (28, 96, 96), (x, y-step+8), (x, y-8), 2)
            archive.diamond(surface, x, y, col, 5 if indent else 9)
            if indent:
                pygame.draw.line(surface, col, (x+9, y), (x+54, y))
            _text_fit(surface, small, text, col, y, box.x + 66 + indent, box.w - 122 - indent)
            y += step
        if start > 0:
            pygame.draw.polygon(surface, arrow_col, [(ax - 7, zone2 + 46), (ax + 7, zone2 + 46), (ax, zone2 + 36)])
        if start + rows < len(entries):
            low = zone2 + 62 + rows * step - 16
            pygame.draw.polygon(surface, arrow_col, [(ax - 7, low), (ax + 7, low), (ax, low + 10)])

    def bestiary_picture(self, kind, count):
        """The picture of an enemy met `count` times: small, then 2x, then animated (also 2x)."""
        tiers = ss.best_tiers(count, ss.is_boss(kind))
        img = bestiary_art.animated(kind, self.anim_t) if tiers["anim"] else bestiary_art.still(kind)
        if tiers["zoom"]:
            img = pygame.transform.scale(img, (img.get_width() * 2, img.get_height() * 2))
        return img

    # the layout of the Extras tab for 3, 4 and 5 paragraphs: top, step, gap between boxes, title / text offsets,
    # text line height
    EXTRAS_LAYOUT = {3: (112, 150, 24, 36, 74, 29), 4: (96, 134, 14, 30, 64, 25), 5: (82, 108, 8, 24, 56, 22)}

    def _extras_body(self, count):
        """The font of the descriptions: the more paragraphs, the smaller (24, 22, 20)."""
        import fonts
        return fonts.body(self.AIRY_BODY - 2 * (max(3, min(5, count)) - 3))

    def _draw_extras(self, surface, medium, small):
        """One paragraph for each screen of the main menu (Achievements, Jukebox, Credits, Options, and the Add-On when
        it is there, as the bar of Phobos); the chosen one has a frame. The more paragraphs, the smaller they are."""
        cx = BASE_WIDTH // 2
        doors = self.doors()
        width = 860
        top, step, gap, head_dy, body_dy, line_h = self.EXTRAS_LAYOUT[max(3, min(5, len(doors)))]
        for i, door in enumerate(doors):
            chosen = i == self.extras_index
            y = top + i * step
            box = pygame.Rect(cx - width // 2, y, width, step - gap)
            phobos_ui.holo(surface, box, chosen, glass=204)
            extras_art.badge(surface, door, box.x-43, box.centery, chosen)
            pygame.draw.line(surface, art.GOLD if chosen else art.ICE, (box.x-19, box.centery), (box.x, box.centery), 2)
            head = t(DOOR_TITLES.get(door, door))
            _text(surface, medium, head, (255, 230, 120) if chosen else phobos_ui.HOLO_TEXT, y + head_dy, left=box.x + 40)
            body = self._extras_body(len(doors))
            for j, line in enumerate(_wrap(body, t("story_door_" + door), width - 100)[:2]):
                _text(surface, body, line, (225, 228, 240) if chosen else (150, 180, 215),
                      y + body_dy + j * line_h, left=box.x + 40)

    def _draw_bestiary(self, surface, font, medium, small):
        """Left: the enemies met so far. Right: what the pilot has learned about the selected one."""
        box = pygame.Rect(70, 78, BASE_WIDTH - 140, BASE_HEIGHT - 168)
        phobos_ui.plate(surface, box, hazard=True)
        entries = ss.bestiary_entries(self.state)
        if not entries:
            phobos_ui.crt(surface, box.inflate(-24, -34))
            archive.scan(surface, pygame.Rect(box.centerx-258, box.centery-227, 516, 190), self.anim_t)
            _text(surface, font, t("story_best_empty"), phobos_ui.CRT_TEXT, box.centery, centerx=box.centerx)
            return
        self.best_index = max(0, min(len(entries) - 1, self.best_index))

        list_w = 400
        phobos_ui.crt(surface, pygame.Rect(box.x + 12, box.y + 16, list_w + 8, box.h - 32))      # the list: a terminal
        y = box.y + 40
        for i, (entry, count) in enumerate(entries):
            focus = i == self.best_index
            row = pygame.Rect(box.x + 18, y - 24, list_w - 4, 48)
            if focus:
                phobos_ui.phosphor(surface, row.inflate(0, -6))                         # negative: dark letters on phosphor
            col = phobos_ui.CRT_BG if focus else phobos_ui.CRT_DIM
            archive.row_icon(surface, row, entry, count, focus)
            _text_fit(surface, small, t(entry["name"]), col, y - 5, row.x + 50, list_w - 64, scale=0.8)
            y += 56

        entry, count = entries[self.best_index]
        tiers = ss.best_tiers(count, bool(entry.get("boss")))
        panel = pygame.Rect(box.x + list_w + 44, box.y + 16, box.w - list_w - 64, box.h - 32)
        phobos_ui.crt(surface, panel)                                              # the sheet: a second terminal
        panel = panel.inflate(-44, -36)
        cx = panel.centerx

        # picture: 1 kill = small, 3 = twice as big, 5 = animated
        frame = pygame.Rect(panel.x, panel.y, panel.w, 190)
        archive.scan(surface, frame, self.anim_t, entry.get("boss"))
        img = self.bestiary_picture(entry["id"], count)
        surface.blit(img, (frame.centerx - img.get_width() // 2, frame.centery - img.get_height() // 2))

        name_w = medium.size(t(entry["name"]))[0]
        if name_w <= panel.w - 20:
            _text(surface, medium, t(entry["name"]), (255, 170, 80), frame.bottom + 34, centerx=cx)
        else:                                   # a long translated name is shrunk to fit
            _text_fit(surface, medium, t(entry["name"]), (255, 170, 80), frame.bottom + 34,
                      panel.x + 10, panel.w - 20)
        _text(surface, small, t("story_best_count").format(n=count), phobos_ui.CRT_DIM, frame.bottom + 68, centerx=cx)
        line_y = frame.bottom + 108
        if not tiers["text"]:
            archive.next_tier(surface, small, cx, frame.bottom + 146, count, entry.get("boss"))
        if tiers["text"]:
            body = getattr(self, "_body", None) or small
            for line in _wrap(body, t(entry["text"]), panel.w - 60):
                _text(surface, body, line, phobos_ui.CRT_TEXT, line_y, centerx=cx)
                line_y += 34
        if tiers["bonus"]:
            pygame.draw.rect(surface, (46, 37, 17), (panel.x, panel.bottom - 25, panel.w, 34), border_radius=6)
            archive.corners(surface, pygame.Rect(panel.x, panel.bottom - 25, panel.w, 34), art.GOLD, 8)
            bonus = t("story_best_bonus_boss" if entry.get("boss") else "story_best_bonus").format(
                pts=ss.bestiary_bonus(entry["id"]))
            width = min(small.size(bonus)[0], panel.w - 32)
            _text_fit(surface, small, bonus, (255, 215, 90), panel.bottom - 8, cx - width // 2, width)

    def _ship_name(self):
        slot = ss.selected_slot(self.state) or {}
        if not slot.get("owned"):
            slot = next((sl for sl in self.state.get("slots") or [] if sl.get("owned")), slot)
        return t("ship_shield") if slot.get("id") != "phoenix" else t("ship_phoenix")

    def _draw_map(self, surface, font, medium, small):
        # the missions are flown with the hull chosen in the hangar
        phobos_ui.badge(surface, small, t("story_ship_label").format(name=self._ship_name()), (200, 205, 222), 40,
                        right=BASE_WIDTH - 56, max_w=330)
        box = pygame.Rect(70, 78, BASE_WIDTH - 140, BASE_HEIGHT - 168)
        phobos_ui.plate(surface, box, hazard=True)
        art.console(surface, box)
        box = pygame.Rect(box.x,box.y,762,box.h)
        act = int(self.state.get("act") or 1)
        chapter = "story_ch1" if self.cheat_unlock or act < 2 else ("story_ch2" if act == 2 else "story_ch3")
        acts = [] if self.cheat_unlock else ss.shown_acts(self.state)
        if len(acts) < 2:
            _text(surface, small, t(chapter), (255, 170, 80), box.y + 38, left=box.x + 32)
        y = box.y + 62
        # the list scrolls: entries from `first` on, so that the focused row (taller) always fits. The entries are
        # the missions and, between two groups (story, hunts, BONUS), a small heading
        # Reserve the actual banner, including its frame, before paginating the missions.
        low = box.bottom - 44
        if self.toast:
            plate, img, rect = self._map_banner(medium, small, box)
            surface.blit(plate, rect)
            surface.blit(img, img.get_rect(center=rect.center))
            low = rect.top - 8
        room = low - y
        missions = self.missions()
        focus_i = max(0, min(len(missions) - 1, self.map_index))
        entries, last, last_act = [], None, None
        for i, mission in enumerate(missions):
            group = None if self.cheat_unlock else ss.mission_group(mission)
            at = ss.map_act(self.state, mission) if len(acts) > 1 else None
            if at is not None and at != last_act:
                entries.append(("act", at))               # the acts listed together: a heading for each
                last_act, last = at, None
            if group is not None and group != last:
                entries.append(("head", group))
                last = group
            entries.append(("row", i))
        height = lambda e: MAP_HEAD_H if e[0] in ("head", "act") else MAP_ROW_H
        focus_e = entries.index(("row", focus_i)) if missions else 0
        focus_h = MAP_FOCUS_H
        if missions:                                       # the row under the cursor grows with the lines of its blurb
            note, _col = self._map_note(missions[focus_i])
            focus_h = MAP_ROW_H + 16 + MAP_NOTE_LINE * len(self._map_note_lines(note, box.w - 32 - 80))
        first = 0
        while first < focus_e and sum(height(e) + 4 for e in entries[first:focus_e]) + focus_h > room:
            first += 1
        if first > 0:
            _text(surface, small, "^", (180, 180, 200), box.y + 38, right=box.right - 28)
        nxt = ss.next_mission(self.state, missions)
        self.map_page = 0                                  # rows shown at once: what Page up / Page down (LB / RB) jump by
        for kind, ref in entries[first:]:
            if kind in ("head", "act"):
                if y + MAP_HEAD_H > low:
                    _text(surface, small, "v", (180, 180, 200), low - 12, right=box.right + 1)
                    break
                if kind == "act":
                    _text_fit(surface, small, t("story_ch" + str(ref)), (255, 170, 80), y + MAP_HEAD_H // 2 + 2,
                              box.x + 32, 700, scale=0.9)
                else:
                    _text_fit(surface, small, t("story_grp_" + ref), (120, 160, 210), y + MAP_HEAD_H // 2 + 2,
                              box.x + 32, 400, scale=0.8)
                y += MAP_HEAD_H + 4
                continue
            i, mission = ref, missions[ref]
            if y + (focus_h if i == focus_i else MAP_ROW_H) > low:
                _text(surface, small, "v", (180, 180, 200), low - 12, right=box.right + 1)
                break
            self.map_page += 1
            open_ = self.mission_open(mission)
            playable = self.mission_playable(mission)
            done = ss.mission_done(self.state, mission)
            focus = i == self.map_index
            # the focused row is taller: title line + one line for the blurb
            row = pygame.Rect(box.x + 16, y, box.w - 32, focus_h if focus else MAP_ROW_H)
            if focus:
                phobos_ui.lit(surface, row)
            elif i % 2:
                menu_ui.panel(surface,row,edge=None,fill=(22,51,80),alpha=100)
            if not open_:
                col = (203,205,216) if focus else (146,166,190)
                state = t("story_locked")
            elif done:
                col = (110, 225, 205) if not focus else (170, 250, 235)
                state = t("story_replay") if mission.get("hunt") else t("story_cleared")
            elif playable:
                col = (255, 230, 140) if focus else (210, 210, 220)
                state = t("story_next") if mission is nxt else t("story_ready")
                if mission is nxt and not focus:
                    col = (255, 215, 120)                  # the suggested mission stands out in the list
            else:
                col = (180, 180, 140) if focus else (150, 150, 160)
                state = t("story_soon")
            cy = row.y + MAP_ROW_H // 2
            name = t(mission["title"])
            level = ss.mission_level(self.state, mission)
            if open_ and level is not None:
                name += "   " + t("story_level").format(n=level)
            status = "lock" if not open_ else "done" if done else "play"
            art.mark(surface,row.x+25,cy,status,col)
            width = row.w - small.size(state)[0] - 88
            compact = small.size(name)[0]*.78 > width
            if compact:
                width = row.w - 72
            _text_fit(surface, small, name, col, cy, row.x + 48, width)
            if not compact:
                _text(surface, small, state, col, cy, right=row.right - 24)
            if focus:
                waves = ss.mission_waves(mission)
                detail = state
                if open_ and not compact:
                    if mission.get("target") and mission.get("asteroids"):
                        detail = t("map_target").format(n=mission["target"])
                    elif mission.get("sw_levels"):
                        detail = t("map_levels").format(n=len(mission["sw_levels"]))
                    elif waves:
                        detail = t("map_waves").format(n=len(waves))
                    elif mission.get("hunt"):
                        detail = t("story_log_kills").format(n=ss.mission_total_kills(self.state, mission["id"]))
                if self.report and self.toast and self.report.toast == self.toast:
                    outcome.report(surface, self.report, self.anim_t, ss.CREDITS_MAX)
                else:
                    art.plot(surface, mission, i, len(missions), name, detail, status, self.anim_t)
                note, note_col = self._map_note(mission)       # what opens it, in place of its blurb, or its blurb
                for j, line in enumerate(self._map_note_lines(note, row.w - 80)):
                    _text(surface, self._note_font(), line, note_col, cy + 36 + MAP_NOTE_LINE * j, left=row.x + 48)
            y += row.h + 4

    def _map_note(self, mission):
        """The text under the mission under the cursor and its colour: what it needs when it is shut, else its blurb."""
        before = None if self.mission_open(mission) else ss.unlock_hint(self.state, mission)
        if before is not None:
            return t("story_unlock_after").format(name=t(before["title"])), (225, 185, 120)
        return mission_blurb(mission), (214, 225, 238)

    @staticmethod
    def _note_font():
        import fonts
        return fonts.body(20)

    def _map_note_lines(self, text, width):
        """Wrap each note once per language and available width."""
        cache = self.__dict__.setdefault("_note_wrap", {})
        key = (text, width, get_lang())
        lines = cache.get(key)
        if lines is None:
            lines = cache[key] = _wrap(self._note_font(), text, width)[:MAP_NOTE_MAX] or [""]
        return lines

    def _toast_level(self):
        """'standard' for the result of a mission (won / failed), 'discreet' for the rest; '' without a toast."""
        if not self.toast:
            return ""
        return announce.TOAST_LEVEL.get(self.toast_kind, "discreet")

    def _map_banner(self, medium, small, box):
        """Fit both the message and its padding inside the mission column."""
        ctype = announce.TOAST_COLOR.get(self.toast_kind, "info")
        level = self._toast_level()
        font = medium if level == "standard" else small
        col = announce.color_of(ctype)
        room = box.w - 32 - 2 * announce.LEVELS[level]["pad"][0]
        img = _render(font, self.toast, col)
        if font is medium and img.get_width() > room:      # too long for the big size: the small one first
            font, level = small, "discreet"
            room = box.w - 32 - 2 * announce.LEVELS[level]["pad"][0]
            img = _render(font, self.toast, col)
        if img.get_width() > room:                       # a long line (result + item found) shrinks to fit
            k = room / img.get_width()
            img = pygame.transform.smoothscale(img, (room, max(1, int(img.get_height() * k))))
        spec = announce.LEVELS[level]
        pad_x, pad_y = spec["pad"][0], 3 if level == "standard" else spec["pad"][1]
        plate = announce.plate(img.get_width() + 2 * pad_x, img.get_height() + 2 * pad_y, level, col)
        return plate, img, plate.get_rect(midbottom=(box.centerx, box.bottom - 14))

    def _hull_key(self, sl):
        """Picture key of a hull: the Shield wears the colour chosen in the paint shop."""
        key = sl.get("id")
        if key == "shield" and sl.get("tint") in ss.PAINT_TINTS:
            key = "shield_" + sl["tint"]
        elif key == "phoenix" and sl.get("tint") in ("blue", "gold"):
            key = "phoenix_" + sl["tint"]                 # the Phenix painted in Act 3
        return key

    def _draw_hangar(self, surface, font, medium, small):
        """The two hulls, drawn like the ship select screen (portrait in a frame, the chosen one lit, the
        other one dimmed), without the Phenix / dome animations. The chosen hull flies the missions."""
        slots = self.state.get("slots") or []
        sel = int(self.state.get("selected_slot", 0))
        slot_w, slot_h = 440, 158
        gap = 40
        x0 = (BASE_WIDTH - (slot_w * 2 + gap)) // 2
        y0 = 64                                                 # below the badges of the pilot and of the points
        for i, sl in enumerate(slots[:2]):
            r = pygame.Rect(x0 + i * (slot_w + gap), y0, slot_w, slot_h)
            owned = bool(sl.get("owned"))
            chosen = i == sel
            phobos_ui.holo(surface, r, owned and chosen, glass=193)        # the chosen hull is lit in gold
            key = self._hull_key(sl)
            img = (self._portraits if chosen else self._greyed).get(key)
            if owned and img is not None:
                art.dock(surface, r, chosen, self.anim_t)
                bob = int(math.sin(self.anim_t * 3.2) * 4) if chosen else 0
                surface.blit(img, (r.centerx - img.get_width() // 2, r.y + 4 + bob))
                if chosen and ss.has_coating(self.state):
                    self._draw_coating_sheen(surface, key, img, r.centerx - img.get_width() // 2, r.y + 4 + bob)
                if chosen:
                    self._draw_hangar_modules(surface, sl, r.centerx, r.y + 4 + bob + img.get_height() / 2)
                label = t("ship_shield") if sl.get("id") == "shield" else t("ship_phoenix")
                col = (255, 230, 120) if chosen else phobos_ui.HOLO_TEXT
                _text(surface, small, label, col, r.bottom - 17, centerx=r.centerx)
            elif sl.get("destroyed"):
                # Act 3: the hull lost in the attack on Phobos, dimmed and crossed out
                dim = self._greyed.get(key)
                if dim is not None:
                    dim = dim.copy()
                    dim.set_alpha(110)
                    surface.blit(dim, (r.centerx - dim.get_width() // 2, r.y + 12))
                pygame.draw.line(surface, menu_ui.DANGER, (r.x + 40, r.y + 24), (r.right - 40, r.bottom - 44), 3)
                pygame.draw.line(surface, menu_ui.DANGER, (r.right - 40, r.y + 24), (r.x + 40, r.bottom - 44), 3)
                label = t("ship_shield") if sl.get("id") == "shield" else t("ship_phoenix")
                _text(surface, small, label + " — " + t("story_hull_lost"), menu_ui.DANGER, r.bottom - 20,
                      centerx=r.centerx)
            else:
                # a hull that is not owned yet shows nothing about itself (no spoiler)
                _text(surface, medium, t("story_hull_empty"), (95, 130, 170), r.centery, centerx=r.centerx)

        sl = slots[sel] if 0 <= sel < len(slots) else (slots[0] if slots else {})
        self._draw_stats(surface, sl, small, y0 + slot_h + 6)
        self._draw_shop(surface, small)
        phobos_ui.badge(surface, small, f"{int(self.state.get('credits', 0))} PTS", phobos_ui.GOLD, 40,
                        right=BASE_WIDTH - 56, max_w=330)

    def _draw_hangar_modules(self, surface, sl, cx, cy):
        """The escort modules in working order beside the hull that flies (src/gyro.py): at the places they hold in a
        mission, scaled like the portrait, turning."""
        n = ss.modules_alive(self.state)
        if n <= 0:
            return
        import gyro
        k = PORTRAIT_H / 90.0                                   # (the portrait: the 90 px of the sprite of the ship)
        hull = "phoenix" if sl.get("id") == "phoenix" else "shield"
        for side in (-1, 1)[:n]:
            gyro.draw_icon(surface, hull, cx + side * gyro.ANCHOR[0] * k, cy + gyro.ANCHOR[1] * k, gyro.SIZE * k,
                           self.anim_t + (0.0 if side < 0 else 1.1))

    def _draw_module_icon(self, surface, sid, x, cy):
        """The picture at the left of a workshop row of a module: the pieces won (the ring of the landing, the core of the
        raid), side by side while the module is not assembled, the whole module once it is (dimmed while it waits to be
        bought again)."""
        import gyro
        k = ss.module_of(sid)
        status = ss.module_status(self.state, k)
        parts = ss.module_parts(self.state)
        hull = "phoenix" if (ss.selected_slot(self.state) or {}).get("id") == "phoenix" else "shield"
        size = 34
        if ss.modules_built(self.state) >= k:
            gyro.draw_icon(surface, hull, x, cy, size, self.anim_t, dim=status == "rebuy")
            return
        lander, raid = ss.MODULE_PIECES[k]                    # (the landing gives the ring, the raid the core)
        pieces = tuple(p for p, got in (("ring", lander in parts), ("core", raid in parts)) if got)
        gyro.draw_icon(surface, hull, x, cy, size, self.anim_t, pieces=pieces, split=20 if len(pieces) == 2 else 0)

    COATING_GOLD = (255, 214, 120)

    def _coating_masks(self, key, img):
        """The outline of a hull portrait and its silhouette as white (kept by portrait)."""
        cache = self.__dict__.setdefault("_coat_cache", {})
        got = cache.get(key)
        if got is None or got[0] is not img:
            mask = pygame.mask.from_surface(img, 40)
            sil = mask.to_surface(setcolor=(255, 255, 255, 255), unsetcolor=(0, 0, 0, 0))
            rim = pygame.Surface(img.get_size(), pygame.SRCALPHA)
            pts = mask.outline(2)
            if len(pts) > 2:
                pygame.draw.lines(rim, self.COATING_GOLD + (70,), True, pts, 3)      # a soft glow...
                pygame.draw.lines(rim, self.COATING_GOLD + (200,), True, pts, 1)     # ... and a thin golden edge
            got = cache[key] = (img, sil, rim)
        return got[1], got[2]

    def _draw_coating_sheen(self, surface, key, img, x, y):
        """The reflective coating on the hull in the hangar: a thin golden edge and a gleam that sweeps the hull every
        few seconds (only on the screen: the ship of the missions does not change)."""
        sil, rim = self._coating_masks(key, img)
        surface.blit(rim, (x, y))
        w, h = img.get_size()
        period = 3.2
        u = (self.anim_t % period) / 1.1                      # the gleam crosses in 1.1 s, then rests
        if u >= 1.0:
            return
        band = pygame.Surface((w, h), pygame.SRCALPHA)
        cx = -0.6 * w + u * 2.0 * w
        half = max(4, w // 16)
        for k in range(half, 0, -1):                          # brighter in the middle of the gleam, fading at its sides
            a = int(165 * (1 - k / (half + 1)) ** 1.5)
            pygame.draw.polygon(band, (255, 232, 170, a), [(cx - k, h), (cx + k, h), (cx + k + h * 0.45, 0),
                                                           (cx - k + h * 0.45, 0)])
        band.blit(sil, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)     # only on the hull
        surface.blit(band, (x, y))

    def _draw_coating_icon(self, surface, x, cy, dim=False):
        """The picture at the left of the workshop row of the reflective coating: a golden scale that gleams."""
        r = 14
        pts = [(x, cy - r), (x + r * 0.85, cy - r * 0.45), (x + r * 0.85, cy + r * 0.45), (x, cy + r),
               (x - r * 0.85, cy + r * 0.45), (x - r * 0.85, cy - r * 0.45)]
        gold = (120, 104, 70) if dim else self.COATING_GOLD
        pygame.draw.polygon(surface, (60, 44, 18) if dim else (150, 110, 40), pts)
        pygame.draw.polygon(surface, gold, pts, 2)
        if not dim:
            k = 0.5 + 0.5 * math.sin(self.anim_t * 3.0)
            pygame.draw.line(surface, (255, 245, 210), (x - r * 0.5, cy + r * 0.2 - k * 6), (x + r * 0.2, cy - r * 0.5 - k * 2), 2)

    def _draw_missile_icon(self, surface, x, cy):
        """The picture at the left of the workshop row of the antimatter missile: the missile of the missions, its nose in
        the colour of the hull, its engine flickering."""
        import antimatter
        import asteroids
        import spacewar
        sl = ss.selected_slot(self.state) or {}
        tip = asteroids.tip_color(type("P", (), {"palette": sl.get("tint", "argent")})())
        a = math.radians(-35)
        flick = 1.0 + 0.06 * math.sin(self.anim_t * 23.0)
        spacewar.draw_torpedo(surface, x + 4, cy, math.cos(a), math.sin(a), tip, antimatter.SIZE * 0.95 * flick)

    def _draw_stats(self, surface, sl, small, y):
        owned = bool(sl.get("owned"))
        dome = bool(sl.get("dome"))
        dur = float(sl.get("dome_dur") or 0)
        cd = float(sl.get("dome_cd") or 5.0)
        dome_val = t("story_locked")
        if dome:
            dome_val = f"{dur:.1f}s / {cd:.0f}s"
        phenix = sl.get("id") == "phoenix"
        if phenix:
            dome_val = f"{ss.phenix_cap(sl)}%"
        cells = [
            (t("story_stat_lives"), f"{sl.get('lives', 1)}/{ss.act_caps(self.state)['lives']}"),
            (t("story_stat_speed"), f"{sl.get('speed', ss.SPEED_START)}%"),
            (t("story_stat_phenix") if phenix else t("story_stat_dome"), dome_val),
            (t("story_stat_wall"), t("story_wall_" + str(sl.get("wall", "instant")))),
        ]
        w, gap = 196, 12
        x = (BASE_WIDTH - (w * len(cells) + gap * (len(cells) - 1))) // 2
        for i, (lab, val) in enumerate(cells):
            r = pygame.Rect(x + i * (w + gap), y, w, 76)
            menu_ui.panel(surface,r,edge_w=1,alpha=238)
            col = (153, 170, 193) if (i == 2 and not dome and not phenix) else (220, 220, 235)
            if not owned:
                val = "—"
            _text(surface, small, lab, phobos_ui.HOLO_TEXT, r.y + 20, centerx=r.centerx)
            _text(surface, small, str(val), col, r.y + 44, centerx=r.centerx)
            if owned and i in (0, 1):                                  # lives and speed: a level of small cells
                if i == 0:
                    total, filled = ss.act_caps(self.state)["lives"], int(sl.get("lives", 1))
                else:
                    total, filled = 5, int(sl.get("speed", ss.SPEED_START)) // 20
                cells_w = total * 16 + (total - 1) * 3
                phobos_ui.meter(surface, r.centerx - cells_w // 2, r.bottom - 12, filled, total)

    def _draw_paint(self, surface, small, box):
        """The paint shop: the three colours of the hull it works on (the Shield, or the hull kept in Act 3)."""
        hull = (ss.paint_target(self.state) or {}).get("id") or "shield"
        title = "story_paint_title" if hull == "shield" else "story_paint_title_phenix"
        _text(surface, small, t(title).format(pts=ss.paint_cost(self.state)), (255, 160, 70), box.y + 26, left=box.x + 16)
        tints = ss.paint_tints(self.state)
        current = ss.worn_tint(self.state)
        cell_w = 300
        x0 = box.centerx - (cell_w * 3 + 20 * 2) // 2
        for i, tint in enumerate(tints):
            r = pygame.Rect(x0 + i * (cell_w + 20), box.y + 52, cell_w, 190)
            focus = i == self.paint_choice
            if focus:
                phobos_ui.lit(surface, r)
            else:
                phobos_ui.plate(surface, r, rivets=False, alpha=205)
            art.dock(surface,r,focus,self.anim_t)
            img = self._ships.get(hull + "_" + tint)
            if img is not None:
                surface.blit(img, (r.centerx - img.get_width() // 2, r.y + 24))
            label = t("story_paint_" + tint) + ("  (" + t("story_paint_worn") + ")" if tint == current else "")
            _text(surface, small, label, (255, 230, 140) if focus else (200, 200, 210), r.bottom - 28, centerx=r.centerx)

    def _draw_shop(self, surface, small):
        box = pygame.Rect(70, 312, BASE_WIDTH - 140, 324)
        phobos_ui.plate(surface, box, hazard=True)
        art.console(surface,box)
        if self.paint_mode:
            self._draw_paint(surface, small, box)
            return
        _text(surface, small, t("story_workshop"), (255, 160, 70), box.y + 30, left=box.x + 32)
        flags = self.state.get("flags") or {}
        window = SHOP_WINDOW
        rows = self.shop_rows()
        start = max(0, min(self.shop_index - 3, len(rows) - window))
        y = box.y + 50
        for i in range(start, min(len(rows), start + window)):
            sid, label, cost, need = rows[i]
            item = ss.item_of(sid)
            locked = bool(need) and not flags.get(need)
            if sid == "paint":
                locked = not ss.paint_state(self.state)["token"] or not ss.paint_affordable(self.state)
            if item:
                locked = story_items.status(self.state, item) != story_items.INSTALLED and not story_items.affordable(self.state, item)
            if sid in ss.MISSILE_ROWS:
                locked = not ss.missile_buyable(self.state, sid)
            if sid in ss.MODULE_ROWS:
                locked = not ss.module_buyable(self.state, sid)
            if sid == ss.COATING_ROW:
                locked = not ss.coating_buyable(self.state) and not ss.has_coating(self.state)
            focus = self.zone == "shop" and i == self.shop_index
            row = pygame.Rect(box.x + 16, y, box.w - 32, 38)
            if focus:
                phobos_ui.lit(surface, row)
            elif i % 2:
                menu_ui.panel(surface,row,edge=None,fill=(22,51,80),alpha=120)
            col = (255,234,170) if focus else (146,162,183) if locked else menu_ui.TEXT
            extra = self._shop_extra(sid, cost, locked)
            if item:
                pic = loot.shop_frame(item, self.anim_t, 34)          # it turns, like when it falls in a mission
                if pic is not None:
                    surface.blit(pic, (row.x + 30 + (40 - pic.get_width()) // 2, row.centery - pic.get_height() // 2))
                _text(surface, small, t(label), col, row.centery, left=row.x + 80)
                _text(surface, small, t("item_%s_effect" % item), col if locked else (150, 195, 235),
                      row.centery, left=row.x + 400)
                perm = story_items.permanent(item)
                _text(surface, small, t("story_item_permanent" if perm else "story_item_single"),
                      col if locked else ((130, 220, 150) if perm else (235, 175, 110)),
                      row.centery, right=row.right - 180)
            else:
                name = t(label)
                if sid == "missile_ammo":
                    name += "   (%d/%d)" % (ss.missile_stock(self.state), ss.MISSILE_MAX)     # the missiles held
                left = row.x + 24
                if sid in ss.MODULE_ROWS:
                    self._draw_module_icon(surface, sid, row.x + 50, row.centery)
                    left = row.x + 80
                elif sid == "missile_ammo":
                    self._draw_missile_icon(surface, row.x + 50, row.centery)
                    left = row.x + 80
                elif sid == ss.COATING_ROW:
                    self._draw_coating_icon(surface, row.x + 50, row.centery, dim=locked)
                    left = row.x + 80
                elif sid != "missile_launcher":
                    art.upgrade(surface,sid,row.x+47,row.centery,col if locked or focus else art.ICE)
                    left = row.x + 80
                _text(surface, small, name, col, row.centery, left=left)
                if sid in ss.MISSILE_ROWS or sid == ss.COATING_ROW:
                    perm = sid != "missile_ammo"
                    _text(surface, small, t("story_item_permanent" if perm else "story_item_consumable"),
                          col if locked else ((130, 220, 150) if perm else (235, 175, 110)),
                          row.centery, right=row.right - 180)
            price_col = col
            if extra == f"{cost} PTS" and not locked:
                price_col = art.MINT if cost <= self.state.get("credits",0) else (255,149,115)
                if focus and not item and sid not in ss.MISSILE_ROWS and sid not in ss.MODULE_ROWS and sid != ss.COATING_ROW:
                    balance = int(self.state.get("credits",0))
                    art.label(surface,small,f"{balance} − {cost} = {balance-cost} PTS",
                              price_col,box.centerx,box.bottom-22,box.w-80)
            _text(surface, small, extra, price_col, row.centery, right=row.right - 24)
            y += 40
        # there are more rows than the window shows: an arrow on the right edge says where
        ax = box.right - 14
        if start > 0:
            pygame.draw.polygon(surface, (255, 190, 110), [(ax - 7, box.y + 36), (ax + 7, box.y + 36), (ax, box.y + 26)])
        if start + window < len(rows):
            ay = box.y + 50 + window * 40 + 2
            pygame.draw.polygon(surface, (255, 190, 110), [(ax - 7, ay), (ax + 7, ay), (ax, ay + 10)])
        if 0 <= self.shop_index < len(rows):
            item = ss.item_of(rows[self.shop_index][0])
            if item and self.zone == "shop":
                _text_fit(surface, small, t("item_%s_desc" % item), (190, 200, 220), box.bottom - 22,
                          box.x + 20, box.w - 40)
            elif rows[self.shop_index][0] in ss.MODULE_ROWS and self.zone == "shop":
                _text_fit(surface, small, self._module_desc(), (190, 200, 220), box.bottom - 22, box.x + 20, box.w - 40)
            elif rows[self.shop_index][0] == ss.COATING_ROW and self.zone == "shop":
                _text_fit(surface, small, t("story_desc_coating"), (190, 200, 220), box.bottom - 22, box.x + 20, box.w - 40)
            elif rows[self.shop_index][0] in ss.MISSILE_ROWS and self.zone == "shop":
                _text_fit(surface, small, t("story_desc_" + rows[self.shop_index][0]), (190, 200, 220), box.bottom - 22,
                          box.x + 20, box.w - 40)

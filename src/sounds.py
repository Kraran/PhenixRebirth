"""
SFX and music manager (SDL_mixer via pygame).

SFX are WAV samples under assets/sounds/.
Announcer VO (level1–15, welcome_phoenix / welcome_shield) uses reserved mixer channel 0.
Music tracks are MP3 under assets/music/ with short cross-fades between
menu theme, game-over theme, credits theme, and in-game silence.

Loop behaviour:
- Tracks loop natively (play(-1)) so we never reload an MP3 mid-session.
- Theme changes still cross-fade. Credits keeps a long end-fade only when
  leaving that screen, not a disk reload every loop.
"""
import pygame
import loading
import os
import math
import shutil

from settings import asset_path, BASE_WIDTH
from errlog import log_exc
SOUND_DIR = asset_path("sounds")
MUSIC_DIR = asset_path("music")
_FFPROBE = shutil.which("ffprobe")

# Lyra Voss in the jukebox: the three songs of her private concert in the Adventure (the sound of its films, kept in
# assets/video, so they are not twice in the game), Oldest Fear and When We Looked Up. key: (folder, file, length in seconds)
LYRA_MUSIC = {
    "lyra_eternal_dawn": ("video", "lyra_1_eternal_dawn.ogg", 307.52),
    "lyra_what_we_lost": ("video", "lyra_2_what_we_lost.ogg", 287.98),
    "lyra_no_mercy_left": ("video", "lyra_3_no_mercy_left.ogg", 226.41),
    "lyra_oldest_fear": ("music", "Lyra-Voss-Oldest-Fear.mp3", 251.18),
    # When We Looked Up: the song of her concert after the visual novel (the sound of its film); its Unplugged version
    # plays under scenes 3 and 4 of the visual novel
    "lyra_when_we_looked_up": ("video", "concertmars.ogg", 271.55),
    "lyra_when_we_looked_up_unplugged": ("music", "Lyra-Voss-When-We-Looked-Up-Unplugged.mp3", 269.14),
}


_PROBED = {}                 # (path, mtime, size) -> the length of a music file in seconds (or None)

# Sacha's lines on the radio (Défense de Phobos): assets/sounds/sacha/<key>.ogg, the voice of ElevenLabs (Augustin) through a
# small radio (narrow band, a little drive, hiss, the click of the mike and the squelch); one per text key of i18n.py
RADIO_LINES = ("wingman_hello", "wingman_wave", "wingman_hit_1", "wingman_hit_2", "wingman_hit_3")
RADIO_VOLUME = 0.90

class SoundManager:
    FADE_MS = 350          # crossfade when switching themes
    MENU_RETURN_MS = 900   # quit run → title
    LOOP_GAP_SEC = 1.5     # silence before re-looping any track
    # Sounds that play over the music and are worth hearing alone: while they sound the music fades down (to `level`
    # of what it was, in `down` seconds), stays low, and comes back in `up` seconds just before the sound ends.
    MUSIC_FADE = {"paint_fanfare": {"level": 0.12, "down": 0.5, "up": 2.0}}      # the trumpets of the paint shop
    RADIO_CHANNEL = 1            # reserved: the radio of a wingman, never stolen by the effects

    def __init__(self):
        self.enabled = False
        self.sfx_muted = False
        self.sounds = {}
        self._electric_channel = None
        self._vo_channel = None
        self.master_volume = 0.8
        self.music_volume = 0.4
        self._duck = 1.0
        self._dip = 1.0          # the music faded down under a sound (see MUSIC_FADE), 1.0 = not faded
        self._dip_spec = None    # [from, level, down, hold, up, seconds so far] while a fade is on
        self._level = 1.0        # the music kept low on purpose (a scene read over it), 1.0 = normal (see set_music_level)
        self._level_spec = None  # [from, to, seconds, seconds so far] while the level moves
        self.DUCK_LEVEL = 0.40   # -8 dB VO
        self.PAUSE_DUCK = 0.32   # ~-10 dB in-game pause
        self.DUCK_IN = 0.10
        self.DUCK_OUT = 0.16
        self.PAUSE_IN = 0.30
        self.PAUSE_OUT = 0.40
        self.pause_duck = False
        self._base_volumes = {}
        self._voices = {}       # long sounds that follow something on screen (name -> channel)
        self._current_music = None  # "menu" | "gameover" | "credits" | None
        self._fading_out = False
        self._pending_music = None
        self._fade_timer = 0.0
        # Loop / end-fade state
        self._music_elapsed = 0.0
        self._music_duration = None  # seconds or None
        self._end_fading = False
        self._loop_wait = 0.0
        self._loop_key = None
        self._bad_music = {}     # custom tracks the mixer could not play: key -> mtime of the file (not tried again until it changes)
        self._busy_cache = False
        self._busy_age = 1.0
        try:
            if not pygame.mixer.get_init():
                # 2048 samples ≈ 46 ms — fewer underruns than 1024, still tight for SFX
                pygame.mixer.init(frequency=44100, size=-16, channels=2, buffer=2048)
            try:
                pygame.mixer.set_num_channels(24)
                pygame.mixer.set_reserved(2)          # 0: the announcer (play_vo), 1: the radio of a wingman (play_radio)
            except Exception:
                log_exc("sounds.__init__")
            for name, vol in [
                ("shoot", 0.45),
                ("explosion", 0.65),
                ("explosion_big", 0.85),
                ("electric", 0.35),
                ("enemy_shoot", 0.40),
                ("enemy_explosion", 0.55),
                ("1up", 1.0),
                ("achievement", 0.92),            # the announcer: "Achievement!" (a haut-fait is unlocked)
                ("phenix_activate", 0.75),
                ("phenix_end", 0.65),
                ("shield_zap", 0.70),
                ("boss_ready", 0.90),
                ("boss_angry", 0.88),
                ("boss_yell", 0.86),
                ("boss_yell_far", 0.86),          # Scramble: its cry at the approach of the base (tools/make_boss_yell_far.py)
                ("level1", 0.88),
                ("level2", 0.88),
                ("level3", 0.88),
                ("level4", 0.88),
                ("level5", 0.88),
                ("level6", 0.88),
                ("level7", 0.88),
                ("level8", 0.88),
                ("level9", 0.88),
                ("level10", 0.88),
                ("level11", 0.88),
                ("level12", 0.88),
                ("level13", 0.88),
                ("level14", 0.88),
                ("level15", 0.88),
                ("level16", 0.88),
                ("level17", 0.88),
                ("level18", 0.88),
                ("level19", 0.88),
                ("level20", 0.88),
                ("level21", 0.88),
                ("level22", 0.88),
                ("level23", 0.88),
                ("level24", 0.88),
                ("level25", 0.88),
                ("level26", 0.88),
                ("level27", 0.88),
                ("level28", 0.88),
                ("level29", 0.88),
                ("level30", 0.88),
                ("level31", 0.88),
                ("welcome_phoenix", 1.00),
                ("gameover_vo", 0.92),
                ("welcome_shield", 1.00),
                ("paint_fanfare", 0.85),          # the Shield is painted (adventure paint shop)
                ("anchor_return", 0.80),          # a mission is lost: back to base by the quantum anchor
                ("menu_move", 0.32),              # menus: the cursor moves or a value changes (src/menu_sfx.py)
                ("menu_confirm", 0.45),           # menus: a choice is validated
                ("menu_back", 0.40),              # menus: back / cancel
                ("menu_deny", 0.45),              # menus: refused (a greyed entry)
                ("lander_thrust", 0.50),          # the Lunar Lander test: the engine (tools/make_lander_sounds.py)
                ("lander_beep", 0.60),            # ... the fuel runs low
                ("lander_land", 0.80),            # ... a gentle landing
                ("lander_rough", 0.80),           # ... a hard landing
                ("scramble_launch", 0.55),        # the Scramble test: a missile leaves (tools/make_scramble_sounds.py)
                ("scramble_comet", 0.45),         # ... a comet streaks by
                ("scramble_brick", 0.50),         # ... a brick of the base breaks
                ("scramble_alarm", 0.70),         # ... the base wakes up
                ("scramble_shield", 0.45),        # ... a shot sparks off its shields
            ]:
                self._load(name, f"{name}.wav", vol)
                loading.report()
            for name in RADIO_LINES:                  # Sacha on the radio (src/wingman.py)
                self._load(name, os.path.join("sacha", f"{name}.ogg"), RADIO_VOLUME)
            self.enabled = len(self.sounds) > 0
            self._apply_master()
            self._music_paths = {
                "menu": os.path.join(MUSIC_DIR, "Phenix-EternalDawn.mp3"),
                "gameover": os.path.join(MUSIC_DIR, "Phenix-EternalDawn-Game-Over.mp3"),
                "credits": os.path.join(MUSIC_DIR, "Phenix-LastCoin-Credits.mp3"),
            }
            self._register_extra_music()
            # Authoritative lengths (ffprobe). Size-estimate is wrong on CBR/VBR MP3.
            self._music_durations = {
                "menu": 288.720,
                "gameover": 328.248,
                "credits": 480.000,
                "nostalgie_start": 216.456,  # 3:36
                "nostalgie_elise": 199.656,  # 3:19
            }
            self._music_durations.update({k: spec[2] for k, spec in LYRA_MUSIC.items()})
            self._load_durations()
        except Exception as e:
            print("Sound disabled:", e)
            self.enabled = False
            self._music_paths = {}
            self._music_durations = {}

    def _load_durations(self):
        """Only probe tracks whose file has changed since the previous launch."""
        import json
        import art_cache
        import safe_io
        index = art_cache.directory() / "durations.json"
        try:
            with index.open(encoding="utf-8") as stream:
                cached = json.loads(stream.read(16384))
            if not isinstance(cached, dict):
                cached = {}
        except (OSError, ValueError, RecursionError):
            cached = {}
        current = {}
        for key, path in self._music_paths.items():
            stamp = art_cache.stamp(path)
            if stamp is None:
                continue
            identity = [os.path.basename(path), *stamp]
            row = cached.get(key)
            length = row[3] if isinstance(row, list) and len(row) == 4 and row[:3] == identity else None
            if type(length) not in (float, int) or not 1 < length < 86400:
                length = self._probe_duration(path)
                loading.report()
            if length:
                current[key] = [*identity, length]
                if abs(length - self._music_durations.get(key, length)) < 8.0:
                    self._music_durations[key] = length
        if current != cached:
            try:
                index.parent.mkdir(parents=True, exist_ok=True)
                safe_io.atomic_write_json(str(index), current)
            except OSError:
                pass

    def _probe_duration(self, path):
        """Best-effort MP3 length in seconds (ffprobe > mutagen > size estimate). Kept for the file as it is (a new
        game, a new Sounds, do not ask ffprobe again)."""
        if not path or not os.path.exists(path):
            return None
        try:
            st = os.stat(path)
            key = (os.path.abspath(path), st.st_mtime_ns, st.st_size)
        except OSError:
            return self._probe_duration_now(path)
        if key not in _PROBED:
            _PROBED[key] = self._probe_duration_now(path)
        return _PROBED[key]

    def _probe_duration_now(self, path):
        try:
            if not _FFPROBE:
                raise FileNotFoundError
            import subprocess
            r = subprocess.run(
                [
                    _FFPROBE, "-v", "error",
                    "-show_entries", "format=duration",
                    "-of", "default=noprint_wrappers=1:nokey=1",
                    path,
                ],
                capture_output=True, text=True, timeout=15,
                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
            )
            if r.returncode == 0 and r.stdout.strip():
                length = float(r.stdout.strip())
                if length > 1.0:
                    return length
        except FileNotFoundError:
            pass  # ffprobe not installed: expected, try the next method
        except Exception:
            log_exc("sounds._probe_duration")
        try:
            import mutagen
            info = mutagen.File(path)
            if info is not None and getattr(info, "info", None) is not None:
                length = float(info.info.length)
                if length > 1.0:
                    return length
        except ImportError:
            pass  # mutagen not installed: expected, the built-in lengths are used
        except Exception:
            log_exc("sounds._probe_duration")
        return None

    def _register_extra_music(self):
        """Jukebox extras: Nostalgie tracks + intro audio if present."""
        try:
            names = os.listdir(MUSIC_DIR)
        except Exception:
            names = []
        lower = {n: n.lower() for n in names if n.lower().endswith(".mp3")}
        def pick(*needles):
            for orig, low in lower.items():
                if all(n in low for n in needles):
                    return os.path.join(MUSIC_DIR, orig)
            return None
        start = (
            pick("nostalgie", "interdite")
            or pick("nostalgie", "start")
            or pick("interdite")
        )
        elise = pick("elise") or pick("élise")
        if start:
            self._music_paths["nostalgie_start"] = start
        if elise:
            self._music_paths["nostalgie_elise"] = elise
        for key, (folder, name, _length) in LYRA_MUSIC.items():
            path = asset_path(folder, name)
            if os.path.isfile(path):
                self._music_paths[key] = path
        intro = None
        try:
            from intro import AUDIO_PATH
            if AUDIO_PATH and os.path.exists(AUDIO_PATH):
                intro = AUDIO_PATH
        except Exception:
            intro = None
        if intro is None:
            intro = pick("intro")
        if intro:
            self._music_paths["intro"] = intro

    def current_music_key(self):
        return self._current_music

    def music_busy(self):
        try:
            return bool(pygame.mixer.music.get_busy())
        except Exception:
            return False

    def music_duration(self, key):
        return self._music_durations.get(key)

    def music_pos_sec(self):
        try:
            ms = int(pygame.mixer.music.get_pos())
            if ms < 0:
                return 0.0
            return ms / 1000.0
        except Exception:
            return 0.0

    def pause_music(self, paused):
        try:
            if paused:
                pygame.mixer.music.pause()
            else:
                pygame.mixer.music.unpause()
        except Exception:
            log_exc("sounds.pause_music")

    def play_direct(self, key, loops=0):
        """Immediate play (jukebox): no crossfade, optional one-shot."""
        path = self._music_paths.get(key)
        if not path or not os.path.exists(path):
            print("play_direct missing:", key)
            return
        try:
            pygame.mixer.music.stop()
        except Exception:
            log_exc("sounds.play_direct")
        self._fading_out = False
        self._pending_music = None
        self._end_fading = False
        self._loop_wait = 0.0
        self._loop_key = None
        try:
            pygame.mixer.music.load(path)
            pygame.mixer.music.set_volume(self._music_out())
            pygame.mixer.music.play(int(loops))
            self._current_music = key
            self._music_elapsed = 0.0
            self._music_duration = self._music_durations.get(key)
        except Exception as e:
            print("play_direct failed:", e)
            self._current_music = None

    def _load(self, name, filename, volume=0.55):
        path = os.path.join(SOUND_DIR, filename)
        if os.path.exists(path):
            snd = pygame.mixer.Sound(path)
            snd.set_volume(1.0)  # gain + pan applied per Channel
            self.sounds[name] = snd
            self._base_volumes[name] = volume

    def _apply_master(self):
        # Gain is applied per-play on the Channel (stereo pan).
        pass

    def _pan_lr(self, x, gain):
        """Equal-power pan from on-screen x. None = centered."""
        gain = max(0.0, min(1.0, float(gain)))
        if x is None:
            return gain, gain
        try:
            t = float(x) / float(BASE_WIDTH)
        except Exception:
            t = 0.5
        t = max(0.0, min(1.0, t))
        t = 0.12 + 0.76 * t  # keep a whisper on the far speaker
        ang = t * math.pi * 0.5
        return gain * math.cos(ang), gain * math.sin(ang)

    def _play_on_channel(self, snd, gain, x=None):
        ch = snd.play()
        if ch is None:
            try:
                ch = pygame.mixer.find_channel(True)
            except Exception:
                ch = None
            if ch is not None:
                ch.play(snd)
        if ch is not None:
            left, right = self._pan_lr(x, gain)
            try:
                ch.set_volume(left, right)
            except Exception:
                ch.set_volume(gain)
        return ch

    def set_master_volume(self, vol):
        self.master_volume = max(0.0, min(1.0, vol))

    def _music_out(self):
        """OST is mastered hotter than SFX. Slider 1.0 ≈ 30% mixer, then VO duck."""
        duck = float(getattr(self, "_duck", 1.0) or 1.0)
        dip = float(getattr(self, "_dip", 1.0))
        level = float(getattr(self, "_level", 1.0))
        return max(0.0, min(1.0, float(self.music_volume) * 0.30 * duck * dip * level))

    def music_level(self):
        return float(getattr(self, "_level", 1.0))

    def set_music_level(self, level, seconds=1.5):
        """Bring the music to `level` (a share of its volume, 1.0 = normal) smoothly in `seconds`, whatever theme plays.
        The same level asked again does nothing (it can be asked every frame)."""
        level = max(0.0, min(1.0, float(level)))
        spec = getattr(self, "_level_spec", None)
        goal = spec[1] if spec is not None else float(getattr(self, "_level", 1.0))
        if abs(goal - level) < 1e-6:
            return
        if float(seconds) <= 0.0:
            self._level, self._level_spec = level, None
            self._push_music_volume("sounds.set_music_level")
            return
        self._level_spec = [float(getattr(self, "_level", 1.0)), level, float(seconds), 0.0]

    def _push_music_volume(self, where):
        if not self._end_fading and not self._fading_out:
            try:
                pygame.mixer.music.set_volume(self._music_out())
            except Exception:
                log_exc(where)

    def _tick_level(self, dt):
        """Every frame: where the music level is now (a smooth move toward the asked level)."""
        spec = getattr(self, "_level_spec", None)
        if spec is None:
            return
        start, goal, seconds, clock = spec
        clock += max(0.0, float(dt))
        spec[3] = clock
        x = max(0.0, min(1.0, clock / max(0.01, seconds)))
        self._level = start + (goal - start) * (x * x * (3.0 - 2.0 * x))
        if x >= 1.0:
            self._level = goal
            self._level_spec = None
        self._push_music_volume("sounds._tick_level")

    def fade_music(self, seconds, level=0.12, down=0.5, up=2.0):
        """Fade the music down to `level` (a share of its volume), keep it there for `seconds` in all, then bring it back
        in `up` seconds (the way back starts `up` seconds before the end, so the music is whole again just after).
        A fade already going on goes on from where the music is now."""
        down = max(0.05, float(down))
        up = max(0.05, float(up))
        hold = max(0.0, float(seconds) - down - up)
        self._dip_spec = [float(getattr(self, "_dip", 1.0)), max(0.0, min(1.0, float(level))), down, hold, up, 0.0]

    def _tick_dip(self, dt):
        """Every frame: where the faded music is now (smooth, down then up), and the music volume with it."""
        spec = getattr(self, "_dip_spec", None)
        if spec is None:
            return
        start, level, down, hold, up, clock = spec
        clock += max(0.0, float(dt))
        spec[5] = clock

        def smooth(x):
            x = max(0.0, min(1.0, x))
            return x * x * (3.0 - 2.0 * x)

        if clock < down:
            gain = start + (level - start) * smooth(clock / down)
        elif clock < down + hold:
            gain = level
        elif clock < down + hold + up:
            gain = level + (1.0 - level) * smooth((clock - down - hold) / up)
        else:
            gain = 1.0
            self._dip_spec = None
        if gain != getattr(self, "_dip", 1.0):
            self._dip = gain
            if not self._end_fading and not self._fading_out:
                try:
                    pygame.mixer.music.set_volume(self._music_out())
                except Exception:
                    log_exc("sounds._tick_dip")

    def set_music_volume(self, vol):
        self.music_volume = max(0.0, min(1.0, vol))
        if not self._end_fading and not self._fading_out:
            try:
                pygame.mixer.music.set_volume(self._music_out())
            except Exception:
                log_exc("sounds.set_music_volume")

    def play(self, name, volume=None, x=None):
        """Play SFX. Optional x (screen px) pans L/R; volume 0..1 overrides base."""
        if not self.enabled or getattr(self, "sfx_muted", False):
            return None
        snd = self.sounds.get(name)
        if not snd:
            return None
        if volume is not None:
            gain = max(0.0, min(1.0, float(volume))) * self.master_volume
        else:
            gain = self._base_volumes.get(name, 0.5) * self.master_volume
        ch = self._play_on_channel(snd, gain, x=x)
        fade = self.MUSIC_FADE.get(name)
        if fade is not None and ch is not None:
            try:
                self.fade_music(snd.get_length(), **fade)
            except Exception:
                log_exc("sounds.play")
        return ch

    def play_voice(self, name, x=None):
        """Play a long sound that `follow_voice` will keep in step with what it belongs to."""
        ch = self.play(name, x=x)
        if ch is not None:
            self._voices[name] = ch

    def follow_voice(self, name, x=None, alive=True, paused=False, fade_ms=150):
        """Every frame: pan the voice to x, hold it while the game is paused, cut it when its source is gone.
        True while the voice is still sounding."""
        ch = self._voices.get(name)
        snd = self.sounds.get(name)
        if ch is None or snd is None:
            return False
        try:
            busy = ch.get_busy() and ch.get_sound() is snd
        except Exception:
            busy = False
        if not busy:
            self._voices.pop(name, None)
            return False
        try:
            if not alive:
                self._voices.pop(name, None)
                snd.fadeout(int(fade_ms))
                return False
            if paused:
                ch.pause()
                return True
            ch.unpause()
            left, right = self._pan_lr(x, self._base_volumes.get(name, 0.5) * self.master_volume)
            ch.set_volume(left, right)
        except Exception:
            log_exc("sounds.follow_voice")
        return True

    def play_radio(self, name, volume=None):
        """A line on the radio (Sacha, src/wingman.py): its own reserved channel, never stolen by the effects; a new line
        cuts the one before (as its words on the screen replace the others). At the volume of the effects."""
        if not self.enabled or getattr(self, "sfx_muted", False):
            return None
        snd = self.sounds.get(name)
        if not snd:
            return None
        gain = float(volume) if volume is not None else self._base_volumes.get(name, RADIO_VOLUME)
        gain = max(0.0, min(1.0, gain)) * self.master_volume
        try:
            ch = pygame.mixer.Channel(self.RADIO_CHANNEL)
            ch.play(snd)
            ch.set_volume(gain, gain)
            return ch
        except Exception:
            log_exc("sounds.play_radio")
            return self._play_on_channel(snd, gain)

    def hold_radio(self, paused):
        """The radio holds its line while the game is paused."""
        if not self.enabled:
            return
        try:
            ch = pygame.mixer.Channel(self.RADIO_CHANNEL)
            if paused:
                ch.pause()
            else:
                ch.unpause()
        except Exception:
            log_exc("sounds.hold_radio")

    def stop_radio(self, fade_ms=120):
        if not self.enabled:
            return
        try:
            pygame.mixer.Channel(self.RADIO_CHANNEL).fadeout(int(fade_ms))
        except Exception:
            log_exc("sounds.stop_radio")

    def play_vo(self, name, volume=None):
        """Announcer: reserved channel, never stolen by SFX."""
        if not self.enabled or getattr(self, "sfx_muted", False):
            return
        snd = self.sounds.get(name)
        if not snd:
            return
        gain = (float(volume) if volume is not None else self._base_volumes.get(name, 0.88))
        gain = max(0.0, min(1.0, gain)) * self.master_volume
        try:
            ch = pygame.mixer.Channel(0)
            self._vo_channel = ch
            ch.play(snd)
            ch.set_volume(gain, gain)
            self._vo_t0 = pygame.time.get_ticks() * 0.001
            try:
                self._vo_len = float(snd.get_length())
            except Exception:
                self._vo_len = 2.5
        except Exception:
            self._play_on_channel(snd, gain)

    def play_achievement(self):
        """The announcer says "Achievement!". On the announcer channel (the music steps back) unless that one is busy
        with another voice (a level, game over): then on a free channel, so it never cuts the other."""
        if not self.enabled or getattr(self, "sfx_muted", False) or "achievement" not in self.sounds:
            return
        if self.vo_is_busy():
            self.play("achievement")
        else:
            self.play_vo("achievement", volume=0.92)

    def play_narration(self, path, volume=0.90):
        """A long recorded voice (the Adventure intro) on the announcer channel: the music steps back as for the announcer.
        The file is loaded when it starts and let go of when it stops. True when it plays."""
        self.stop_narration()
        if not self.enabled or getattr(self, "sfx_muted", False) or not path:
            return False
        try:
            snd = pygame.mixer.Sound(path)
            gain = max(0.0, min(1.0, float(volume))) * self.master_volume
            ch = pygame.mixer.Channel(0)
            ch.play(snd)
            ch.set_volume(gain, gain)
        except Exception:
            log_exc("sounds.play_narration")
            return False
        self._vo_channel = ch
        self._narration = snd
        self._vo_t0 = pygame.time.get_ticks() * 0.001
        try:
            self._vo_len = float(snd.get_length())
        except Exception:
            self._vo_len = 0.0
        return True

    def narration_busy(self):
        """True while the recorded voice started by play_narration is still speaking."""
        snd = getattr(self, "_narration", None)
        ch = getattr(self, "_vo_channel", None)
        if snd is None or ch is None:
            return False
        try:
            return bool(ch.get_busy()) and ch.get_sound() is snd
        except Exception:
            return False

    def stop_narration(self, fade_ms=250):
        """Stop the recorded voice (a short fade, not a click) and let go of its memory."""
        snd = getattr(self, "_narration", None)
        if snd is None:
            return
        self._narration = None
        try:
            ch = getattr(self, "_vo_channel", None)
            if ch is not None and ch.get_sound() is snd:
                if fade_ms and ch.get_busy():
                    ch.fadeout(int(fade_ms))
                else:
                    ch.stop()
        except Exception:
            log_exc("sounds.stop_narration")

    def vo_progress(self):
        """0..1 how far the current announcer clip has played."""
        if not self.vo_is_busy():
            return 1.0
        t0 = float(getattr(self, "_vo_t0", 0.0) or 0.0)
        ln = float(getattr(self, "_vo_len", 0.0) or 0.0)
        if ln <= 0.05:
            return 1.0
        now = pygame.time.get_ticks() * 0.001
        return max(0.0, min(1.0, (now - t0) / ln))

    def vo_is_busy(self):
        """True while the reserved announcer channel is playing."""
        ch = getattr(self, "_vo_channel", None)
        if ch is None:
            return False
        try:
            return bool(ch.get_busy())
        except Exception:
            return False

    def play_electric(self, active, x=None):
        """Loop electric crackle while edge shock is active. x pans to the wall."""
        if not self.enabled or getattr(self, "sfx_muted", False):
            if not active and self._electric_channel is not None:
                try:
                    self._electric_channel.stop()
                except Exception:
                    log_exc("sounds.play_electric")
                self._electric_channel = None
            return
        snd = self.sounds.get("electric")
        if not snd:
            return
        gain = self._base_volumes.get("electric", 0.35) * self.master_volume
        if active:
            if self._electric_channel is None or not self._electric_channel.get_busy():
                self._electric_channel = snd.play(loops=-1)
            ch = self._electric_channel
            if ch is not None:
                left, right = self._pan_lr(x, gain)
                try:
                    ch.set_volume(left, right)
                except Exception:
                    ch.set_volume(gain)
        else:
            if self._electric_channel is not None:
                self._electric_channel.stop()
                self._electric_channel = None

    def register_music(self, key, path):
        """Make a track of the player's own (a file of `musique_perso`) a theme like the others. No length is known for
        it: it loops natively and has no soft end-fade."""
        if self._music_paths.get(key) != path:
            self._music_paths[key] = path
        return True

    def _music_is_bad(self, key, path):
        """True for a custom track that failed to load and whose file has not changed since."""
        mark = self._bad_music.get(key)
        if mark is None:
            return False
        try:
            return mark == os.path.getmtime(path)
        except OSError:
            return True

    def play_music(self, key, loops=-1, fade_ms=None, fade_in_ms=None):
        """Request a theme. Cross-fades from the current one if needed: the old one fades out in `fade_ms`, the new one
        fades in in `fade_in_ms` (default: the same)."""
        fade = int(self.FADE_MS if fade_ms is None else fade_ms)
        fade_in = fade if fade_in_ms is None else int(fade_in_ms)
        if key not in self._music_paths:
            return
        path = self._music_paths.get(key)
        if not path:
            return
        if self._music_is_bad(key, path):
            return
        # Already on this track — never touch the stream (avoids MP3 reload hitch)
        if self._current_music == key and not self._fading_out:
            return
        if self._pending_music == key and self._fading_out:
            return

        self._loop_wait = 0.0
        self._loop_key = None

        if self._current_music is None and not self._fading_out:
            self._start_track(path, key, fade_ms=fade_in)
            return

        if self._current_music == key:
            return

        self._pending_music = key
        self._pending_fade_ms = fade_in
        if not self._fading_out:
            self._fading_out = True
            self._end_fading = False
            self._fade_timer = fade / 1000.0
            try:
                pygame.mixer.music.fadeout(fade)
            except Exception:
                self._finish_fade()

    # --- Space Invaders missions: sounds made from two short wavs ---
    def prepare_invader_sfx(self, pitches, pitch_step, saucer_seconds):
        """Build (once) the steps of the invaders, `pitches` copies each `pitch_step` higher than the one before,
        and the passage of the saucer, the short saucer sound waved to last `saucer_seconds`."""
        if not self.enabled:
            return
        key = (int(pitches), round(float(pitch_step), 4), round(float(saucer_seconds), 2))
        if getattr(self, "_invader_sfx_key", None) == key:
            return
        try:
            import sfx_synth
            init = pygame.mixer.get_init()
            if not init or init[1] != -16:
                return
            freq, _size, chans = init
            chans = max(1, int(chans))
            step, rate = sfx_synth.read_wav(os.path.join(SOUND_DIR, "invader_step.wav"))
            for i in range(int(pitches)):
                data = sfx_synth.resample(step, rate, freq, 1.0 + pitch_step * i)
                snd = pygame.mixer.Sound(buffer=sfx_synth.to_pcm(data, chans))
                snd.set_volume(1.0)
                self.sounds["invader_step_%d" % i] = snd
                self._base_volumes["invader_step_%d" % i] = 0.40
            saucer, rate = sfx_synth.read_wav(os.path.join(SOUND_DIR, "saucer.wav"))
            data = sfx_synth.undulating(saucer, rate, freq, float(saucer_seconds))
            snd = pygame.mixer.Sound(buffer=sfx_synth.to_pcm(data, chans))
            snd.set_volume(1.0)
            self.sounds["saucer_pass"] = snd
            self._base_volumes["saucer_pass"] = 0.50
            self._invader_sfx_key = key
        except Exception:
            log_exc("sounds.prepare_invader_sfx")

    def stop_sfx(self, name, fade_ms=200):
        """Cut a long sound (the saucer) short, softly."""
        snd = self.sounds.get(name)
        if snd is not None:
            try:
                snd.fadeout(int(fade_ms))
            except Exception:
                log_exc("sounds.stop_sfx")

    def stop_music(self):
        """Fade out to silence (e.g. entering gameplay)."""
        self._loop_wait = 0.0
        self._loop_key = None
        if self._current_music is None and not self._fading_out:
            return
        self._pending_music = None
        if not self._fading_out:
            self._fading_out = True
            self._end_fading = False
            self._fade_timer = self.FADE_MS / 1000.0
            try:
                pygame.mixer.music.fadeout(self.FADE_MS)
            except Exception:
                self._finish_fade()

    def _start_track(self, path, key, fade_ms=None):
        try:
            fade = int(self.FADE_MS if fade_ms is None else fade_ms)
            pygame.mixer.music.load(path)
            pygame.mixer.music.set_volume(self._music_out())
            # Native loop: no mid-track reload (that was the rare hitch)
            pygame.mixer.music.play(-1, fade_ms=fade)
            self._current_music = key
            self._fading_out = False
            self._pending_music = None
            self._music_elapsed = 0.0
            self._music_duration = self._music_durations.get(key)
            self._end_fading = False
            self._loop_wait = 0.0
            self._loop_key = None
        except Exception as e:
            print("Music play failed:", e)
            self._current_music = None
            self._fading_out = False
            if str(key).startswith("custom:"):
                try:
                    self._bad_music[key] = os.path.getmtime(path)       # a broken file of the player: asked once, not every frame
                except OSError:
                    self._bad_music[key] = 0.0

    def _finish_fade(self):
        self._fading_out = False
        self._end_fading = False
        self._current_music = None
        self._music_elapsed = 0.0
        pending = self._pending_music
        fade = getattr(self, "_pending_fade_ms", None)
        self._pending_music = None
        self._pending_fade_ms = None
        if pending:
            path = self._music_paths.get(pending)
            if path and os.path.exists(path):
                self._start_track(path, pending, fade_ms=fade)

    def _tick_duck(self, dt):
        """Ramp OST down for announcer VO and in-game pause."""
        target = 1.0
        speed_in, speed_out = self.DUCK_IN, self.DUCK_OUT
        if self.vo_is_busy():
            target = min(target, self.DUCK_LEVEL)
        if getattr(self, "pause_duck", False):
            target = min(target, self.PAUSE_DUCK)
            speed_in, speed_out = self.PAUSE_IN, self.PAUSE_OUT
        cur = float(getattr(self, "_duck", 1.0) or 1.0)
        speed = speed_in if target < cur else speed_out
        if speed <= 0:
            cur = target
        else:
            k = min(1.0, dt / speed)
            cur = cur + (target - cur) * k
        if abs(cur - target) < 0.01:
            cur = target
        if cur != getattr(self, "_duck", 1.0):
            self._duck = cur
            if not self._end_fading and not self._fading_out:
                try:
                    pygame.mixer.music.set_volume(self._music_out())
                except Exception:
                    log_exc("sounds._tick_duck")
        else:
            self._duck = cur

    def update(self, dt):
        """Call each frame: VO duck + finish a theme crossfade."""
        try:
            self._tick_duck(dt)
            self._tick_dip(dt)
            self._tick_level(dt)
        except Exception:
            log_exc("sounds.update")
        if not self._fading_out:
            return
        self._fade_timer -= dt
        if self._fade_timer > 0:
            return
        try:
            pygame.mixer.music.stop()
        except Exception:
            log_exc("sounds.update")
        self._finish_fade()

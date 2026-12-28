"""
Help screen (2 pages: scenario / points, then Phenix & Shield).

Extracted from game.py (Game._build_help_icons, Game._draw_help_page).
The functions take the Game object as `game` and behave exactly as before;
Game keeps thin methods with the old names that call them.
"""
import pygame

import bindings
import fonts
import menu_ui
import terminal_art as ui
import os

from settings import BASE_WIDTH, asset_path
from i18n import t, t_help, t_list
from errlog import log_exc
from phenix_art import ship_size

HELP_TITLE_Y = 4            # the glyphs of "PHENIX REBIRTH" sit 19 to 67 px below this
HELP_SUB_Y = 72            # the subtitle's glyphs start 9 px below: clear of the title (they touched it) and of the text under


def help_lines(section):
    """The lines of a help section with the keys and buttons the player really set (Options > Keys and buttons)."""
    values = bindings.help_values(t)
    return [bindings.fill(line, values) for line in t_list(section)]


def help_tip():
    """The caption under the Phenix and Shield columns: the key and the button of the ship's special."""
    return bindings.fill("{kb_phenix}  \u00b7  {pad_phenix}", bindings.help_values(t))


HELP_PHENIX_SHIP_H = 80          # height of the Phenix itself in the help icons (not of its canvas)


def fit_art(surf, box_h=90, ship_h=None):
    """`surf` shrunk so that its content is `box_h` high.

    By default the content is what the picture shows (its picture is cropped to it first). With `ship_h`, the
    height of the ship inside `surf` (the margin around it left out), the whole picture is scaled by the ship and
    not cropped: the ship keeps its size and its place however far its wings go."""
    if surf is None:
        return None
    if ship_h:
        sc = box_h / float(max(1, ship_h))
        return pygame.transform.smoothscale(
            surf, (max(1, int(surf.get_width() * sc)), max(1, int(surf.get_height() * sc))))
    try:
        r = surf.get_bounding_rect(min_alpha=24)
    except Exception:
        r = surf.get_rect()
    if r.width < 2 or r.height < 2:
        src = surf
    else:
        src = surf.subsurface(r).copy()
    sc = box_h / max(1, src.get_height())
    return pygame.transform.smoothscale(
        src, (max(1, int(src.get_width() * sc)), box_h)
    )


def build_help_icons(game):

    """Sprites for the help screen score table."""
    from enemy import Enemy, BigBird
    e1 = Enemy(0, 0, stage=1)
    e2 = Enemy(0, 0, stage=2)
    g3 = BigBird(0, 0, stage=3)
    g4 = BigBird(0, 0, stage=4)
    game.help_icons = {
        "bird1": e1,
        "bird2": e2,
        "garg3": g3,
        "garg4": g4,
    }
    boss_frames = []
    ch = 36
    for i in range(4):
        path = asset_path("sprites", f"boss_core_{i:02d}.png")
        if not os.path.isfile(path):
            continue
        try:
            core_img = pygame.image.load(path).convert_alpha()
            scale = ch / max(1, core_img.get_height())
            cw = max(1, int(core_img.get_width() * scale))
            boss_frames.append(pygame.transform.smoothscale(core_img, (cw, ch)))
        except Exception:
            log_exc("help_screen.build_help_icons")
    if not boss_frames:
        try:
            core_img = pygame.image.load(asset_path("sprites", "boss_core.png")).convert_alpha()
            scale = ch / max(1, core_img.get_height())
            cw = max(1, int(core_img.get_width() * scale))
            boss_frames.append(pygame.transform.smoothscale(core_img, (cw, ch)))
        except Exception:
            core = pygame.Surface((36, 40), pygame.SRCALPHA)
            pygame.draw.ellipse(core, (40, 90, 70), (4, 4, 28, 32))
            boss_frames.append(core)
    import enemy_motion
    bank = enemy_motion.rows("core", 32)
    if bank:
        boss_frames = [pygame.transform.smoothscale(f, boss_frames[0].get_size()) for f in bank[0]]
    game.help_icons["boss_frames"] = boss_frames
    game.help_icons["boss"] = boss_frames[0]
    # Ship + Phenix form for help page 2
    try:
        ship = pygame.image.load(asset_path("sprites", "player_ship.png")).convert_alpha()
        sh = 72
        scale = sh / max(1, ship.get_height())
        sw = max(1, int(ship.get_width() * scale))
        game.help_icons["ship"] = pygame.transform.smoothscale(ship, (sw, sh))
    except Exception:
        game.help_icons["ship"] = None
    phenix_dir = asset_path("sprites", "phenix")
    frames = []
    for i in range(8):
        path = os.path.join(phenix_dir, f"phenix_{i:02d}.png")
        if not os.path.isfile(path):
            continue
        try:
            img = pygame.image.load(path).convert_alpha()
        except Exception:
            continue
        # the scale comes from the ship, not from its canvas: the canvas has a margin around the ship
        scale = HELP_PHENIX_SHIP_H / max(1, ship_size(img)[1])
        frames.append(pygame.transform.smoothscale(
            img, (max(1, int(img.get_width() * scale)), max(1, int(img.get_height() * scale)))))
    game.help_icons["phenix_ship_h"] = HELP_PHENIX_SHIP_H if frames else None
    if not frames:
        for name in ("phenix_04.png", "morph_03.png", "phenix_00.png"):
            path = os.path.join(phenix_dir, name)
            if os.path.isfile(path):
                try:
                    img = pygame.image.load(path).convert_alpha()
                    padded = name.startswith("phenix_")           # morph frames have no margin
                    scale = HELP_PHENIX_SHIP_H / max(1, ship_size(img)[1] if padded else img.get_height())
                    frames.append(pygame.transform.smoothscale(
                        img, (max(1, int(img.get_width() * scale)), max(1, int(img.get_height() * scale)))))
                    game.help_icons["phenix_ship_h"] = HELP_PHENIX_SHIP_H if padded else None
                    break
                except Exception:
                    log_exc("help_screen.build_help_icons")
    game.help_icons["phenix_frames"] = frames
    game.help_icons["phenix"] = frames[0] if frames else None
    try:
        shs = pygame.image.load(asset_path("sprites", "player_ship_shield.png")).convert_alpha()
        hh = 72
        sc = hh / max(1, shs.get_height())
        game.help_icons["ship_shield"] = pygame.transform.smoothscale(
            shs, (max(1, int(shs.get_width() * sc)), hh)
        )
    except Exception:
        game.help_icons["ship_shield"] = None
    sframes = []
    sdir = asset_path("sprites", "shield")
    if os.path.isdir(sdir):
        for name in ("loop_00.png", "loop_01.png", "loop_02.png", "loop_03.png"):
            path = os.path.join(sdir, name)
            if not os.path.isfile(path):
                continue
            try:
                sframes.append(pygame.image.load(path).convert_alpha())
            except Exception:
                continue
    game.help_icons["shield_fx"] = sframes
    game.help_icons["shield_frames"] = sframes
    game.help_icons["shield"] = sframes[0] if sframes else game.help_icons.get("ship_shield")


def draw_help_page(game, surface, page, y_off):
    """Draw help page 0 (scenario/points) or 1 (PHENIX). y_off shifts content."""
    def yy(y):
        return int(y + y_off)

    if not getattr(game, "started", False):
        surface.blit(ui.menu_art.horizon(False), (0, yy(0)))
    title = game._txt(game.big_font, "PHENIX REBIRTH", menu_ui.TITLE)
    if 5 <= yy(47) < surface.get_height()-5:
        ui.menu_art.rule(surface, yy(47), title.get_width())
    surface.blit(title, (BASE_WIDTH // 2 - title.get_width() // 2, yy(HELP_TITLE_Y)))
    sub = game._txt(game.font, t("subtitle"), ui.ICE)
    surface.blit(sub, (BASE_WIDTH // 2 - sub.get_width() // 2, yy(HELP_SUB_Y)))

    if page <= 0:
        left = menu_ui.panel(surface, (28, yy(120), 656, 528))
        right = menu_ui.panel(surface, (700, yy(120), 552, 528))
        sections = [(t_help("scenario_h"), t_list("scenario"), "story"),
                    (t_help("howto_h"), t_list("howto"), "play"),
                    (t_help("controls_h"), help_lines("controls"), "options")]
        step = min(31, 354 // max(1, sum(len(lines) for _,lines,_ in sections)))
        y = left.y + 14
        for heading, lines, symbol in sections:
            ui.menu_art.glyph(surface, symbol, left.x+36, y+18, ui.ICE)
            head = ui.fit(game._txt(game.medium_font, heading, ui.GOLD), left.w-82)
            surface.blit(head, (left.x+62, y))
            y += 41
            for line in lines:
                img = game._txt(fonts.body(min(24,step)), line, (215,229,245))
                surface.blit(ui.fit(img, left.w-48), (left.x+24,y))
                y += step
            y += 10
        col_r = right.x + 22
        y = 134
        head = game._txt(game.medium_font, t_help("points_h"), ui.GOLD)
        surface.blit(head, (col_r, yy(y)))
        ui.rail(surface, col_r, yy(y+44), right.w-44)
        y += 53
        score_rows = [
            ("bird1", t_help("enemy_s1"), "10"),
            ("bird2", t_help("enemy_s2"), "20"),
            ("garg3", t_help("enemy_s3"), "30"),
            ("garg4", t_help("enemy_s4"), "40"),
            ("boss", t_help("enemy_boss"), "500"),
        ]
        for key, label, pts in score_rows:
            ix, iy = col_r + 34, yy(y + 31)
            pygame.draw.rect(surface, (11,29,48), (col_r,yy(y),right.w-44,60), border_radius=8)
            pygame.draw.circle(surface, ui.DARK, (ix,iy), 28)
            pygame.draw.circle(surface, ui.STEEL, (ix,iy), 28, 1)
            if key == "bird1" and "bird1" in game.help_icons:
                game._draw_help_bird(surface, game.help_icons["bird1"], ix, iy, phase=0.0)
            elif key == "bird2" and "bird2" in game.help_icons:
                game._draw_help_bird(surface, game.help_icons["bird2"], ix, iy, phase=1.7)
            elif key == "garg3" and "garg3" in game.help_icons:
                game._draw_help_gargoyle(surface, game.help_icons["garg3"], ix, iy, 0.5)
            elif key == "garg4" and "garg4" in game.help_icons:
                game._draw_help_gargoyle(surface, game.help_icons["garg4"], ix, iy, 0.5)
            elif key == "boss":
                bframes = game.help_icons.get("boss_frames") or []
                img = None
                if bframes:
                    idx = int(getattr(game, "help_anim_t", 0.0) * 2 * len(bframes)) % len(bframes)
                    img = bframes[idx]
                else:
                    img = game.help_icons.get("boss")
                if img is not None:
                    surface.blit(img, (ix - img.get_width() // 2, iy - img.get_height() // 2))
            ls = ui.fit(game._txt(fonts.text(21), label, (213,230,248)), 421)
            surface.blit(ls, (col_r+76, yy(y+4)))
            ps = game._txt(fonts.text(19), pts + " " + t_help("pts"), (116,239,199))
            surface.blit(ps, (col_r+76, yy(y+30)))
            y += 65
        vet = t_help("vet_note")
        y += 11
        for line in (vet if isinstance(vet, list) else [vet]) + [t_help("bonus_lives")]:
            note = ui.fit(game._txt(fonts.body(21), line, ui.ICE), right.w-44)
            surface.blit(note, (col_r, yy(y)))
            y += 26
    else:
        # Page 2 — Phenix (left) + Shield (right), same ship size
        def _fit(surf, box_h=90, ship_h=None):
            return fit_art(surf, box_h, ship_h)

        body_font = getattr(game, "help_small", None) or fonts.body(20)

        def _text_col(header, lines, hx, col_w, hcol, y0):
            s = game._txt(game.medium_font, header, hcol)
            surface.blit(s, (hx + (col_w - s.get_width()) // 2, yy(y0)))
            ui.rail(surface, hx, yy(y0+42), col_w, hcol)
            y = y0 + 53
            for line in lines:
                ls = ui.fit(game._txt(body_font, line, (217,231,247)), col_w)
                surface.blit(ls, (hx, yy(y)))
                y += line_step
            tip = ui.fit(game._txt(body_font, help_tip(), ui.GOLD), col_w-48)
            badge = tip.get_rect(center=(hx+col_w//2, yy(413)))
            menu_ui.panel(surface, badge.inflate(36,10), radius=7, edge=hcol, edge_w=1)
            surface.blit(tip, badge)

        def _fit_shield(hull, fx, hull_h=90):
            """Same hull size as idle; dome may overflow the box."""
            if hull is None:
                return _fit(fx, hull_h)
            try:
                r = hull.get_bounding_rect(min_alpha=24)
                hsrc = hull.subsurface(r).copy() if r.width > 1 else hull
            except Exception:
                hsrc = hull
            sc = hull_h / max(1, hsrc.get_height())
            hs = pygame.transform.smoothscale(
                hsrc, (max(1, int(hsrc.get_width() * sc)), hull_h)
            )
            if fx is None:
                return hs
            fs = pygame.transform.smoothscale(
                fx, (max(1, int(fx.get_width() * sc)), max(1, int(fx.get_height() * sc)))
            )
            cw = max(hs.get_width(), fs.get_width())
            ch = max(hs.get_height(), fs.get_height())
            canvas = pygame.Surface((cw, ch), pygame.SRCALPHA)
            canvas.blit(hs, ((cw - hs.get_width()) // 2, (ch - hs.get_height()) // 2))
            canvas.blit(fs, ((cw - fs.get_width()) // 2, (ch - fs.get_height()) // 2))
            return canvas

        def _art_row(hx, col_w, art_left, art_right, hcol, art_y, right_is_shield=False, hull_h=90, right_ship_h=None):
            left = _fit(art_left, hull_h)
            right = _fit_shield(art_left, art_right, hull_h) if right_is_shield else _fit(art_right, hull_h, right_ship_h)
            arrow = game._txt(game.medium_font, ">>>", hcol)
            cx, cy = hx + col_w//2, yy(art_y + hull_h//2)
            for side, img in ((-1, left), (0, arrow), (1, right)):
                if img is not None:
                    surface.blit(img, img.get_rect(center=(cx + side*ui.SHIP_OFFSET, cy)))

        tnow = float(getattr(game, "help_anim_t", 0.0))
        pframes = game.help_icons.get("phenix_frames") or []
        phenix = pframes[int(tnow * 10.0) % len(pframes)] if pframes else game.help_icons.get("phenix")
        sframes = game.help_icons.get("shield_frames") or []
        bubble = sframes[int(tnow * 8.0) % len(sframes)] if sframes else game.help_icons.get("shield")
        col_w = 550
        lx, rx = 56, 674
        phoenix_lines, shield_lines = help_lines("phenix"), help_lines("shield")
        line_step = min(27, 204 // max(1,len(phoenix_lines),len(shield_lines)))
        art_y = 495
        for hx, title, lines, ink in ((lx, "PHENIX", phoenix_lines, (255,172,80)),
                                      (rx, "SHIELD", shield_lines, ui.ICE)):
            menu_ui.panel(surface, (hx-25,yy(120),col_w+50,534), edge=ink, edge_w=1)
            _text_col(title, lines, hx, col_w, ink, 133)
            ui.ship_grid(surface, hx, yy(art_y+45), col_w, ink, tnow)
        _art_row(lx, col_w, game.help_icons.get("ship"), phenix, (255, 160, 80), art_y,
                 right_ship_h=game.help_icons.get("phenix_ship_h"))
        _art_row(rx, col_w, game.help_icons.get("ship_shield"), bubble, (120, 200, 255), art_y, right_is_shield=True)

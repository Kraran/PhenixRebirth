"""
Internationalization (i18n) for UI strings.

Supported languages: fr, en, es, de, it, pt, nl, pl, tr, sv, no, da, ru.
Use set_lang(code), then t("key") / t_help(...) / t_list(...) / get_credits_lines().
UI, help (2 pages including Phenix) and credits are fully localized.
Language choice is persisted in settings.json.
Audio mix and in-game track are localized and stored in settings.json.
Announcer samples (level 1–21, ship welcome) are English-only audio, not i18n keys.
"""
LANGS = [
    ("fr", "Français"),
    ("en", "English"),
    ("es", "Español"),
    ("de", "Deutsch"),
    ("it", "Italiano"),
    ("pt", "Português"),
    ("nl", "Nederlands"),
    ("pl", "Polski"),
    ("tr", "Türkçe"),
    ("sv", "Svenska"),
    ("no", "Norsk"),
    ("da", "Dansk"),
    ("ru", "Русский"),
]

LANG_CODES = [c for c, _ in LANGS]

# key -> {lang: text}
T = {
    "report_failed": {
        "fr": "MISSION ÉCHOUÉE", "en": "MISSION FAILED", "es": "MISIÓN FALLIDA", "de": "MISSION GESCHEITERT",
        "it": "MISSIONE FALLITA", "pt": "MISSÃO FALHADA", "nl": "MISSIE MISLUKT", "pl": "MISJA NIEUDANA",
        "tr": "GÖREV BAŞARISIZ", "sv": "UPPDRAG MISSLYCKAT", "no": "OPPDRAG MISLYKTES", "da": "MISSION MISLYKKEDES",
        "ru": "МИССИЯ ПРОВАЛЕНА",
    },
    "report_balance": {
        "fr": "Solde", "en": "Balance", "es": "Saldo", "de": "Guthaben", "it": "Saldo", "pt": "Saldo",
        "nl": "Saldo", "pl": "Saldo", "tr": "Bakiye", "sv": "Saldo", "no": "Saldo", "da": "Saldo", "ru": "Баланс",
    },
    "report_change": {
        "fr": "Crédits nets", "en": "Net credits", "es": "Créditos netos", "de": "Netto-Credits",
        "it": "Crediti netti", "pt": "Créditos líquidos", "nl": "Netto credits", "pl": "Kredyty netto",
        "tr": "Net kredi", "sv": "Nettokrediter", "no": "Nettokreditter", "da": "Nettokreditter", "ru": "Итог кредитов",
    },
    "report_salvage": {
        "fr": "Récupération", "en": "Salvage", "es": "Rescate", "de": "Bergung", "it": "Recupero",
        "pt": "Recuperação", "nl": "Berging", "pl": "Odzysk", "tr": "Kurtarma", "sv": "Bärgning",
        "no": "Berging", "da": "Bjærgning", "ru": "Сбор деталей",
    },
    # Main menu
    "game_over": {
        "fr": "GAME OVER", "en": "GAME OVER", "es": "GAME OVER", "de": "GAME OVER",
        "it": "GAME OVER", "pt": "GAME OVER", "nl": "GAME OVER", "pl": "GAME OVER",
        "tr": "GAME OVER", "sv": "GAME OVER", "no": "GAME OVER", "da": "GAME OVER",
        "ru": "GAME OVER",
    },
    "play": {
        "fr": "JOUER", "en": "PLAY", "es": "JUGAR", "de": "SPIELEN", "it": "GIOCA",
        "pt": "JOGAR", "nl": "SPELEN", "pl": "GRAJ", "tr": "OYNA", "sv": "SPELA",
        "no": "SPILL", "da": "SPIL", "ru": "ИГРАТЬ",
    },

    "story": {
        "fr": "AVENTURE", "en": "ADVENTURE", "es": "AVENTURA", "de": "ABENTEUER",
        "it": "AVVENTURA", "pt": "AVENTURA", "nl": "AVONTUUR", "pl": "PRZYGODA",
        "tr": "MACERA", "sv": "ÄVENTYR", "no": "EVENTYR", "da": "EVENTYR",
        "ru": "ПРИКЛЮЧЕНИЕ",
    },
    # the main-menu entry of the Adventure: its name
    "story_menu": {
        "fr": "AVENTURE", "en": "ADVENTURE", "es": "AVENTURA", "de": "ABENTEUER",
        "it": "AVVENTURA", "pt": "AVENTURA", "nl": "AVONTUUR", "pl": "PRZYGODA",
        "tr": "MACERA", "sv": "ÄVENTYR", "no": "EVENTYR", "da": "EVENTYR",
        "ru": "ПРИКЛЮЧЕНИЕ",
    },
    "addon": {
        "fr": "ADD-ON", "en": "ADD-ON", "es": "ADD-ON", "de": "ADD-ON",
        "it": "ADD-ON", "pt": "ADD-ON", "nl": "ADD-ON", "pl": "ADD-ON",
        "tr": "ADD-ON", "sv": "ADD-ON", "no": "ADD-ON", "da": "ADD-ON",
        "ru": "ADD-ON",
    },
    "addon_missing": {
        "fr": "Place mame.exe et les roms dans addon\\mame",
        "en": "Put mame.exe and the roms in addon\\mame",
        "es": "Pon mame.exe y las roms en addon\\mame",
        "de": "Lege mame.exe und ROMs nach addon\\mame",
        "it": "Metti mame.exe e le rom in addon\\mame",
        "pt": "Põe mame.exe e as roms em addon\\mame",
        "nl": "Zet mame.exe en roms in addon\\mame",
        "pl": "Umieść mame.exe i ROM-y w addon\\mame",
        "tr": "mame.exe ve ROM dosyalarını addon\\mame klasörüne koy",
        "sv": "Lägg mame.exe och roms i addon\\mame",
        "no": "Legg mame.exe og roms i addon\\mame",
        "da": "Læg mame.exe og roms i addon\\mame",
        "ru": "Положи mame.exe и ROM-файлы в addon\\mame",
    },
    "story_hangar": {
        "fr": "HANGAR", "en": "HANGAR", "es": "HANGAR", "de": "HANGAR",
        "it": "HANGAR", "pt": "HANGAR", "nl": "HANGAR", "pl": "HANGAR",
        "tr": "HANGAR", "sv": "HANGAR", "no": "HANGAR", "da": "HANGAR",
        "ru": "АНГАР",
    },
    "story_map": {
        "fr": "CARTE DES MISSIONS", "en": "MISSION MAP", "es": "MAPA DE MISIONES",
        "de": "MISSIONSKARTE", "it": "MAPPA MISSIONI", "pt": "MAPA DE MISSÕES",
        "nl": "MISSIEKAART", "pl": "MAPA MISJI", "tr": "GÖREV HARİTASI",
        "sv": "UPPDRAGSKARTA", "no": "OPPDRAGSKART", "da": "MISSIONSKORT",
        "ru": "КАРТА МИССИЙ",
    },
    "story_log": {
        "fr": "HISTORIQUE", "en": "STORY LOG", "es": "HISTORIAL", "de": "PROTOKOLL",
        "it": "CRONISTORIA", "pt": "HISTÓRICO", "nl": "LOGBOEK", "pl": "DZIENNIK",
        "tr": "KAYIT", "sv": "LOGG", "no": "LOGG", "da": "LOG",
        "ru": "ЖУРНАЛ",
    },
    "story_tab_log": {
        "fr": "HISTORIQUE", "en": "LOG", "es": "HISTORIAL", "de": "LOG",
        "it": "LOG", "pt": "LOG", "nl": "LOG", "pl": "LOG",
        "tr": "LOG", "sv": "LOGG", "no": "LOGG", "da": "LOG", "ru": "ЖУРНАЛ",
    },
    "story_tab_hangar": {
        "fr": "HANGAR", "en": "HANGAR", "es": "HANGAR", "de": "HANGAR",
        "it": "HANGAR", "pt": "HANGAR", "nl": "HANGAR", "pl": "HANGAR",
        "tr": "HANGAR", "sv": "HANGAR", "no": "HANGAR", "da": "HANGAR", "ru": "АНГАР",
    },
    "story_tab_map": {
        "fr": "CARTE", "en": "MAP", "es": "MAPA", "de": "KARTE",
        "it": "MAPPA", "pt": "MAPA", "nl": "KAART", "pl": "MAPA",
        "tr": "HARİTA", "sv": "KARTA", "no": "KART", "da": "KORT", "ru": "КАРТА",
    },
    "story_map_empty": {
        "fr": "Aucune mission disponible pour l'instant.",
        "en": "No missions available yet.",
        "es": "Aún no hay misiones.",
        "de": "Noch keine Missionen.",
        "it": "Nessuna missione disponibile.",
        "pt": "Ainda sem missões.",
        "nl": "Nog geen missies.",
        "pl": "Brak misji.",
        "tr": "Henüz görev yok.",
        "sv": "Inga uppdrag ännu.",
        "no": "Ingen oppdrag ennå.",
        "da": "Ingen missioner endnu.",
        "ru": "Миссий пока нет.",
    },
    "story_log_empty": {
        "fr": "Aucune mission enregistrée.",
        "en": "No missions logged.",
        "es": "Sin misiones registradas.",
        "de": "Kein Protokoll.",
        "it": "Nessuna missione registrata.",
        "pt": "Sem missões registadas.",
        "nl": "Geen missies gelogd.",
        "pl": "Brak wpisów.",
        "tr": "Kayıt yok.",
        "sv": "Ingen logg.",
        "no": "Ingen logg.",
        "da": "Ingen log.",
        "ru": "Журнал пуст.",
    },
    "story_locked": {
        "fr": "VERROUILLÉ", "en": "LOCKED", "es": "BLOQUEADO", "de": "GESPERRT",
        "it": "BLOCCATO", "pt": "BLOQUEADO", "nl": "GESLOTEN", "pl": "ZAMKNIĘTE",
        "tr": "KİLİTLİ", "sv": "LÅST", "no": "LÅST", "da": "LÅST",
        "ru": "ЗАКРЫТО",
    },
    "story_workshop": {
        "fr": "ATELIER", "en": "WORKSHOP", "es": "TALLER", "de": "WERKSTATT",
        "it": "OFFICINA", "pt": "OFICINA", "nl": "WERKPLAATS", "pl": "WARSZTAT",
        "tr": "ATÖLYE", "sv": "VERKSTAD", "no": "VERKSTED", "da": "VÆRKSTED",
        "ru": "МАСТЕРСКАЯ",
    },
    "story_stat_lives": {
        "fr": "VIES", "en": "LIVES", "es": "VIDAS", "de": "LEBEN",
        "it": "VITE", "pt": "VIDAS", "nl": "LEVENS", "pl": "ŻYCIA",
        "tr": "CAN", "sv": "LIV", "no": "LIV", "da": "LIV", "ru": "ЖИЗНИ",
    },
    "story_stat_speed": {
        "fr": "VITESSE", "en": "SPEED", "es": "VELOCIDAD", "de": "TEMPO",
        "it": "VELOCITÀ", "pt": "VELOCIDADE", "nl": "SNELHEID", "pl": "PRĘDKOŚĆ",
        "tr": "HIZ", "sv": "FART", "no": "FART", "da": "HASTIGHED", "ru": "СКОРОСТЬ",
    },
    "story_stat_dome": {
        "fr": "DÔME", "en": "DOME", "es": "DOMO", "de": "DOM",
        "it": "DOMO", "pt": "DOMO", "nl": "KOEPEL", "pl": "KOPUŁA",
        "tr": "KUBBE", "sv": "DOM", "no": "DOME", "da": "DOME", "ru": "КУПОЛ",
    },
    "story_stat_wall": {
        "fr": "MURS", "en": "WALLS", "es": "MUROS", "de": "WÄNDE",
        "it": "MURI", "pt": "PAREDES", "nl": "MUREN", "pl": "ŚCIANY",
        "tr": "DUVAR", "sv": "VÄGGAR", "no": "VEGGER", "da": "VÆGGE", "ru": "СТЕНЫ",
    },
    "story_wall_instant": {
        "fr": "INSTANT", "en": "INSTANT", "es": "INMEDIATO", "de": "SOFORT",
        "it": "SUBITO", "pt": "IMEDIATO", "nl": "DIRECT", "pl": "OD RAZU",
        "tr": "ANINDA", "sv": "DIREKT", "no": "DIREKTE", "da": "STRAKS",
        "ru": "СРАЗУ",
    },
    "story_wall_slow": {
        "fr": "LENT", "en": "SLOW", "es": "LENTO", "de": "LANGSAM",
        "it": "LENTO", "pt": "LENTO", "nl": "TRAAG", "pl": "WOLNY",
        "tr": "YAVAŞ", "sv": "LÅNGSAM", "no": "TREG", "da": "LANGSOM",
        "ru": "МЕДЛЕННО",
    },
    "story_wall_immune": {
        "fr": "IMMUNISÉ", "en": "IMMUNE", "es": "INMUNE", "de": "IMMUN",
        "it": "IMMUNE", "pt": "IMUNE", "nl": "IMMUN", "pl": "ODPORNY",
        "tr": "BAĞIŞIK", "sv": "IMMUN", "no": "IMMUN", "da": "IMMUN",
        "ru": "ИММУНИТЕТ",
    },
    "story_shop_speed80": {
        "fr": "Vitesse 80%", "en": "Speed 80%", "es": "Velocidad 80%", "de": "Tempo 80%",
        "it": "Velocità 80%", "pt": "Velocidade 80%", "nl": "Snelheid 80%",
        "pl": "Prędkość 80%", "tr": "Hız %80", "sv": "Fart 80%", "no": "Fart 80%",
        "da": "Hastighed 80%", "ru": "Скорость 80%",
    },
    "story_shop_lives2": {
        "fr": "Vies 2", "en": "Lives 2", "es": "Vidas 2", "de": "Leben 2",
        "it": "Vite 2", "pt": "Vidas 2", "nl": "Levens 2", "pl": "Życia 2",
        "tr": "Can 2", "sv": "Liv 2", "no": "Liv 2", "da": "Liv 2", "ru": "Жизни 2",
    },
    "story_shop_dome": {
        "fr": "Dôme durée", "en": "Dome duration", "es": "Duración del domo", "de": "Dom-Dauer",
        "it": "Durata domo", "pt": "Duração do domo", "nl": "Koepelduur", "pl": "Czas kopuły",
        "tr": "Kubbe süresi", "sv": "Domtid", "no": "Dometid", "da": "Dome-tid",
        "ru": "Длительность купола",
    },
    "story_hint": {
        "fr": "Gauche / Droite  écran   Haut / Bas  atelier   A/Entrée  acheter   B/Échap  retour",
        "en": "Left / Right  pane   Up / Down  workshop   A/Enter  buy   B/Esc  back",
        "es": "Izq / Der  pantalla   Arr / Abj  taller   A/Enter  comprar   B/Esc  atrás",
        "de": "Links / Rechts  Ansicht   Hoch / Runter  Werkstatt   A/Enter  kaufen   B/Esc  zurück",
        "it": "Sx / Dx  schermo   Su / Giù  officina   A/Invio  compra   B/Esc  indietro",
        "pt": "Esq / Dir  ecrã   Cima / Baixo  oficina   A/Enter  comprar   B/Esc  voltar",
        "nl": "Links / Rechts  scherm   Op / Neer  werkplaats   A/Enter  koop   B/Esc  terug",
        "pl": "Lewo / Prawo  ekran   Góra / Dół  warsztat   A/Enter  kup   B/Esc  wstecz",
        "tr": "Sol / Sağ  ekran   Yukarı / Aşağı  atölye   A/Enter  al   B/Esc  geri",
        "sv": "Vänster / Höger  vy   Upp / Ner  verkstad   A/Enter  köp   B/Esc  tillbaka",
        "no": "Venstre / Høyre  skjerm   Opp / Ned  verksted   A/Enter  kjøp   B/Esc  tilbake",
        "da": "Venstre / Højre  skærm   Op / Ned  værksted   A/Enter  køb   B/Esc  tilbage",
        "ru": "Влево / Вправо  экран   Вверх / Вниз  мастерская   A/Enter  купить   B/Esc  назад",
    },

    "story_hint_map": {
        "fr": "Haut / Bas  mission   A/Entrée  lancer   Gauche / Droite  écran   B/Échap  retour",
        "en": "Up / Down  mission   A/Enter  launch   Left / Right  pane   B/Esc  back",
        "es": "Arr / Abj  misión   A/Enter  lanzar   Izq / Der  pantalla   B/Esc  atrás",
        "de": "Hoch / Runter  Mission   A/Enter  starten   Links / Rechts  Ansicht   B/Esc  zurück",
        "it": "Su / Giù  missione   A/Invio  avvia   Sx / Dx  schermo   B/Esc  indietro",
        "pt": "Cima / Baixo  missão   A/Enter  lançar   Esq / Dir  ecrã   B/Esc  voltar",
        "nl": "Op / Neer  missie   A/Enter  start   Links / Rechts  scherm   B/Esc  terug",
        "pl": "Góra / Dół  misja   A/Enter  start   Lewo / Prawo  ekran   B/Esc  wstecz",
        "tr": "Yukarı / Aşağı  görev   A/Enter  başlat   Sol / Sağ  ekran   B/Esc  geri",
        "sv": "Upp / Ner  uppdrag   A/Enter  starta   Vänster / Höger  vy   B/Esc  tillbaka",
        "no": "Opp / Ned  oppdrag   A/Enter  start   Venstre / Høyre  skjerm   B/Esc  tilbake",
        "da": "Op / Ned  mission   A/Enter  start   Venstre / Højre  skærm   B/Esc  tilbage",
        "ru": "Вверх / Вниз  миссия   A/Enter  старт   Влево / Вправо  экран   B/Esc  назад",
    },
    "story_hint_log": {
        "fr": "Haut / Bas  choisir   A/Entrée  revoir   Gauche / Droite  écran   B/Échap  retour",
        "en": "Up / Down  choose   A/Enter  replay   Left / Right  pane   B/Esc  back",
        "es": "Izq / Der  pantalla   B/Esc  atrás",
        "de": "Links / Rechts  Ansicht   B/Esc  zurück",
        "it": "Sx / Dx  schermo   B/Esc  indietro",
        "pt": "Cima / Baixo  escolher   A/Enter  rever   Esq / Dir  ecrã   B/Esc  voltar",
        "nl": "Links / Rechts  scherm   B/Esc  terug",
        "pl": "Lewo / Prawo  ekran   B/Esc  wstecz",
        "tr": "Yukarı / Aşağı  seç   A/Enter  tekrar izle   Sol / Sağ  ekran   B/Esc  geri",
        "sv": "Vänster / Höger  vy   B/Esc  tillbaka",
        "no": "Opp / Ned  velg   A/Enter  se igjen   Venstre / Høyre  skjerm   B/Esc  tilbake",
        "da": "Venstre / Højre  skærm   B/Esc  tilbage",
        "ru": "Влево / Вправо  экран   B/Esc  назад",
    },
    "story_shop_speed100": {
        "fr": "Vitesse 100%", "en": "Speed 100%", "es": "Velocidad 100%", "de": "Tempo 100%",
        "it": "Velocità 100%", "pt": "Velocidade 100%", "nl": "Snelheid 100%",
        "pl": "Prędkość 100%", "tr": "Hız %100", "sv": "Fart 100%", "no": "Fart 100%",
        "da": "Hastighed 100%", "ru": "Скорость 100%",
    },
    "story_shop_lives3": {
        "fr": "Vies 3", "en": "Lives 3", "es": "Vidas 3", "de": "Leben 3",
        "it": "Vite 3", "pt": "Vidas 3", "nl": "Levens 3", "pl": "Życia 3",
        "tr": "Can 3", "sv": "Liv 3", "no": "Liv 3", "da": "Liv 3", "ru": "Жизни 3",
    },
    "story_shop_lives4": {
        "fr": "Vies 4", "en": "Lives 4", "es": "Vidas 4", "de": "Leben 4",
        "it": "Vite 4", "pt": "Vidas 4", "nl": "Levens 4", "pl": "Życia 4",
        "tr": "Can 4", "sv": "Liv 4", "no": "Liv 4", "da": "Liv 4", "ru": "Жизни 4",
    },
    "story_shop_lives5": {
        "fr": "Vies 5", "en": "Lives 5", "es": "Vidas 5", "de": "Leben 5",
        "it": "Vite 5", "pt": "Vidas 5", "nl": "Levens 5", "pl": "Życia 5",
        "tr": "Can 5", "sv": "Liv 5", "no": "Liv 5", "da": "Liv 5", "ru": "Жизни 5",
    },
    "story_shop_latency": {
        "fr": "Dôme latence", "en": "Dome latency", "es": "Latencia domo", "de": "Dom-Latenz",
        "it": "Latenza domo", "pt": "Latência do domo", "nl": "Koepellatentie", "pl": "Opóźnienie kopuły",
        "tr": "Kubbe gecikmesi", "sv": "Domlatens", "no": "Domelatens", "da": "Dome-latens",
        "ru": "Задержка купола",
    },
    "story_shop_wall_slow": {
        "fr": "Murs : ralentir", "en": "Walls: slow", "es": "Muros: lento", "de": "Wände: langsam",
        "it": "Muri: lento", "pt": "Paredes: lento", "nl": "Muren: traag", "pl": "Ściany: wolno",
        "tr": "Duvar: yavaş", "sv": "Väggar: långsam", "no": "Vegger: sakte", "da": "Vægge: langsom",
        "ru": "Стены: замедление",
    },
    "story_shop_wall_immune": {
        "fr": "Murs : immunité", "en": "Walls: immune", "es": "Muros: inmune", "de": "Wände: immun",
        "it": "Muri: immune", "pt": "Paredes: imune", "nl": "Muren: immun", "pl": "Ściany: odporność",
        "tr": "Duvar: bağışık", "sv": "Väggar: immun", "no": "Vegger: immun", "da": "Vægge: immun",
        "ru": "Стены: иммунитет",
    },
    "story_ch1": {
        "fr": "ACTE 1 — SECTEUR OISEAUX",
        "en": "ACT 1 — BIRD SECTOR",
        "es": "ACTO 1 — SECTOR AVES",
        "de": "AKT 1 — VOGELSEKTOR",
        "it": "ATTO 1 — SETTORE UCCELLI",
        "pt": "ATO 1 — SETOR AVES",
        "nl": "AKTE 1 — VOGELSECTOR",
        "pl": "AKT 1 — SEKTOR PTAKÓW",
        "tr": "PERDE 1 — KUŞ SEKTÖRÜ",
        "sv": "AKT 1 — FÅGELSEKTOR",
        "no": "AKT 1 — FUGLESEKTOR",
        "da": "AKT 1 — FUGLESEKTOR",
        "ru": "АКТ 1 — СЕКТОР ПТИЦ",
    },
    "story_m_sortie": {
        "fr": "Bestiaire I : Première sortie", "en": "Bestiary I: First sortie", "es": "Bestiario I: Primera salida",
        "de": "Bestiarium I: Erster Einsatz", "it": "Bestiario I: Prima sortita", "pt": "Bestiário I: Primeira saída",
        "nl": "Bestiarium I: Eerste vlucht", "pl": "Bestiariusz I: Pierwszy wylot", "tr": "Bestiyer I: İlk uçuş",
        "sv": "Bestiarium I: Första uppdraget", "no": "Bestiarium I: Første tokt", "da": "Bestiarium I: Første togt",
        "ru": "Бестиарий I: Первый вылет",
    },
    "story_m_sortie_b": {
        "fr": "Oiseaux bleus seulement. Les éclaireurs de la horde.",
        "en": "Blue birds only. The horde's scouts.",
        "es": "Solo aves azules. Los exploradores de la horda.",
        "de": "Nur blaue Vögel. Die Späher der Horde.",
        "it": "Solo uccelli blu. Gli esploratori dell'orda.",
        "pt": "Só aves azuis. Os batedores da horda.",
        "nl": "Alleen blauwe vogels. De verkenners van de horde.",
        "pl": "Tylko niebieskie ptaki. Zwiadowcy hordy.",
        "tr": "Sadece mavi kuşlar. Sürünün öncüleri.",
        "sv": "Bara blå fåglar. Hordens spejare.",
        "no": "Bare blå fugler. Hordens speidere.",
        "da": "Kun blå fugle. Hordens spejdere.",
        "ru": "Только синие птицы. Разведчики орды.",
    },
    "story_m_best2": {
        "fr": "Bestiaire II : oiseaux kaki", "en": "Bestiary II: khaki birds",
        "es": "Bestiario II: aves caqui", "de": "Bestiarium II: Khakivögel",
        "it": "Bestiario II: uccelli kaki", "pt": "Bestiário II: aves caqui",
        "nl": "Bestiarium II: kakivogels", "pl": "Bestiariusz II: ptaki khaki",
        "tr": "Bestiyer II: haki kuşlar", "sv": "Bestiarium II: kakifåglar",
        "no": "Bestiarium II: khakifugler", "da": "Bestiarium II: kakifugle",
        "ru": "Бестиарий II: птицы хаки",
    },
    "story_m_best2_b": {
        "fr": "Rencontre. Les débloque pour la suite.",
        "en": "Encounter. Unlocks them for later.",
        "es": "Encuentro. Los desbloquea para más adelante.",
        "de": "Begegnung. Schaltet sie für später frei.",
        "it": "Incontro. Li sblocca per dopo.",
        "pt": "Encontro. Desbloqueia-os para depois.",
        "nl": "Ontmoeting. Ontgrendelt ze voor later.",
        "pl": "Spotkanie. Odblokowuje je na później.",
        "tr": "Karşılaşma. Onları sonrası için açar.",
        "sv": "Möte. Låser upp dem till senare.",
        "no": "Møte. Låser dem opp til senere.",
        "da": "Møde. Låser dem op til senere.",
        "ru": "Встреча. Открывает их на будущее.",
    },
    "story_m_best3": {
        "fr": "Bestiaire III : gargouilles", "en": "Bestiary III: gargoyles",
        "es": "Bestiario III: gárgolas", "de": "Bestiarium III: Gargoyles",
        "it": "Bestiario III: gargoyle", "pt": "Bestiário III: gargoilas",
        "nl": "Bestiarium III: waterspuwers", "pl": "Bestiariusz III: gargulce",
        "tr": "Bestiyer III: gargoyleler", "sv": "Bestiarium III: gargoyler",
        "no": "Bestiarium III: gargoyler", "da": "Bestiarium III: gargoyler",
        "ru": "Бестиарий III: горгульи",
    },
    "story_m_best3_b": {
        "fr": "Le corps compte. Les ailes sont neutres.",
        "en": "Body scores. Wings are neutral.",
        "es": "El cuerpo cuenta. Las alas no.",
        "de": "Der Rumpf zählt. Flügel sind neutral.",
        "it": "Il corpo conta. Le ali sono neutre.",
        "pt": "O corpo conta. As asas são neutras.",
        "nl": "De romp telt. Vleugels zijn neutraal.",
        "pl": "Liczy się korpus. Skrzydła są neutralne.",
        "tr": "Gövde sayılır. Kanatlar nötr.",
        "sv": "Kroppen ger poäng. Vingarna är neutrala.",
        "no": "Kroppen teller. Vingene er nøytrale.",
        "da": "Kroppen tæller. Vingerne er neutrale.",
        "ru": "Очки даёт корпус. Крылья нейтральны.",
    },
    "story_m_best4": {
        "fr": "Bestiaire IV : gargouilles sombres", "en": "Bestiary IV: dark gargoyles",
        "es": "Bestiario IV: gárgolas oscuras", "de": "Bestiarium IV: dunkle Gargoyles",
        "it": "Bestiario IV: gargoyle scuri", "pt": "Bestiário IV: gargoilas escuras",
        "nl": "Bestiarium IV: donkere waterspuwers", "pl": "Bestiariusz IV: ciemne gargulce",
        "tr": "Bestiyer IV: koyu gargoyleler", "sv": "Bestiarium IV: mörka gargoyler",
        "no": "Bestiarium IV: mørke gargoyler", "da": "Bestiarium IV: mørke gargoyler",
        "ru": "Бестиарий IV: тёмные горгульи",
    },
    "story_m_best4_b": {
        "fr": "Dernière fiche de l'acte.",
        "en": "Last file of the act.",
        "es": "Última ficha del acto.",
        "de": "Letzte Akte dieses Akts.",
        "it": "Ultima scheda dell'atto.",
        "pt": "Última ficha do ato.",
        "nl": "Laatste fiche van de akte.",
        "pl": "Ostatnia karta aktu.",
        "tr": "Perdenin son kaydı.",
        "sv": "Aktens sista kort.",
        "no": "Siste kort i akten.",
        "da": "Sidste kort i akten.",
        "ru": "Последняя карта акта.",
    },
    "story_m_ch2": {
        "fr": "Acte 2",
        "en": "Act 2",
        "es": "Acto 2",
        "de": "Akt 2",
        "it": "Atto 2",
        "pt": "Ato 2",
        "nl": "Akte 2",
        "pl": "Akt 2",
        "tr": "Perde 2",
        "sv": "Akt 2",
        "no": "Akt 2",
        "da": "Akt 2",
        "ru": "Акт 2",
    },
    "story_m_ch2_b": {
        "fr": "Pas encore. Le Phenix se débloque en fin d'acte 2.",
        "en": "Not yet. Phenix unlocks at the end of Act 2.",
        "es": "Aún no. Phenix se desbloquea al final del acto 2.",
        "de": "Noch nicht. Der Phenix wird am Ende von Akt 2 freigeschaltet.",
        "it": "Non ancora. Phenix si sblocca a fine atto 2.",
        "pt": "Ainda não. O Phenix desbloqueia-se no fim do ato 2.",
        "nl": "Nog niet. De Phenix komt vrij aan het eind van akte 2.",
        "pl": "Jeszcze nie. Phenix odblokowuje się na końcu aktu 2.",
        "tr": "Henüz değil. Phenix 2. perdenin sonunda açılır.",
        "sv": "Inte än. Phenix låses upp i slutet av akt 2.",
        "no": "Ikke ennå. Phenix låses opp på slutten av akt 2.",
        "da": "Ikke endnu. Phenix låses op i slutningen af akt 2.",
        "ru": "Пока нет. Phenix откроется в конце акта 2.",
    },
    "story_log_sortie": {
        "fr": "Acte 1 — première sortie. Atelier vitesse ouvert.",
        "en": "Act 1 — first sortie. Speed workshop open.",
        "es": "Acto 1 — primera salida. Taller de velocidad abierto.",
        "de": "Akt 1 — erster Einsatz. Tempo-Werkstatt offen.",
        "it": "Atto 1 — prima sortita. Officina velocità aperta.",
        "pt": "Ato 1 — primeira saída. Oficina de velocidade aberta.",
        "nl": "Akte 1 — eerste vlucht. Snelheidswerkplaats open.",
        "pl": "Akt 1 — pierwszy wylot. Warsztat prędkości otwarty.",
        "tr": "Perde 1 — ilk uçuş. Hız atölyesi açık.",
        "sv": "Akt 1 — första uppdrag. Fartverkstad öppen.",
        "no": "Akt 1 — første tokt. Fartverksted åpent.",
        "da": "Akt 1 — første togt. Fartværksted åbent.",
        "ru": "Акт 1 — первый вылет. Мастерская скорости открыта.",
    },
    "story_log_best2": {
        "fr": "Bestiaire — oiseaux kaki archivés. Atelier vies ouvert.",
        "en": "Bestiary — khaki birds filed. Lives workshop open.",
        "es": "Bestiario — aves caqui archivadas. Taller de vidas abierto.",
        "de": "Bestiarium — Khakivögel erfasst. Leben-Werkstatt offen.",
        "it": "Bestiario — uccelli kaki archiviati. Officina vite aperta.",
        "pt": "Bestiário — aves caqui arquivadas. Oficina de vidas aberta.",
        "nl": "Bestiarium — kakivogels gearchiveerd. Levenswerkplaats open.",
        "pl": "Bestiariusz — ptaki khaki zapisane. Warsztat żyć otwarty.",
        "tr": "Bestiyer — haki kuşlar kaydedildi. Can atölyesi açık.",
        "sv": "Bestiarium — kakifåglar arkiverade. Livverkstad öppen.",
        "no": "Bestiarium — khakifugler arkivert. Livverksted åpent.",
        "da": "Bestiarium — kakifugle arkiveret. Livværksted åbent.",
        "ru": "Бестиарий — птицы хаки в архиве. Мастерская жизней открыта.",
    },
    "story_log_best4": {
        "fr": "Bestiaire — gargouilles sombres archivées.",
        "en": "Bestiary — dark gargoyles filed.",
        "es": "Bestiario — gárgolas oscuras archivadas.",
        "de": "Bestiarium — dunkle Gargoyles erfasst.",
        "it": "Bestiario — gargoyle scuri archiviati.",
        "pt": "Bestiário — gargoilas escuras arquivadas.",
        "nl": "Bestiarium — donkere waterspuwers gearchiveerd.",
        "pl": "Bestiariusz — ciemne gargulce zapisane.",
        "tr": "Bestiyer — koyu gargoyleler kaydedildi.",
        "sv": "Bestiarium — mörka gargoyler arkiverade.",
        "no": "Bestiarium — mørke gargoyler arkivert.",
        "da": "Bestiarium — mørke gargoyler arkiveret.",
        "ru": "Бестиарий — тёмные горгульи в архиве.",
    },
    "story_clear": {
        "fr": "Mission réussie · +{pts} PTS", "en": "Mission clear · +{pts} PTS",
        "es": "Misión cumplida · +{pts} PTS", "de": "Mission geschafft · +{pts} PTS",
        "it": "Missione compiuta · +{pts} PTS", "pt": "Missão cumprida · +{pts} PTS",
        "nl": "Missie geslaagd · +{pts} PTS", "pl": "Misja ukończona · +{pts} PTS",
        "tr": "Görev tamam · +{pts} PTS", "sv": "Uppdrag klart · +{pts} PTS",
        "no": "Oppdrag klart · +{pts} PTS", "da": "Mission fuldført · +{pts} PTS",
        "ru": "Миссия выполнена · +{pts} PTS",
    },
    "story_cleared": {
        "fr": "FAIT", "en": "CLEAR", "es": "HECHO", "de": "FERTIG",
        "it": "FATTO", "pt": "FEITO", "nl": "GEHAALD", "pl": "ZALICZONE",
        "tr": "TAMAM", "sv": "KLART", "no": "FULLFØRT", "da": "FULDFØRT", "ru": "ГОТОВО",
    },
    "story_ready": {
        "fr": "PRÊT", "en": "READY", "es": "LISTO", "de": "BEREIT",
        "it": "PRONTO", "pt": "PRONTO", "nl": "KLAAR", "pl": "GOTOWY",
        "tr": "HAZIR", "sv": "REDO", "no": "KLAR", "da": "KLAR", "ru": "ГОТОВ",
    },
    "story_soon": {
        "fr": "BIENTÔT", "en": "SOON", "es": "PRONTO", "de": "BALD",
        "it": "PRESTO", "pt": "EM BREVE", "nl": "BINNENKORT", "pl": "WKRÓTCE",
        "tr": "YAKINDA", "sv": "SNART", "no": "SNART", "da": "SNART", "ru": "СКОРО",
    },
    "story_owned": {
        "fr": "MAX", "en": "MAX", "es": "MAX", "de": "MAX",
        "it": "MAX", "pt": "MAX", "nl": "MAX", "pl": "MAX",
        "tr": "MAX", "sv": "MAX", "no": "MAX", "da": "MAX", "ru": "МАКС",
    },
    "story_need_prev": {
        "fr": "PALIER", "en": "TIER", "es": "NIVEL", "de": "STUFE",
        "it": "LIVELLO", "pt": "NÍVEL", "nl": "NIVEAU", "pl": "POZIOM",
        "tr": "KADEME", "sv": "STEG", "no": "TRINN", "da": "TRIN", "ru": "СТУПЕНЬ",
    },
    "story_need_dome": {
        "fr": "DÔME D'ABORD", "en": "DOME FIRST", "es": "DOMO PRIMERO", "de": "ERST DER DOM",
        "it": "PRIMA IL DOMO", "pt": "DOMO PRIMEIRO", "nl": "EERST KOEPEL", "pl": "NAJPIERW KOPUŁA",
        "tr": "ÖNCE KUBBE", "sv": "DOM FÖRST", "no": "DOME FØRST", "da": "DOME FØRST",
        "ru": "СНАЧАЛА КУПОЛ",
    },
    "story_dome_broken": {
        "fr": "DÔME HORS LIGNE", "en": "DOME OFFLINE", "es": "DOMO INACTIVO", "de": "DOM OFFLINE",
        "it": "DOMO OFFLINE", "pt": "DOMO OFFLINE", "nl": "KOEPEL OFFLINE", "pl": "KOPUŁA OFFLINE",
        "tr": "KUBBE KAPALI", "sv": "DOM OFFLINE", "no": "DOME OFFLINE", "da": "DOME OFFLINE",
        "ru": "КУПОЛ ОТКЛЮЧЁН",
    },
    "story_phoenix_locked": {
        "fr": "Fin de l'acte 2",
        "en": "End of Act 2",
        "es": "Fin del acto 2",
        "de": "Ende von Akt 2",
        "it": "Fine dell'atto 2",
        "pt": "Fim do ato 2",
        "nl": "Einde akte 2",
        "pl": "Koniec aktu 2",
        "tr": "2. perdenin sonu",
        "sv": "Slutet av akt 2",
        "no": "Slutten av akt 2",
        "da": "Slutningen af akt 2",
        "ru": "Конец акта 2",
    },

    "choose_ship_p": {
        "fr": "VAISSEAU — JOUEUR {n}", "en": "SHIP — PLAYER {n}",
        "es": "NAVE — JUGADOR {n}", "de": "SCHIFF — SPIELER {n}",
        "it": "NAVICELLA — GIOCATORE {n}", "pt": "NAVE — JOGADOR {n}",
        "nl": "SCHIP — SPELER {n}", "pl": "STATEK — GRACZ {n}",
        "tr": "GEMİ — OYUNCU {n}", "sv": "SKEPP — SPELARE {n}",
        "no": "SKIP — SPILLER {n}", "da": "SKIB — SPILLER {n}",
        "ru": "КОРАБЛЬ — ИГРОК {n}",
    },
    "choose_ship": {
        "fr": "CHOISIS TON VAISSEAU", "en": "CHOOSE YOUR SHIP",
        "es": "ELIGE TU NAVE", "de": "WÄHLE DEIN SCHIFF", "it": "SCEGLI LA NAVICELLA",
        "pt": "ESCOLHE A TUA NAVE", "nl": "KIES JE SCHIP", "pl": "WYBIERZ STATEK",
        "tr": "GEMİNİ SEÇ", "sv": "VÄLJ DITT SKEPP", "no": "VELG SKIPET DITT",
        "da": "VÆLG DIT SKIB", "ru": "ВЫБЕРИ КОРАБЛЬ",
    },
    "ship_phoenix": {
        "fr": "PHENIX", "en": "PHENIX", "es": "PHENIX", "de": "PHENIX", "it": "PHENIX",
        "pt": "PHENIX", "nl": "PHENIX", "pl": "PHENIX", "tr": "PHENIX", "sv": "PHENIX",
        "no": "PHENIX", "da": "PHENIX", "ru": "PHENIX",
    },
    "ship_shield": {
        "fr": "SHIELD", "en": "SHIELD", "es": "SHIELD", "de": "SHIELD", "it": "SHIELD",
        "pt": "SHIELD", "nl": "SHIELD", "pl": "SHIELD", "tr": "SHIELD", "sv": "SHIELD",
        "no": "SHIELD", "da": "SHIELD", "ru": "SHIELD",
    },
    "ability_phoenix": {
        "fr": "Transformation · Double tir", "en": "Transformation · Twin fire",
        "es": "Transformación · Disparo doble", "de": "Verwandlung · Doppelschuss",
        "it": "Trasformazione · Doppio colpo", "pt": "Transformação · Tiro duplo",
        "nl": "Transformatie · Dubbel schot", "pl": "Przemiana · Podwójny strzał",
        "tr": "Dönüşüm · Çift atış", "sv": "Förvandling · Dubbelskott",
        "no": "Forvandling · Dobbelt skudd", "da": "Forvandling · Dobbeltskud",
        "ru": "Превращение · Двойной выстрел",
    },
    "ability_shield": {
        "fr": "Bouclier · Protection de 2 s", "en": "Shield · 2 s protection",
        "es": "Escudo · Protección de 2 s", "de": "Schild · 2 s Schutz",
        "it": "Scudo · Protezione di 2 s", "pt": "Escudo · Proteção de 2 s",
        "nl": "Schild · 2 s bescherming", "pl": "Tarcza · 2 s ochrony",
        "tr": "Kalkan · 2 sn koruma", "sv": "Sköld · 2 s skydd",
        "no": "Skjold · 2 s beskyttelse", "da": "Skjold · 2 s beskyttelse",
        "ru": "Щит · Защита на 2 с",
    },
    "ship_hint": {
        "fr": "Gauche / Droite  ·  Entrée valider  ·  Échap retour",
        "en": "Left / Right  ·  Enter confirm  ·  Esc back",
        "es": "Izquierda / Derecha  ·  Enter validar  ·  Esc atrás",
        "de": "Links / Rechts  ·  Enter bestätigen  ·  Esc zurück",
        "it": "Sinistra / Destra  ·  Invio conferma  ·  Esc indietro",
        "pt": "Esquerda / Direita  ·  Enter confirmar  ·  Esc voltar",
        "nl": "Links / Rechts  ·  Enter bevestigen  ·  Esc terug",
        "pl": "Lewo / Prawo  ·  Enter zatwierdź  ·  Esc wstecz",
        "tr": "Sol / Sağ  ·  Enter onayla  ·  Esc geri",
        "sv": "Vänster / Höger  ·  Enter bekräfta  ·  Esc tillbaka",
        "no": "Venstre / Høyre  ·  Enter bekreft  ·  Esc tilbake",
        "da": "Venstre / Højre  ·  Enter bekræft  ·  Esc tilbage",
        "ru": "Влево / Вправо  ·  Enter подтвердить  ·  Esc назад",
    },
    "ship_tint_hint": {
        "fr": "Haut / Bas : teinte du vaisseau",
        "en": "Up / Down : hull color",
        "es": "Arriba / Abajo : color del casco",
        "de": "Hoch / Runter : Rumpffarbe",
        "it": "Su / Giù : colore dello scafo",
        "pt": "Cima / Baixo : cor do casco",
        "nl": "Omhoog / Omlaag : rompkleur",
        "pl": "Góra / Dół : kolor kadłuba",
        "tr": "Yukarı / Aşağı : gövde rengi",
        "sv": "Upp / Ner : skrovets färg",
        "no": "Opp / Ned : skrogfarge",
        "da": "Op / Ned : skrogfarve",
        "ru": "Вверх / Вниз : цвет корпуса",
    },
    "mode": {
        "fr": "MODE", "en": "MODE", "es": "MODO", "de": "MODUS", "it": "MODO",
        "pt": "MODO", "nl": "MODUS", "pl": "TRYB", "tr": "MOD", "sv": "LÄGE",
        "no": "MODUS", "da": "TILSTAND", "ru": "РЕЖИМ",
    },
    "mode_solo": {
        "fr": "1 joueur", "en": "1 player", "es": "1 jugador", "de": "1 Spieler",
        "it": "1 giocatore", "pt": "1 jogador", "nl": "1 speler", "pl": "1 gracz",
        "tr": "1 oyuncu", "sv": "1 spelare", "no": "1 spiller", "da": "1 spiller",
        "ru": "1 игрок",
    },
    "mode_hotseat": {
        "fr": "2 joueurs Hot Seat", "en": "2P Hot Seat", "es": "2 jugadores Hot Seat",
        "de": "2 Spieler Hot Seat", "it": "2 giocatori Hot Seat", "pt": "2 jogadores Hot Seat",
        "nl": "2 spelers Hot Seat", "pl": "2 graczy Hot Seat", "tr": "2 oyuncu Hot Seat",
        "sv": "2 spelare Hot Seat", "no": "2 spillere Hot Seat", "da": "2 spillere Hot Seat",
        "ru": "2 игрока Hot Seat",
    },
    "mode_coop": {
        "fr": "2 joueurs Coop", "en": "2P Co-op", "es": "2 jugadores Coop", "de": "2 Spieler Koop",
        "it": "2 giocatori Coop", "pt": "2 jogadores Coop", "nl": "2 spelers Coop", "pl": "2 graczy Co-op",
        "tr": "2 oyuncu Co-op", "sv": "2 spelare Co-op", "no": "2 spillere Co-op", "da": "2 spillere Co-op",
        "ru": "2 игрока Кооп",
    },
    "player_n": {
        "fr": "JOUEUR {n}", "en": "PLAYER {n}", "es": "JUGADOR {n}", "de": "SPIELER {n}",
        "it": "GIOCATORE {n}", "pt": "JOGADOR {n}", "nl": "SPELER {n}", "pl": "GRACZ {n}",
        "tr": "OYUNCU {n}", "sv": "SPELARE {n}", "no": "SPILLER {n}", "da": "SPILLER {n}",
        "ru": "ИГРОК {n}",
    },
    "hotseat_press": {
        "fr": "Appuie sur une touche", "en": "Press any button",
        "es": "Pulsa una tecla", "de": "Drücke eine Taste", "it": "Premi un tasto",
        "pt": "Prima uma tecla", "nl": "Druk op een toets", "pl": "Naciśnij klawisz",
        "tr": "Bir tuşa bas", "sv": "Tryck på en tangent", "no": "Trykk en tast",
        "da": "Tryk på en tast", "ru": "Нажми любую кнопку",
    },
    "difficulty": {
        "fr": "DIFFICULTÉ", "en": "DIFFICULTY", "es": "DIFICULTAD", "de": "SCHWIERIGKEIT",
        "it": "DIFFICOLTÀ", "pt": "DIFICULDADE", "nl": "MOEILIJKHEID", "pl": "TRUDNOŚĆ",
        "tr": "ZORLUK", "sv": "SVÅRIGHETSGRAD", "no": "VANSKELIGHETSGRAD", "da": "SVÆRHEDSGRAD",
        "ru": "СЛОЖНОСТЬ",
    },
    "options": {
        "fr": "OPTIONS", "en": "OPTIONS", "es": "OPCIONES", "de": "OPTIONEN", "it": "OPZIONI",
        "pt": "OPÇÕES", "nl": "OPTIES", "pl": "OPCJE", "tr": "AYARLAR", "sv": "ALTERNATIV",
        "no": "ALTERNATIVER", "da": "INDSTILLINGER", "ru": "ОПЦИИ",
    },
    "high_scores": {
        "fr": "HIGH SCORES", "en": "HIGH SCORES", "es": "RÉCORDS", "de": "HIGHSCORES",
        "it": "CLASSIFICA", "pt": "RECORDES", "nl": "HIGHSCORES", "pl": "REKORDY",
        "tr": "YÜKSEK SKORLAR", "sv": "TOPPLISTA", "no": "TOPPLISTE", "da": "HIGH SCORES",
        "ru": "РЕКОРДЫ",
    },
    "achievements": {
        "fr": "HAUTS FAITS", "en": "ACHIEVEMENTS",
        "es": "LOGROS", "de": "ERFOLGE", "it": "OBIETTIVI", "pt": "CONQUISTAS",
        "nl": "PRESTATIES", "pl": "OSIĄGNIĘCIA", "tr": "BAŞARIMLAR",
        "sv": "PRESTATIONER", "no": "PRESTASJONER", "da": "PRÆSTATIONER", "ru": "ДОСТИЖЕНИЯ",
    },
    "ach_hint_hs": {
        "fr": "Gauche : Jukebox     Droite : Hauts faits     Échap : Menu",
        "en": "Left: Jukebox     Right: Achievements     Esc: Menu",
        "es": "Izquierda: Jukebox     Derecha: Logros     Esc: Menú",
        "de": "Links: Jukebox     Rechts: Erfolge     Esc: Menü",
        "it": "Sinistra: Jukebox     Destra: Obiettivi     Esc: Menu",
        "pt": "Esquerda: Jukebox     Direita: Conquistas     Esc: Menu",
        "nl": "Links: Jukebox     Rechts: Prestaties     Esc: Menu",
        "pl": "Lewo: Jukebox     Prawo: Osiągnięcia     Esc: Menu",
        "tr": "Sol: Jukebox     Sağ: Başarımlar     Esc: Menü",
        "sv": "Vänster: Jukebox     Höger: Prestationer     Esc: Meny",
        "no": "Venstre: Jukebox     Høyre: Prestasjoner     Esc: Meny",
        "da": "Venstre: Jukebox     Højre: Præstationer     Esc: Menu",
        "ru": "Влево: Джукбокс     Вправо: Достижения     Esc: Меню",
    },
    "ach_hint_back": {
        "fr": "Gauche : High Scores     Droite : Jukebox     Échap : retour",
        "en": "Left: High Scores     Right: Jukebox     Esc: back",
        "es": "Izquierda: Récords     Derecha: Jukebox     Esc: volver",
        "de": "Links: Highscores     Rechts: Jukebox     Esc: zurück",
        "it": "Sinistra: Classifica     Destra: Jukebox     Esc: indietro",
        "pt": "Esquerda: Recordes     Direita: Jukebox     Esc: voltar",
        "nl": "Links: Highscores     Rechts: Jukebox     Esc: terug",
        "pl": "Lewo: Rekordy     Prawo: Jukebox     Esc: wstecz",
        "tr": "Sol: Yüksek Skorlar     Sağ: Jukebox     Esc: geri",
        "sv": "Vänster: Topplista     Höger: Jukebox     Esc: tillbaka",
        "no": "Venstre: Toppliste     Høyre: Jukebox     Esc: tilbake",
        "da": "Venstre: High scores     Højre: Jukebox     Esc: tilbage",
        "ru": "Влево: Рекорды     Вправо: Джукбокс     Esc: назад",
    },
    "ach_tier_bronze": {
        "fr": "Bronze", "en": "Bronze", "es": "Bronce", "de": "Bronze",
        "it": "Bronzo", "pt": "Bronze", "nl": "Brons", "pl": "Brąz",
        "tr": "Bronz", "sv": "Brons", "no": "Bronse", "da": "Bronze", "ru": "Бронза",
    },
    "ach_tier_silver": {
        "fr": "Argent", "en": "Silver", "es": "Plata", "de": "Silber",
        "it": "Argento", "pt": "Prata", "nl": "Zilver", "pl": "Srebro",
        "tr": "Gümüş", "sv": "Silver", "no": "Sølv", "da": "Sølv", "ru": "Серебро",
    },
    "ach_tier_gold": {
        "fr": "Or", "en": "Gold", "es": "Oro", "de": "Gold",
        "it": "Oro", "pt": "Ouro", "nl": "Goud", "pl": "Złoto",
        "tr": "Altın", "sv": "Guld", "no": "Gull", "da": "Guld", "ru": "Золото",
    },
    "ach_locked": {
        "fr": "Verrouillé", "en": "Locked", "es": "Bloqueado", "de": "Gesperrt",
        "it": "Bloccato", "pt": "Bloqueado", "nl": "Vergrendeld", "pl": "Zablokowane",
        "tr": "Kilitli", "sv": "Låst", "no": "Låst", "da": "Låst",
        "ru": "Закрыто",
    },
    "ach_unlocked": {
        "fr": "HAUT FAIT", "en": "ACHIEVEMENT",
        "es": "LOGRO", "de": "ERFOLG", "it": "OBIETTIVO", "pt": "CONQUISTA",
        "nl": "PRESTATIE", "pl": "OSIĄGNIĘCIE", "tr": "BAŞARIM",
        "sv": "PRESTATION", "no": "PRESTASJON", "da": "PRÆSTATION", "ru": "ДОСТИЖЕНИЕ",
    },

    "ach_clean_shot": {
        "fr": "Sans faute", "en": "Clean Streak", "es": "Sin fallo", "de": "Saubere Serie",
        "it": "Senza errore", "pt": "Sem falha", "nl": "Foutloos", "pl": "Bez pudła",
        "tr": "Kusursuz seri", "sv": "Ren serie", "no": "Ren rekke", "da": "Ren stime", "ru": "Без промаха",
    },
    "ach_clean_shot_d": {
        "fr": "Enchaîner des tirs qui font mouche.",
        "en": "String valid hits without a miss.",
        "es": "Encadena impactos sin fallar.",
        "de": "Treffer in Folge ohne Fehlschuss.",
        "it": "Inanella colpi a segno senza errori.",
        "pt": "Encadeia tiros certeiros sem falhar.",
        "nl": "Raak schieten zonder te missen.",
        "pl": "Seria celnych trafień bez pudła.",
        "tr": "Iskalamadan isabet zinciri kur.",
        "sv": "Träffa i rad utan att missa.",
        "no": "Treff på rad uten bom.",
        "da": "Træffere i træk uden at misse.",
        "ru": "Серия точных попаданий без промаха.",
    },
    "ach_razor": {
        "fr": "Rasoir", "en": "Razor", "es": "Navaja", "de": "Rasierklinge",
        "it": "Rasoio", "pt": "Navalha", "nl": "Scheermes", "pl": "Brzytwa",
        "tr": "Jilet", "sv": "Rakkniv", "no": "Barberblad", "da": "Barberblad", "ru": "Бритва",
    },
    "ach_razor_d": {
        "fr": "Mourir contre le mur électrique.",
        "en": "Die on the electric wall.",
        "es": "Muere en el muro eléctrico.",
        "de": "Stirb an der Elektro-Wand.",
        "it": "Muori sul muro elettrico.",
        "pt": "Morre no muro elétrico.",
        "nl": "Sterf aan de stroommuur.",
        "pl": "Zgiń na elektrycznej ścianie.",
        "tr": "Elektrikli duvarda öl.",
        "sv": "Dö mot den elektriska väggen.",
        "no": "Dø mot den elektriske veggen.",
        "da": "Dø på den elektriske væg.",
        "ru": "Погибни от электрической стены.",
    },
    "ach_butcher": {
        "fr": "Boucher", "en": "Butcher", "es": "Carnicero", "de": "Schlächter",
        "it": "Macellaio", "pt": "Talhante", "nl": "Slager", "pl": "Rzeźnik",
        "tr": "Kasap", "sv": "Slaktare", "no": "Slakter", "da": "Slagter", "ru": "Мясник",
    },
    "ach_butcher_d": {
        "fr": "Abattre des oiseaux en piqué.",
        "en": "Shoot birds while they dive.",
        "es": "Abate aves en picado.",
        "de": "Triff Vögel im Sturzflug.",
        "it": "Abbatti uccelli in picchiata.",
        "pt": "Derruba aves em picada.",
        "nl": "Schiet duikende vogels.",
        "pl": "Zestrzel nurkujące ptaki.",
        "tr": "Dalan kuşları vur.",
        "sv": "Skjut dykande fåglar.",
        "no": "Skyt stupende fugler.",
        "da": "Skyd dykkende fugle.",
        "ru": "Сбей пикирующих птиц.",
    },
    "ach_wrecker": {
        "fr": "Démolisseur", "en": "Wrecker", "es": "Demoledor", "de": "Abrissbirne",
        "it": "Demolitore", "pt": "Demolidor", "nl": "Sloopkogel", "pl": "Burzyciel",
        "tr": "Yıkıcı", "sv": "Rivare", "no": "Rivegutt", "da": "Nedriver", "ru": "Разрушитель",
    },
    "ach_wrecker_d": {
        "fr": "Détruire des briques de soucoupe.",
        "en": "Destroy saucer bricks.",
        "es": "Destruye ladrillos del platillo.",
        "de": "Zerstöre Untertassen-Steine.",
        "it": "Distruggi i mattoni del disco volante.",
        "pt": "Destrói tijolos do disco voador.",
        "nl": "Vernietig schotelstenen.",
        "pl": "Zniszcz cegły spodeczka.",
        "tr": "Uçan dairenin tuğlalarını yok et.",
        "sv": "Förstör tefatsblock.",
        "no": "Ødelegg tallerkenklosser.",
        "da": "Ødelæg tallerkenens klodser.",
        "ru": "Разрушь кирпичи тарелки.",
    },
    "ach_cutter": {
        "fr": "Découpeur", "en": "Cutter", "es": "Cortador", "de": "Schneider",
        "it": "Tagliatore", "pt": "Cortador", "nl": "Snijder", "pl": "Przecinacz",
        "tr": "Kesici", "sv": "Kapare", "no": "Kutter", "da": "Skærer", "ru": "Резчик",
    },
    "ach_cutter_d": {
        "fr": "Détruire des décorations de soucoupe.",
        "en": "Destroy saucer decorations.",
        "es": "Destruye adornos del platillo.",
        "de": "Zerstöre Untertassen-Verzierungen.",
        "it": "Distruggi le decorazioni del disco volante.",
        "pt": "Destrói decorações do disco voador.",
        "nl": "Vernietig schoteldecoraties.",
        "pl": "Zniszcz dekoracje spodeczka.",
        "tr": "Uçan dairenin süslerini yok et.",
        "sv": "Förstör tefatsdekorationer.",
        "no": "Ødelegg tallerkenpynt.",
        "da": "Ødelæg tallerkenens pynt.",
        "ru": "Уничтожь украшения тарелки.",
    },
    "ach_duo_fire": {
        "fr": "Duo de feu", "en": "Twin Flame", "es": "Dúo de fuego", "de": "Flammen-Duo",
        "it": "Duo di fuoco", "pt": "Duo de fogo", "nl": "Vuurduo", "pl": "Ognisty duet",
        "tr": "Ateş ikilisi", "sv": "Eldduo", "no": "Ildduo", "da": "Ild-duo", "ru": "Огненный дуэт",
    },
    "ach_duo_fire_d": {
        "fr": "Les deux vaisseaux en forme spéciale en même temps.",
        "en": "Both ships in special form at once.",
        "es": "Ambas naves en forma especial a la vez.",
        "de": "Beide Schiffe gleichzeitig in Spezialform.",
        "it": "Entrambe le navi in forma speciale insieme.",
        "pt": "As duas naves em forma especial ao mesmo tempo.",
        "nl": "Beide schepen tegelijk in speciale vorm.",
        "pl": "Oba statki w formie specjalnej naraz.",
        "tr": "İki gemi aynı anda özel formda.",
        "sv": "Båda skeppen i specialform samtidigt.",
        "no": "Begge skip i spesialform samtidig.",
        "da": "Begge skibe i specialform samtidig.",
        "ru": "Оба корабля в особой форме сразу.",
    },
    "ach_marathon": {
        "fr": "Marathon", "en": "Marathon", "es": "Maratón", "de": "Marathon",
        "it": "Maratona", "pt": "Maratona", "nl": "Marathon", "pl": "Maraton",
        "tr": "Maraton", "sv": "Maraton", "no": "Maraton", "da": "Maraton", "ru": "Марафон",
    },
    "ach_marathon_d": {
        "fr": "Atteindre un gros score en une partie (hors novice).",
        "en": "Reach a high score in one run (not Novice).",
        "es": "Alcanza una gran puntuación en una partida (no Novato).",
        "de": "Erreiche einen hohen Score in einer Runde (nicht Anfänger).",
        "it": "Raggiungi un grosso punteggio in una partita (non Principiante).",
        "pt": "Atinge uma grande pontuação numa partida (não Iniciante).",
        "nl": "Haal een hoge score in één run (niet Beginner).",
        "pl": "Zdobądź wysoki wynik w jednej grze (nie Początkujący).",
        "tr": "Tek oyunda yüksek skor yap (Acemi hariç).",
        "sv": "Nå en hög poäng i en runda (inte Nybörjare).",
        "no": "Nå en høy poengsum i én runde (ikke Nybegynner).",
        "da": "Nå en høj score i én runde (ikke Begynder).",
        "ru": "Набери крупный счёт за забег (не Новичок).",
    },
    "ach_pleiades": {
        "fr": "Pléiades", "en": "Pleiades", "es": "Pléyades", "de": "Plejaden",
        "it": "Pleiadi", "pt": "Plêiades", "nl": "Plejaden", "pl": "Plejady",
        "tr": "Ülker", "sv": "Plejaderna", "no": "Pleiadene", "da": "Plejaderne", "ru": "Плеяды",
    },
    "ach_pleiades_d": {
        "fr": "Apercevoir la constellation des Pléiades.",
        "en": "Spot the Pleiades constellation.",
        "es": "Avista la constelación de las Pléyades.",
        "de": "Entdecke das Sternbild der Plejaden.",
        "it": "Avvista la costellazione delle Pleiadi.",
        "pt": "Avista a constelação das Plêiades.",
        "nl": "Spot het sterrenbeeld de Plejaden.",
        "pl": "Wypatrz gwiazdozbiór Plejad.",
        "tr": "Ülker takımyıldızını gör.",
        "sv": "Upptäck stjärnbilden Plejaderna.",
        "no": "Få øye på stjernebildet Pleiadene.",
        "da": "Få øje på stjernebilledet Plejaderne.",
        "ru": "Заметь созвездие Плеяд.",
    },
    "ach_port_pair": {
        "fr": "Hangars fermés", "en": "Hangars Sealed", "es": "Hangares cerrados", "de": "Hangars dicht",
        "it": "Hangar chiusi", "pt": "Hangares fechados", "nl": "Hangars dicht", "pl": "Hangary zamknięte",
        "tr": "Hangarlar kapalı", "sv": "Hangarer stängda", "no": "Hangarer stengt", "da": "Hangarer lukket",
        "ru": "Ангары закрыты",
    },
    "ach_port_pair_d": {
        "fr": "Détruire les deux ports d'une même soucoupe.",
        "en": "Destroy both ports on one saucer.",
        "es": "Destruye ambos puertos del mismo platillo.",
        "de": "Zerstöre beide Ports einer Untertasse.",
        "it": "Distruggi entrambi i portelli dello stesso disco volante.",
        "pt": "Destrói os dois portos do mesmo disco voador.",
        "nl": "Vernietig beide poorten van een schotel.",
        "pl": "Zniszcz oba porty jednego spodeczka.",
        "tr": "Aynı uçan dairenin iki kapısını da yok et.",
        "sv": "Förstör båda portarna på samma tefat.",
        "no": "Ødelegg begge portene på samme tallerken.",
        "da": "Ødelæg begge porte på samme tallerken.",
        "ru": "Уничтожь оба порта одной тарелки.",
    },


    "ach_boldly_go": {
        "fr": "To boldly go", "en": "To boldly go", "es": "To boldly go", "de": "To boldly go",
        "it": "To boldly go", "pt": "To boldly go", "nl": "To boldly go", "pl": "To boldly go",
        "tr": "To boldly go", "sv": "To boldly go", "no": "To boldly go", "da": "To boldly go",
        "ru": "To boldly go",
    },
    "ach_boldly_go_d": {
        "fr": "Atteindre le stage 31.",
        "en": "Reach stage 31.",
        "es": "Alcanza la fase 31.",
        "de": "Erreiche Stage 31.",
        "it": "Raggiungi il livello 31.",
        "pt": "Chega à fase 31.",
        "nl": "Bereik stage 31.",
        "pl": "Osiągnij etap 31.",
        "tr": "31. aşamaya ulaş.",
        "sv": "Nå bana 31.",
        "no": "Nå bane 31.",
        "da": "Nå bane 31.",
        "ru": "Доберись до этапа 31.",
    },

    "ach_first_blood": {
        "fr": "Premier sang", "en": "First Blood",
        "es": "Primera sangre", "de": "Erstes Blut", "it": "Primo sangue",
        "pt": "Primeiro sangue", "nl": "Eerste bloed", "pl": "Pierwsza krew",
        "tr": "İlk kan", "sv": "Första blodet", "no": "Første blod",
        "da": "Første blod", "ru": "Первая кровь",
    },
    "ach_first_blood_d": {
        "fr": "Abattre des oiseaux.",
        "en": "Shoot down birds.",
        "es": "Abate aves.",
        "de": "Schieß Vögel ab.",
        "it": "Abbatti uccelli.",
        "pt": "Derruba aves.",
        "nl": "Schiet vogels neer.",
        "pl": "Zestrzel ptaki.",
        "tr": "Kuşları vur.",
        "sv": "Skjut ner fåglar.",
        "no": "Skyt ned fugler.",
        "da": "Skyd fugle ned.",
        "ru": "Сбивай птиц.",
    },
    "ach_stage2": {
        "fr": "Sortie d'atmosphère", "en": "Leaving Atmosphere",
        "es": "Fuera de atmósfera", "de": "Atmosphäre verlassen",
        "it": "Fuori atmosfera", "pt": "Fora da atmosfera",
        "nl": "Atmosfeer verlaten", "pl": "Poza atmosferą",
        "tr": "Atmosferden çıkış", "sv": "Lämnar atmosfären",
        "no": "Forlater atmosfæren", "da": "Forlader atmosfæren", "ru": "Выход из атмосферы",
    },
    "ach_stage2_d": {
        "fr": "Atteindre le stage 2.", "en": "Reach stage 2.",
        "es": "Alcanza la fase 2.", "de": "Erreiche Stage 2.",
        "it": "Raggiungi il livello 2.", "pt": "Chega à fase 2.",
        "nl": "Bereik stage 2.", "pl": "Osiągnij etap 2.",
        "tr": "2. aşamaya ulaş.", "sv": "Nå bana 2.",
        "no": "Nå bane 2.", "da": "Nå bane 2.", "ru": "Дойди до этапа 2.",
    },
    "ach_boss_down": {
        "fr": "Chasseur de soucoupes", "en": "Saucer Hunter",
        "es": "Cazador de platillos", "de": "Untertassenjäger",
        "it": "Cacciatore di dischi", "pt": "Caçador de discos",
        "nl": "Schoteljager", "pl": "Łowca spodków",
        "tr": "Daire avcısı", "sv": "Tefatsjägare",
        "no": "Tallerkenjeger", "da": "Tallerkenjæger", "ru": "Охотник за тарелками",
    },
    "ach_boss_down_d": {
        "fr": "Vaincre le boss.", "en": "Defeat the boss.",
        "es": "Derrota al jefe.", "de": "Besiege den Boss.",
        "it": "Sconfiggi il boss.", "pt": "Derrota o chefe.",
        "nl": "Versla de baas.", "pl": "Pokonaj bossa.",
        "tr": "Bossu yen.", "sv": "Besegra bossen.",
        "no": "Beseir bossen.", "da": "Besejr bossen.", "ru": "Победи босса.",
    },
    "ach_loop": {
        "fr": "Éternel retour", "en": "Eternal Return",
        "es": "Eterno retorno", "de": "Ewige Wiederkehr",
        "it": "Eterno ritorno", "pt": "Eterno retorno",
        "nl": "Eeuwige terugkeer", "pl": "Wieczny powrót",
        "tr": "Ebedi dönüş", "sv": "Evig återkomst",
        "no": "Evig tilbakekomst", "da": "Evig tilbagekomst", "ru": "Вечное возвращение",
    },
    "ach_loop_d": {
        "fr": "Atteindre le stage 6.", "en": "Reach stage 6.",
        "es": "Alcanza la fase 6.", "de": "Erreiche Stage 6.",
        "it": "Raggiungi il livello 6.", "pt": "Chega à fase 6.",
        "nl": "Bereik stage 6.", "pl": "Osiągnij etap 6.",
        "tr": "6. aşamaya ulaş.", "sv": "Nå bana 6.",
        "no": "Nå bane 6.", "da": "Nå bane 6.", "ru": "Дойди до этапа 6.",
    },
    "ach_one_up_1337": {
        "fr": "1337", "en": "1337",
        "es": "1337", "de": "1337", "it": "1337", "pt": "1337",
        "nl": "1337", "pl": "1337", "tr": "1337", "sv": "1337",
        "no": "1337", "da": "1337", "ru": "1337",
    },
    "ach_one_up_1337_d": {
        "fr": "Gagner la vie à 1 337 points.", "en": "Earn the extra life at 1,337.",
        "es": "Gana la vida extra a 1.337.", "de": "Hol dir das Extraleben bei 1.337 Punkten.",
        "it": "Ottieni la vita extra a 1.337 punti.", "pt": "Ganha a vida extra aos 1.337 pontos.",
        "nl": "Verdien het extra leven bij 1.337 punten.", "pl": "Zdobądź dodatkowe życie przy 1 337 pkt.",
        "tr": "1.337 puanda ekstra canı kazan.", "sv": "Få extralivet vid 1 337 poäng.",
        "no": "Få ekstralivet ved 1 337 poeng.", "da": "Få ekstralivet ved 1.337 point.",
        "ru": "Получи доп. жизнь на 1 337 очках.",
    },
    "ach_elite_8086": {
        "fr": "8086", "en": "8086",
        "es": "8086", "de": "8086", "it": "8086", "pt": "8086",
        "nl": "8086", "pl": "8086", "tr": "8086", "sv": "8086",
        "no": "8086", "da": "8086", "ru": "8086",
    },
    "ach_elite_8086_d": {
        "fr": "Gagner la vie à 8 086 points.", "en": "Earn the extra life at 8,086.",
        "es": "Gana la vida extra a 8.086.", "de": "Hol dir das Extraleben bei 8.086 Punkten.",
        "it": "Ottieni la vita extra a 8.086 punti.", "pt": "Ganha a vida extra aos 8.086 pontos.",
        "nl": "Verdien het extra leven bij 8.086 punten.", "pl": "Zdobądź dodatkowe życie przy 8 086 pkt.",
        "tr": "8.086 puanda ekstra canı kazan.", "sv": "Få extralivet vid 8 086 poäng.",
        "no": "Få ekstralivet ved 8 086 poeng.", "da": "Få ekstralivet ved 8.086 point.",
        "ru": "Получи доп. жизнь на 8 086 очках.",
    },
    "ach_phenix_wake": {
        "fr": "Renaissance", "en": "Rebirth",
        "es": "Renacimiento", "de": "Wiedergeburt", "it": "Rinascita",
        "pt": "Renascimento", "nl": "Wedergeboorte", "pl": "Odrodzenie",
        "tr": "Yeniden doğuş", "sv": "Återfödelse",
        "no": "Gjenfødelse", "da": "Genfødsel", "ru": "Возрождение",
    },
    "ach_phenix_wake_d": {
        "fr": "Activer le mode PHENIX.", "en": "Activate PHENIX mode.",
        "es": "Activa el modo PHENIX.", "de": "Aktiviere den PHENIX-Modus.",
        "it": "Attiva la modalità PHENIX.", "pt": "Ativa o modo PHENIX.",
        "nl": "Activeer PHENIX-modus.", "pl": "Włącz tryb PHENIX.",
        "tr": "PHENIX modunu aç.", "sv": "Aktivera PHENIX-läge.",
        "no": "Aktiver PHENIX-modus.", "da": "Aktiver PHENIX-tilstand.",
        "ru": "Включи режим PHENIX.",
    },
    "ach_iron_curtain": {
        "fr": "Rideau de fer", "en": "Iron Curtain",
        "es": "Telón de acero", "de": "Eiserner Vorhang",
        "it": "Cortina di ferro", "pt": "Cortina de ferro",
        "nl": "IJzeren gordijn", "pl": "Żelazna kurtyna",
        "tr": "Demir perde", "sv": "Järnridån",
        "no": "Jernteppet", "da": "Jernteppet", "ru": "Железный занавес",
    },
    "ach_iron_curtain_d": {
        "fr": "Activer le bouclier SHIELD.", "en": "Activate the SHIELD.",
        "es": "Activa el escudo SHIELD.", "de": "Aktiviere das SHIELD.",
        "it": "Attiva lo scudo SHIELD.", "pt": "Ativa o escudo SHIELD.",
        "nl": "Activeer het SHIELD.", "pl": "Włącz tarczę SHIELD.",
        "tr": "SHIELD kalkanını aç.", "sv": "Aktivera SHIELD.",
        "no": "Aktiver SHIELD.", "da": "Aktiver SHIELD.",
        "ru": "Включи щит SHIELD.",
    },
    "ach_mixed_squad": {
        "fr": "Escadron mixte", "en": "Mixed Squadron",
        "es": "Escuadrón mixto", "de": "Gemischtes Geschwader",
        "it": "Squadrone misto", "pt": "Esquadrão misto",
        "nl": "Gemengd squadron", "pl": "Mieszana eskadra",
        "tr": "Karışık filo", "sv": "Blandad skvadron",
        "no": "Blandet skvadron", "da": "Blandet eskadrille",
        "ru": "Смешанная эскадрилья",
    },
    "ach_mixed_squad_d": {
        "fr": "Finir un stage en coop avec deux vaisseaux différents.",
        "en": "Clear a stage in co-op with two different ships.",
        "es": "Termina una fase en coop con naves distintas.",
        "de": "Schließe eine Stage im Koop mit zwei verschiedenen Schiffen ab.",
        "it": "Completa un livello in coop con due navicelle diverse.",
        "pt": "Termina uma fase em coop com duas naves diferentes.",
        "nl": "Haal een stage in coop met twee verschillende schepen.",
        "pl": "Ukończ etap w co-opie dwoma różnymi statkami.",
        "tr": "Co-op'ta iki farklı gemiyle bir aşamayı bitir.",
        "sv": "Klara en bana i co-op med två olika skepp.",
        "no": "Fullfør en bane i co-op med to ulike skip.",
        "da": "Klar en bane i co-op med to forskellige skibe.",
        "ru": "Пройди этап в коопе на разных кораблях.",
    },
    "ach_survivor": {
        "fr": "Insensible", "en": "Untouchable",
        "es": "Intocable", "de": "Unberührbar", "it": "Intoccabile",
        "pt": "Intocável", "nl": "Onaanraakbaar", "pl": "Nietykalny",
        "tr": "Dokunulmaz", "sv": "Oberörbar",
        "no": "Urørlig", "da": "Urørlig", "ru": "Неприкасаемый",
    },
    "ach_survivor_d": {
        "fr": "Finir un stage sans perdre de vie.",
        "en": "Clear a stage without losing a life.",
        "es": "Termina una fase sin perder una vida.",
        "de": "Schließe eine Stage ab, ohne ein Leben zu verlieren.",
        "it": "Completa un livello senza perdere vite.",
        "pt": "Termina uma fase sem perder uma vida.",
        "nl": "Haal een stage zonder een leven te verliezen.",
        "pl": "Ukończ etap bez utraty życia.",
        "tr": "Can kaybetmeden bir aşamayı bitir.",
        "sv": "Klara en bana utan att förlora ett liv.",
        "no": "Fullfør en bane uten å miste liv.",
        "da": "Klar en bane uden at miste liv.",
        "ru": "Пройди этап без потери жизни.",
    },
    "ach_ten_flags": {
        "fr": "Étendard", "en": "Standard",
        "es": "Estandarte", "de": "Standarte", "it": "Stendardo",
        "pt": "Estandarte", "nl": "Vaandel", "pl": "Sztandar",
        "tr": "Sancak", "sv": "Fana", "no": "Fane", "da": "Fane", "ru": "Знамя",
    },
    "ach_ten_flags_d": {
        "fr": "Vaincre 10 boss (grand drapeau).",
        "en": "Defeat 10 bosses (great flag).",
        "es": "Derrota 10 jefes (gran bandera).", "de": "Besiege 10 Bosse (große Flagge).",
        "it": "Sconfiggi 10 boss (grande bandiera).", "pt": "Derrota 10 chefes (grande bandeira).",
        "nl": "Versla 10 bazen (grote vlag).", "pl": "Pokonaj 10 bossów (wielka flaga).",
        "tr": "10 boss yen (büyük bayrak).", "sv": "Besegra 10 bossar (stor flagga).",
        "no": "Beseir 10 bosser (stort flagg).", "da": "Besejr 10 bosser (stort flag).",
        "ru": "Победи 10 боссов (большой флаг).",
    },
    "ach_veteran_clear": {
        "fr": "Vétéran", "en": "Veteran",
        "es": "Veterano", "de": "Veteran", "it": "Veterano",
        "pt": "Veterano", "nl": "Veteraan", "pl": "Weteran",
        "tr": "Veteran", "sv": "Veteran", "no": "Veteran", "da": "Veteran", "ru": "Ветеран",
    },
    "ach_veteran_clear_d": {
        "fr": "Tuer un boss en difficulté Vétéran.",
        "en": "Defeat a boss on Veteran.",
        "es": "Derrota un jefe en Veterano.", "de": "Besiege einen Boss auf Veteran.",
        "it": "Sconfiggi un boss in Veterano.", "pt": "Derrota um chefe no Veterano.",
        "nl": "Versla een baas op Veteraan.", "pl": "Pokonaj bossa na Weteranie.",
        "tr": "Veteran zorlukta bir boss yen.", "sv": "Besegra en boss på Veteran.",
        "no": "Beseir en boss på Veteran.", "da": "Besejr en boss på Veteran.",
        "ru": "Победи босса на Ветеране.",
    },
    "ach_no_edge": {
        "fr": "Hors circuit", "en": "Off the Grid",
        "es": "Fuera de circuito", "de": "Kein Kontakt", "it": "Fuori circuito",
        "pt": "Fora da rede", "nl": "Geen contact", "pl": "Bez kontaktu",
        "tr": "Temas yok", "sv": "Ingen kontakt", "no": "Ingen kontakt",
        "da": "Ingen kontakt", "ru": "Без стенки",
    },
    "ach_no_edge_d": {
        "fr": "Finir le stage 1 sans toucher les murs électriques.",
        "en": "Clear stage 1 without touching the electric walls.",
        "es": "Termina la fase 1 sin tocar los muros eléctricos.",
        "de": "Schließe Stage 1 ab, ohne die Elektrowände zu berühren.",
        "it": "Completa il livello 1 senza toccare i muri elettrici.",
        "pt": "Termina a fase 1 sem tocar nas paredes elétricas.",
        "nl": "Haal stage 1 zonder de stroommuren te raken.",
        "pl": "Ukończ etap 1 bez dotykania elektrycznych ścian.",
        "tr": "Elektrikli duvarlara dokunmadan 1. aşamayı bitir.",
        "sv": "Klara bana 1 utan att röra de elektriska väggarna.",
        "no": "Fullfør bane 1 uten å røre de elektriske veggene.",
        "da": "Klar bane 1 uden at røre de elektriske vægge.",
        "ru": "Пройди этап 1, не касаясь электрических стен.",
    },
    "ach_hotseat": {
        "fr": "La relève", "en": "Tag In",
        "es": "El relevo", "de": "Wechsel", "it": "Il cambio",
        "pt": "A rendição", "nl": "Wissel", "pl": "Zmiana",
        "tr": "Değişim", "sv": "Byte", "no": "Bytte", "da": "Skift", "ru": "Смена",
    },
    "ach_hotseat_d": {
        "fr": "Jouer le tour du joueur 2 en hot seat.",
        "en": "Play player 2's turn in hot-seat.",
        "es": "Juega el turno del jugador 2 en hot seat.",
        "de": "Spiele den Zug von Spieler 2 im Hot Seat.",
        "it": "Gioca il turno del giocatore 2 in hot seat.",
        "pt": "Joga o turno do jogador 2 em hot seat.",
        "nl": "Speel de beurt van speler 2 in hot seat.",
        "pl": "Zagraj turę gracza 2 w trybie hot seat.",
        "tr": "Hot seat modunda 2. oyuncunun sırasını oyna.",
        "sv": "Spela spelare 2:s tur i hot seat.",
        "no": "Spill spiller 2 sin tur i hot seat.",
        "da": "Spil spiller 2s tur i hot seat.",
        "ru": "Сыграй ход игрока 2 в режиме hot seat.",
    },
    "ach_gauge_max": {
        "fr": "Surcharge", "en": "Overload",
        "es": "Sobrecarga", "de": "Überladung", "it": "Sovraccarico",
        "pt": "Sobrecarga", "nl": "Overbelasting", "pl": "Przeciążenie",
        "tr": "Aşırı yük", "sv": "Överbelastning", "no": "Overbelastning",
        "da": "Overbelastning", "ru": "Перегрузка",
    },
    "ach_gauge_max_d": {
        "fr": "Monter la jauge PHENIX à 10.",
        "en": "Fill the PHENIX gauge to 10.",
        "es": "Llena la barra PHENIX a 10.",
        "de": "Fülle die PHENIX-Leiste bis 10.",
        "it": "Riempi la barra PHENIX a 10.",
        "pt": "Enche a barra PHENIX a 10.",
        "nl": "Vul de PHENIX-meter tot 10.",
        "pl": "Napełnij pasek PHENIX do 10.",
        "tr": "PHENIX göstergesini 10'a çıkar.",
        "sv": "Fyll PHENIX-mätaren till 10.",
        "no": "Fyll PHENIX-måleren til 10.",
        "da": "Fyld PHENIX-måleren op til 10.",
        "ru": "Наполни шкалу PHENIX до 10.",
    },
    "ach_credits_watch": {
        "fr": "Générique", "en": "Roll Call",
        "es": "Genérico", "de": "Abspann", "it": "Titoli",
        "pt": "Créditos", "nl": "Aftiteling", "pl": "Napisy",
        "tr": "Jenerik", "sv": "Eftertext", "no": "Rulletekst",
        "da": "Rulletekst", "ru": "Титры",
    },
    "ach_credits_watch_d": {
        "fr": "Regarder les crédits jusqu'au bout.",
        "en": "Watch the credits all the way through.",
        "es": "Mira los créditos hasta el final.",
        "de": "Sieh dir den Abspann ganz an.",
        "it": "Guarda i titoli fino alla fine.",
        "pt": "Vê os créditos até ao fim.",
        "nl": "Bekijk de aftiteling helemaal.",
        "pl": "Obejrzyj napisy do końca.",
        "tr": "Jeneriği sonuna kadar izle.",
        "sv": "Titta klart på eftertexten.",
        "no": "Se rulleteksten helt ferdig.",
        "da": "Se rulleteksten til ende.",
        "ru": "Досмотри титры до конца.",
    },
    "ach_listen_menu": {
        "fr": "Eternal Dawn", "en": "Eternal Dawn",
        "es": "Eternal Dawn", "de": "Eternal Dawn", "it": "Eternal Dawn",
        "pt": "Eternal Dawn", "nl": "Eternal Dawn", "pl": "Eternal Dawn",
        "tr": "Eternal Dawn", "sv": "Eternal Dawn", "no": "Eternal Dawn",
        "da": "Eternal Dawn", "ru": "Eternal Dawn",
    },
    "ach_listen_menu_d": {
        "fr": "Écouter la musique du menu en entier.",
        "en": "Listen to the menu theme all the way through.",
        "es": "Escucha la música del menú completa.",
        "de": "Hör dir die Menümusik ganz an.",
        "it": "Ascolta tutta la musica del menu.",
        "pt": "Ouve a música do menu inteira.",
        "nl": "Luister het menunummer helemaal uit.",
        "pl": "Wysłuchaj całego motywu menu.",
        "tr": "Menü müziğini sonuna kadar dinle.",
        "sv": "Lyssna klart på menytemat.",
        "no": "Hør menytemaet helt ferdig.",
        "da": "Lyt til menutemaet til ende.",
        "ru": "Дослушай тему меню.",
    },
    "ach_listen_hs": {
        "fr": "Game Over", "en": "Game Over",
        "es": "Game Over", "de": "Game Over", "it": "Game Over",
        "pt": "Game Over", "nl": "Game Over", "pl": "Game Over",
        "tr": "Game Over", "sv": "Game Over", "no": "Game Over",
        "da": "Game Over", "ru": "Game Over",
    },
    "ach_listen_hs_d": {
        "fr": "Écouter la musique des high scores en entier.",
        "en": "Listen to the high-score theme all the way through.",
        "es": "Escucha la música de récords completa.",
        "de": "Hör dir die Highscore-Musik ganz an.",
        "it": "Ascolta tutta la musica della classifica.",
        "pt": "Ouve a música dos recordes inteira.",
        "nl": "Luister het highscore-nummer helemaal uit.",
        "pl": "Wysłuchaj całego motywu rekordów.",
        "tr": "Skor müziğini sonuna kadar dinle.",
        "sv": "Lyssna klart på topplistemusiken.",
        "no": "Hør topplistetemaet helt ferdig.",
        "da": "Lyt til highscore-temaet til ende.",
        "ru": "Дослушай тему рекордов.",
    },
    "ach_listen_credits": {
        "fr": "Last Coin", "en": "Last Coin",
        "es": "Last Coin", "de": "Last Coin", "it": "Last Coin",
        "pt": "Last Coin", "nl": "Last Coin", "pl": "Last Coin",
        "tr": "Last Coin", "sv": "Last Coin", "no": "Last Coin",
        "da": "Last Coin", "ru": "Last Coin",
    },
    "ach_listen_credits_d": {
        "fr": "Écouter la musique des crédits en entier.",
        "en": "Listen to the credits theme all the way through.",
        "es": "Escucha la música de créditos completa.",
        "de": "Hör dir die Abspann-Musik ganz an.",
        "it": "Ascolta tutta la musica dei titoli.",
        "pt": "Ouve a música dos créditos inteira.",
        "nl": "Luister het aftitelingsnummer helemaal uit.",
        "pl": "Wysłuchaj całego motywu napisów.",
        "tr": "Jenerik müziğini sonuna kadar dinle.",
        "sv": "Lyssna klart på eftertextmusiken.",
        "no": "Hør rulletekst-temaet helt ferdig.",
        "da": "Lyt til rulletekst-temaet til ende.",
        "ru": "Дослушай тему титров.",
    },
    "ach_listen_nostalgie_start": {
        "fr": "Nostalgie interdite", "en": "Nostalgie interdite",
        "es": "Nostalgie interdite", "de": "Nostalgie interdite", "it": "Nostalgie interdite",
        "pt": "Nostalgie interdite", "nl": "Nostalgie interdite", "pl": "Nostalgie interdite",
        "tr": "Nostalgie interdite", "sv": "Nostalgie interdite", "no": "Nostalgie interdite",
        "da": "Nostalgie interdite", "ru": "Nostalgie interdite",
    },
    "ach_listen_nostalgie_start_d": {
        "fr": "Écouter Nostalgie interdite en entier.",
        "en": "Listen to Nostalgie interdite all the way through.",
        "es": "Escucha Nostalgie interdite completa.",
        "de": "Hör dir Nostalgie interdite ganz an.",
        "it": "Ascolta tutta Nostalgie interdite.",
        "pt": "Ouve Nostalgie interdite inteira.",
        "nl": "Luister Nostalgie interdite helemaal uit.",
        "pl": "Wysłuchaj całego utworu Nostalgie interdite.",
        "tr": "Nostalgie interdite parçasını sonuna kadar dinle.",
        "sv": "Lyssna klart på Nostalgie interdite.",
        "no": "Hør Nostalgie interdite helt ferdig.",
        "da": "Lyt til Nostalgie interdite til ende.",
        "ru": "Дослушай Nostalgie interdite.",
    },
    "ach_listen_nostalgie_elise": {
        "fr": "Nostalgie pour Élise", "en": "Nostalgie pour Elise",
        "es": "Nostalgie pour Elise", "de": "Nostalgie pour Elise", "it": "Nostalgie pour Elise",
        "pt": "Nostalgie pour Elise", "nl": "Nostalgie pour Elise", "pl": "Nostalgie pour Elise",
        "tr": "Nostalgie pour Elise", "sv": "Nostalgie pour Elise", "no": "Nostalgie pour Elise",
        "da": "Nostalgie pour Elise", "ru": "Nostalgie pour Elise",
    },
    "ach_listen_nostalgie_elise_d": {
        "fr": "Écouter Nostalgie pour Élise en entier.",
        "en": "Listen to Nostalgie pour Elise all the way through.",
        "es": "Escucha Nostalgie pour Elise completa.",
        "de": "Hör dir Nostalgie pour Elise ganz an.",
        "it": "Ascolta tutta Nostalgie pour Elise.",
        "pt": "Ouve Nostalgie pour Elise inteira.",
        "nl": "Luister Nostalgie pour Elise helemaal uit.",
        "pl": "Wysłuchaj całego utworu Nostalgie pour Elise.",
        "tr": "Nostalgie pour Elise parçasını sonuna kadar dinle.",
        "sv": "Lyssna klart på Nostalgie pour Elise.",
        "no": "Hør Nostalgie pour Elise helt ferdig.",
        "da": "Lyt til Nostalgie pour Elise til ende.",
        "ru": "Дослушай Nostalgie pour Elise.",
    },
    "ach_listen_music_all": {
        "fr": "Jukebox complet", "en": "Full jukebox",
        "es": "Jukebox completo", "de": "Jukebox komplett", "it": "Jukebox completo",
        "pt": "Jukebox completo", "nl": "Volledige jukebox", "pl": "Pełny jukebox",
        "tr": "Tam jukebox", "sv": "Full jukebox", "no": "Full jukebox",
        "da": "Fuld jukebox", "ru": "Весь джукбокс",
    },
    "ach_listen_music_all_d": {
        "fr": "Débloquer tous les hauts faits musicaux.",
        "en": "Unlock every music achievement.",
        "es": "Desbloquea todos los logros musicales.",
        "de": "Alle Musik-Erfolge freischalten.",
        "it": "Sblocca tutti gli obiettivi musicali.",
        "pt": "Desbloqueia todos os feitos musicais.",
        "nl": "Ontgrendel alle muziekprestaties.",
        "pl": "Odblokuj wszystkie osiągnięcia muzyczne.",
        "tr": "Tüm müzik başarımlarını aç.",
        "sv": "Lås upp alla musikprestationer.",
        "no": "Lås opp alle musikkprestasjoner.",
        "da": "Lås alle musikpræstationer op.",
        "ru": "Открой все музыкальные достижения.",
    },

    "jukebox": {
        "fr": "JUKEBOX", "en": "JUKEBOX", "es": "JUKEBOX", "de": "JUKEBOX", "it": "JUKEBOX",
        "pt": "JUKEBOX", "nl": "JUKEBOX", "pl": "JUKEBOX", "tr": "JUKEBOX", "sv": "JUKEBOX",
        "no": "JUKEBOX", "da": "JUKEBOX", "ru": "ДЖУКБОКС",
    },
    "juke_eternal": {
        "fr": "Phenix - Eternal Dawn I (Opening)",
        "en": "Phenix - Eternal Dawn I (Opening)",
        "es": "Phenix - Eternal Dawn I (Opening)",
        "de": "Phenix - Eternal Dawn I (Opening)",
        "it": "Phenix - Eternal Dawn I (Opening)",
        "pt": "Phenix - Eternal Dawn I (Opening)",
        "nl": "Phenix - Eternal Dawn I (Opening)",
        "pl": "Phenix - Eternal Dawn I (Opening)",
        "tr": "Phenix - Eternal Dawn I (Opening)",
        "sv": "Phenix - Eternal Dawn I (Opening)",
        "no": "Phenix - Eternal Dawn I (Opening)",
        "da": "Phenix - Eternal Dawn I (Opening)",
        "ru": "Phenix - Eternal Dawn I (Opening)",
    },
    "juke_gameover": {
        "fr": "Phenix - Eternal Dawn II (Game Over)",
        "en": "Phenix - Eternal Dawn II (Game Over)",
        "es": "Phenix - Eternal Dawn II (Game Over)",
        "de": "Phenix - Eternal Dawn II (Game Over)",
        "it": "Phenix - Eternal Dawn II (Game Over)",
        "pt": "Phenix - Eternal Dawn II (Game Over)",
        "nl": "Phenix - Eternal Dawn II (Game Over)",
        "pl": "Phenix - Eternal Dawn II (Game Over)",
        "tr": "Phenix - Eternal Dawn II (Game Over)",
        "sv": "Phenix - Eternal Dawn II (Game Over)",
        "no": "Phenix - Eternal Dawn II (Game Over)",
        "da": "Phenix - Eternal Dawn II (Game Over)",
        "ru": "Phenix - Eternal Dawn II (Game Over)",
    },
    "juke_lastcoin": {
        "fr": "Phenix - Last Coin (Credits)",
        "en": "Phenix - Last Coin (Credits)",
        "es": "Phenix - Last Coin (Credits)",
        "de": "Phenix - Last Coin (Credits)",
        "it": "Phenix - Last Coin (Credits)",
        "pt": "Phenix - Last Coin (Credits)",
        "nl": "Phenix - Last Coin (Credits)",
        "pl": "Phenix - Last Coin (Credits)",
        "tr": "Phenix - Last Coin (Credits)",
        "sv": "Phenix - Last Coin (Credits)",
        "no": "Phenix - Last Coin (Credits)",
        "da": "Phenix - Last Coin (Credits)",
        "ru": "Phenix - Last Coin (Credits)",
    },
    "juke_nostalgie_start": {
        "fr": "Phoenix - Nostalgie interdite (Start)",
        "en": "Phoenix - Nostalgie interdite (Start)",
        "es": "Phoenix - Nostalgie interdite (Start)",
        "de": "Phoenix - Nostalgie interdite (Start)",
        "it": "Phoenix - Nostalgie interdite (Start)",
        "pt": "Phoenix - Nostalgie interdite (Start)",
        "nl": "Phoenix - Nostalgie interdite (Start)",
        "pl": "Phoenix - Nostalgie interdite (Start)",
        "tr": "Phoenix - Nostalgie interdite (Start)",
        "sv": "Phoenix - Nostalgie interdite (Start)",
        "no": "Phoenix - Nostalgie interdite (Start)",
        "da": "Phoenix - Nostalgie interdite (Start)",
        "ru": "Phoenix - Nostalgie interdite (Start)",
    },
    "juke_nostalgie_elise": {
        "fr": "Phoenix - Nostalgie pour Élise (Final)",
        "en": "Phoenix - Nostalgie pour Elise (Final)",
        "es": "Phoenix - Nostalgie pour Elise (Final)",
        "de": "Phoenix - Nostalgie pour Elise (Final)",
        "it": "Phoenix - Nostalgie pour Elise (Final)",
        "pt": "Phoenix - Nostalgie pour Elise (Final)",
        "nl": "Phoenix - Nostalgie pour Elise (Final)",
        "pl": "Phoenix - Nostalgie pour Elise (Final)",
        "tr": "Phoenix - Nostalgie pour Elise (Final)",
        "sv": "Phoenix - Nostalgie pour Elise (Final)",
        "no": "Phoenix - Nostalgie pour Elise (Final)",
        "da": "Phoenix - Nostalgie pour Elise (Final)",
        "ru": "Phoenix - Nostalgie pour Elise (Final)",
    },
    "loading": {
        "fr": "CHARGEMENT", "en": "LOADING", "es": "CARGANDO", "de": "LADEN", "it": "CARICAMENTO", "pt": "A CARREGAR",
        "nl": "LADEN", "pl": "WCZYTYWANIE", "tr": "YÜKLENİYOR", "sv": "LADDAR", "no": "LASTER", "da": "INDLÆSER",
        "ru": "ЗАГРУЗКА",
    },
    "juke_lyrics": {
        "fr": "PAROLES", "en": "LYRICS", "es": "LETRA", "de": "SONGTEXT", "it": "TESTO", "pt": "LETRA",
        "nl": "SONGTEKST", "pl": "TEKST", "tr": "SÖZLER", "sv": "TEXT", "no": "TEKST", "da": "TEKST", "ru": "ТЕКСТ",
    },
    "juke_now_playing": {
        "fr": "EN LECTURE", "en": "NOW PLAYING", "es": "SONANDO", "de": "LÄUFT GERADE", "it": "IN RIPRODUZIONE",
        "pt": "A TOCAR", "nl": "NU AFGESPEELD", "pl": "TERAZ GRA", "tr": "ÇALIYOR", "sv": "SPELAS NU", "no": "SPILLES NÅ",
        "da": "AFSPILLES NU", "ru": "СЕЙЧАС ИГРАЕТ",
    },
    "juke_paused": {
        "fr": "EN PAUSE", "en": "PAUSED", "es": "EN PAUSA", "de": "PAUSIERT", "it": "IN PAUSA", "pt": "EM PAUSA",
        "nl": "GEPAUZEERD", "pl": "WSTRZYMANO", "tr": "DURAKLATILDI", "sv": "PAUSAD", "no": "PAUSET", "da": "PAUSET",
        "ru": "ПАУЗА",
    },
    "juke_selected": {
        "fr": "SÉLECTION", "en": "SELECTED", "es": "SELECCIÓN", "de": "AUSGEWÄHLT", "it": "SELEZIONE", "pt": "SELEÇÃO",
        "nl": "GESELECTEERD", "pl": "WYBRANO", "tr": "SEÇİLİ", "sv": "VALD", "no": "VALGT", "da": "VALGT", "ru": "ВЫБРАНО",
    },
    "juke_group_video": {
        "fr": "VIDÉO", "en": "VIDEO", "es": "VÍDEO", "de": "VIDEO", "it": "VIDEO", "pt": "VÍDEO", "nl": "VIDEO",
        "pl": "WIDEO", "tr": "VİDEO", "sv": "VIDEO", "no": "VIDEO", "da": "VIDEO", "ru": "ВИДЕО",
    },
    "juke_no_lyrics": {
        "fr": "Paroles à venir", "en": "Lyrics coming soon", "es": "Letra próximamente", "de": "Songtext folgt",
        "it": "Testo in arrivo", "pt": "Letra em breve", "nl": "Songtekst volgt", "pl": "Tekst wkrótce",
        "tr": "Sözler yakında", "sv": "Text kommer snart", "no": "Tekst kommer snart", "da": "Tekst følger snart",
        "ru": "Текст скоро появится",
    },
    "juke_instrumental": {
        "fr": "Instrumental", "en": "Instrumental", "es": "Instrumental", "de": "Instrumental", "it": "Strumentale",
        "pt": "Instrumental", "nl": "Instrumentaal", "pl": "Instrumentalny", "tr": "Enstrümantal",
        "sv": "Instrumental", "no": "Instrumental", "da": "Instrumental", "ru": "Инструментал",
    },
    "juke_lyra_eternal_dawn": {
        "fr": "Lyra Voss - Eternal Dawn",
        "en": "Lyra Voss - Eternal Dawn",
        "es": "Lyra Voss - Eternal Dawn",
        "de": "Lyra Voss - Eternal Dawn",
        "it": "Lyra Voss - Eternal Dawn",
        "pt": "Lyra Voss - Eternal Dawn",
        "nl": "Lyra Voss - Eternal Dawn",
        "pl": "Lyra Voss - Eternal Dawn",
        "tr": "Lyra Voss - Eternal Dawn",
        "sv": "Lyra Voss - Eternal Dawn",
        "no": "Lyra Voss - Eternal Dawn",
        "da": "Lyra Voss - Eternal Dawn",
        "ru": "Lyra Voss - Eternal Dawn",
    },
    "juke_lyra_what_we_lost": {
        "fr": "Lyra Voss - What We Lost",
        "en": "Lyra Voss - What We Lost",
        "es": "Lyra Voss - What We Lost",
        "de": "Lyra Voss - What We Lost",
        "it": "Lyra Voss - What We Lost",
        "pt": "Lyra Voss - What We Lost",
        "nl": "Lyra Voss - What We Lost",
        "pl": "Lyra Voss - What We Lost",
        "tr": "Lyra Voss - What We Lost",
        "sv": "Lyra Voss - What We Lost",
        "no": "Lyra Voss - What We Lost",
        "da": "Lyra Voss - What We Lost",
        "ru": "Lyra Voss - What We Lost",
    },
    "juke_lyra_no_mercy_left": {
        "fr": "Lyra Voss - No Mercy Left",
        "en": "Lyra Voss - No Mercy Left",
        "es": "Lyra Voss - No Mercy Left",
        "de": "Lyra Voss - No Mercy Left",
        "it": "Lyra Voss - No Mercy Left",
        "pt": "Lyra Voss - No Mercy Left",
        "nl": "Lyra Voss - No Mercy Left",
        "pl": "Lyra Voss - No Mercy Left",
        "tr": "Lyra Voss - No Mercy Left",
        "sv": "Lyra Voss - No Mercy Left",
        "no": "Lyra Voss - No Mercy Left",
        "da": "Lyra Voss - No Mercy Left",
        "ru": "Lyra Voss - No Mercy Left",
    },
    "juke_lyra_oldest_fear": {
        "fr": "Lyra Voss - Oldest Fear",
        "en": "Lyra Voss - Oldest Fear",
        "es": "Lyra Voss - Oldest Fear",
        "de": "Lyra Voss - Oldest Fear",
        "it": "Lyra Voss - Oldest Fear",
        "pt": "Lyra Voss - Oldest Fear",
        "nl": "Lyra Voss - Oldest Fear",
        "pl": "Lyra Voss - Oldest Fear",
        "tr": "Lyra Voss - Oldest Fear",
        "sv": "Lyra Voss - Oldest Fear",
        "no": "Lyra Voss - Oldest Fear",
        "da": "Lyra Voss - Oldest Fear",
        "ru": "Lyra Voss - Oldest Fear",
    },
    "juke_lyra_when_we_looked_up": {
        "fr": "Lyra Voss - When We Looked Up",
        "en": "Lyra Voss - When We Looked Up",
        "es": "Lyra Voss - When We Looked Up",
        "de": "Lyra Voss - When We Looked Up",
        "it": "Lyra Voss - When We Looked Up",
        "pt": "Lyra Voss - When We Looked Up",
        "nl": "Lyra Voss - When We Looked Up",
        "pl": "Lyra Voss - When We Looked Up",
        "tr": "Lyra Voss - When We Looked Up",
        "sv": "Lyra Voss - When We Looked Up",
        "no": "Lyra Voss - When We Looked Up",
        "da": "Lyra Voss - When We Looked Up",
        "ru": "Lyra Voss - When We Looked Up",
    },
    "juke_lyra_when_we_looked_up_unplugged": {
        "fr": "Lyra Voss - When We Looked Up (Unplugged)",
        "en": "Lyra Voss - When We Looked Up (Unplugged)",
        "es": "Lyra Voss - When We Looked Up (Unplugged)",
        "de": "Lyra Voss - When We Looked Up (Unplugged)",
        "it": "Lyra Voss - When We Looked Up (Unplugged)",
        "pt": "Lyra Voss - When We Looked Up (Unplugged)",
        "nl": "Lyra Voss - When We Looked Up (Unplugged)",
        "pl": "Lyra Voss - When We Looked Up (Unplugged)",
        "tr": "Lyra Voss - When We Looked Up (Unplugged)",
        "sv": "Lyra Voss - When We Looked Up (Unplugged)",
        "no": "Lyra Voss - When We Looked Up (Unplugged)",
        "da": "Lyra Voss - When We Looked Up (Unplugged)",
        "ru": "Lyra Voss - When We Looked Up (Unplugged)",
    },
    "juke_intro": {
        "fr": "Vidéo d'intro", "en": "Intro video",
        "es": "Vídeo de introducción", "de": "Intro-Video", "it": "Video introduttivo",
        "pt": "Vídeo de introdução", "nl": "Introvideo", "pl": "Film wprowadzający",
        "tr": "Giriş videosu", "sv": "Introfilm", "no": "Introfilm",
        "da": "Introvideo", "ru": "Вступительное видео",
    },
    "juke_hint": {
        "fr": "Gauche / Droite : pages     Entrée : lecture     Échap : High Scores",
        "en": "Left / Right: pages     Enter: play     Esc: High Scores",
        "es": "Izquierda / Derecha: páginas     Enter: reproducir     Esc: Récords",
        "de": "Links / Rechts: Seiten     Enter: Abspielen     Esc: Highscores",
        "it": "Sinistra / Destra: pagine     Invio: riproduci     Esc: Classifica",
        "pt": "Esquerda / Direita: páginas     Enter: tocar     Esc: Recordes",
        "nl": "Links / Rechts: pagina's     Enter: afspelen     Esc: Highscores",
        "pl": "Lewo / Prawo: strony     Enter: odtwórz     Esc: Rekordy",
        "tr": "Sol / Sağ: sayfalar     Enter: çal     Esc: Skorlar",
        "sv": "Vänster / Höger: sidor     Enter: spela     Esc: Topplista",
        "no": "Venstre / Høyre: sider     Enter: spill av     Esc: Toppliste",
        "da": "Venstre / Højre: sider     Enter: afspil     Esc: High scores",
        "ru": "Влево / Вправо: страницы     Enter: играть     Esc: Рекорды",
    },
    "juke_hint_video": {
        "fr": "Échap / Entrée : arrêter la vidéo",
        "en": "Esc / Enter: stop video",
        "es": "Esc / Enter: detener el vídeo",
        "de": "Esc / Enter: Video stoppen",
        "it": "Esc / Invio: ferma il video",
        "pt": "Esc / Enter: parar o vídeo",
        "nl": "Esc / Enter: video stoppen",
        "pl": "Esc / Enter: zatrzymaj wideo",
        "tr": "Esc / Enter: videoyu durdur",
        "sv": "Esc / Enter: stoppa filmen",
        "no": "Esc / Enter: stopp videoen",
        "da": "Esc / Enter: stop videoen",
        "ru": "Esc / Enter: остановить видео",
    },
    "credits": {
        "fr": "CRÉDITS", "en": "CREDITS", "es": "CRÉDITOS", "de": "CREDITS", "it": "CREDITI",
        "pt": "CRÉDITOS", "nl": "CREDITS", "pl": "TWÓRCY", "tr": "JENERİK", "sv": "EFTERTEXT",
        "no": "RULLETEKST", "da": "RULLETEKST", "ru": "ТИТРЫ",
    },
    "quit": {
        "fr": "QUITTER", "en": "QUIT", "es": "SALIR", "de": "BEENDEN", "it": "ESCI",
        "pt": "SAIR", "nl": "AFSLUITEN", "pl": "WYJŚCIE", "tr": "ÇIKIŞ", "sv": "AVSLUTA",
        "no": "AVSLUTT", "da": "AFSLUT", "ru": "ВЫХОД",
    },
    "diff_novice": {
        "fr": "Novice", "en": "Novice", "es": "Novato", "de": "Anfänger", "it": "Principiante",
        "pt": "Iniciante", "nl": "Beginner", "pl": "Początkujący", "tr": "Acemi", "sv": "Nybörjare",
        "no": "Nybegynner", "da": "Begynder", "ru": "Новичок",
    },
    "diff_normal": {
        "fr": "Normal", "en": "Normal", "es": "Normal", "de": "Normal", "it": "Normale",
        "pt": "Normal", "nl": "Normaal", "pl": "Normalny", "tr": "Normal", "sv": "Normal",
        "no": "Normal", "da": "Normal", "ru": "Обычный",
    },
    "diff_veteran": {
        "fr": "Vétéran", "en": "Veteran", "es": "Veterano", "de": "Veteran", "it": "Veterano",
        "pt": "Veterano", "nl": "Veteraan", "pl": "Weteran", "tr": "Veteran", "sv": "Veteran",
        "no": "Veteran", "da": "Veteran", "ru": "Ветеран",
    },
    "gamepad_detected": {
        "fr": "Manette détectée", "en": "Gamepad detected", "es": "Mando detectado",
        "de": "Gamepad erkannt", "it": "Controller rilevato", "pt": "Comando detetado",
        "nl": "Controller gedetecteerd", "pl": "Wykryto pad", "tr": "Oyun kolu algılandı",
        "sv": "Handkontroll upptäckt", "no": "Kontroller oppdaget", "da": "Controller registreret",
        "ru": "Геймпад обнаружен",
    },
    "gamepad_none": {
        "fr": "Aucune manette détectée", "en": "No gamepad detected", "es": "Ningún mando detectado",
        "de": "Kein Gamepad erkannt", "it": "Nessun controller", "pt": "Nenhum comando",
        "nl": "Geen controller", "pl": "Brak pada", "tr": "Oyun kolu algılanmadı",
        "sv": "Ingen handkontroll", "no": "Ingen kontroller", "da": "Ingen controller",
        "ru": "Геймпад не найден",
    },
    "press_confirm": {
        "fr": "ENTRÉE / A  —  Valider", "en": "ENTER / A  —  Confirm", "es": "ENTER / A  —  Confirmar",
        "de": "ENTER / A  —  Bestätigen", "it": "INVIO / A  —  Conferma", "pt": "ENTER / A  —  Confirmar",
        "nl": "ENTER / A  —  Bevestigen", "pl": "ENTER / A  —  Zatwierdź", "tr": "ENTER / A  —  Onayla",
        "sv": "ENTER / A  —  Bekräfta", "no": "ENTER / A  —  Bekreft", "da": "ENTER / A  —  Bekræft",
        "ru": "ENTER / A  —  Подтвердить",
    },
    "subtitle": {
        "fr": "Un remake moderne du classique de l'arcade",
        "en": "A modern remake of the classic arcade game",
        "es": "Un remake moderno del clásico arcade",
        "de": "Ein modernes Remake des Arcade-Klassikers",
        "it": "Un remake moderno del classico arcade",
        "pt": "Um remake moderno do clássico das arcadas",
        "nl": "Een moderne remake van de arcadeklassieker",
        "pl": "Nowoczesny remake klasycznej gry arcade",
        "tr": "Klasik arcade oyununun modern yeniden yapımı",
        "sv": "En modern remake av arkadklassikern",
        "no": "En moderne remake av arkadeklassikeren",
        "da": "En moderne remake af arkadeklassikeren",
        "ru": "Современный ремейк классического аркадного хита",
    },
    # Options
    "opt_control": {
        "fr": "Contrôle", "en": "Controls", "es": "Controles", "de": "Steuerung", "it": "Comandi",
        "pt": "Controlo", "nl": "Besturing", "pl": "Sterowanie", "tr": "Kontrol", "sv": "Kontroller",
        "no": "Kontroller", "da": "Styring", "ru": "Управление",
    },
    "opt_autofire": {
        "fr": "Tir automatique", "en": "Auto fire", "es": "Disparo auto", "de": "Autofeuer",
        "it": "Fuoco auto", "pt": "Tiro auto", "nl": "Autovuur", "pl": "Autoogień",
        "tr": "Otomatik ateş", "sv": "Autoeld", "no": "Autoild", "da": "Autoild",
        "ru": "Автоогонь",
    },
    "opt_sfx": {
        "fr": "Volume SFX", "en": "SFX Volume", "es": "Volumen SFX", "de": "SFX-Lautstärke",
        "it": "Volume SFX", "pt": "Volume SFX", "nl": "SFX-volume", "pl": "Głośność SFX",
        "tr": "SFX Sesi", "sv": "SFX-volym", "no": "SFX-volum", "da": "SFX-lydstyrke",
        "ru": "Громкость SFX",
    },
    "opt_music": {
        "fr": "Volume Musique", "en": "Music Volume", "es": "Volumen Música", "de": "Musiklautstärke",
        "it": "Volume Musica", "pt": "Volume Música", "nl": "Muziekvolume", "pl": "Głośność muzyki",
        "tr": "Müzik Sesi", "sv": "Musikvolym", "no": "Musikkvolum", "da": "Musiklydstyrke",
        "ru": "Громкость музыки",
    },
    "opt_audio": {
        "fr": "Audio en jeu", "en": "In-game audio", "es": "Audio en partida", "de": "Audio im Spiel",
        "it": "Audio in gioco", "pt": "Áudio no jogo", "nl": "Audio in-game", "pl": "Audio w grze",
        "tr": "Oyun içi ses", "sv": "Ljud i spelet", "no": "Lyd i spillet", "da": "Lyd i spillet",
        "ru": "Звук в игре",
    },
    "audio_sfx": {
        "fr": "Bruitages", "en": "SFX", "es": "Efectos", "de": "Effekte",
        "it": "Effetti", "pt": "Efeitos", "nl": "Effecten", "pl": "Efekty",
        "tr": "Efekt", "sv": "Effekter", "no": "Effekter", "da": "Effekter",
        "ru": "Эффекты",
    },
    "audio_sfx_music": {
        "fr": "Bruitages + musique", "en": "SFX + music", "es": "Efectos + música",
        "de": "Effekte + Musik", "it": "Effetti + musica", "pt": "Efeitos + música",
        "nl": "Effecten + muziek", "pl": "Efekty + muzyka", "tr": "Efekt + müzik",
        "sv": "Effekter + musik", "no": "Effekter + musikk", "da": "Effekter + musik",
        "ru": "Эффекты + музыка",
    },
    "audio_music": {
        "fr": "Musique", "en": "Music", "es": "Música", "de": "Musik",
        "it": "Musica", "pt": "Música", "nl": "Muziek", "pl": "Muzyka",
        "tr": "Müzik", "sv": "Musik", "no": "Musikk", "da": "Musik",
        "ru": "Музыка",
    },
    "audio_off": {
        "fr": "Off", "en": "Off", "es": "Apagado", "de": "Aus",
        "it": "Off", "pt": "Off", "nl": "Uit", "pl": "Wył.",
        "tr": "Kapalı", "sv": "Av", "no": "Av", "da": "Fra",
        "ru": "Выкл",
    },
    "opt_ingame": {
        "fr": "Musique en jeu", "en": "In-game music",
        "es": "Música en partida", "de": "Musik im Spiel",
        "it": "Musica in gioco", "pt": "Música no jogo",
        "nl": "Muziek in-game", "pl": "Muzyka w grze",
        "tr": "Oyun içi müzik", "sv": "Musik i spelet",
        "no": "Musikk i spillet", "da": "Musik i spillet",
        "ru": "Музыка в игре",
    },
    "opt_rumble": {
        "fr": "Vibrations", "en": "Rumble", "es": "Vibración", "de": "Vibration",
        "it": "Vibrazione", "pt": "Vibração", "nl": "Trilling", "pl": "Wibracje",
        "tr": "Titreşim", "sv": "Vibration", "no": "Vibrasjon", "da": "Vibration",
        "ru": "Вибрация",
    },
    "opt_display": {
        "fr": "Affichage", "en": "Display", "es": "Pantalla", "de": "Anzeige", "it": "Schermo",
        "pt": "Ecrã", "nl": "Weergave", "pl": "Wyświetlacz", "tr": "Görünüm", "sv": "Skärm",
        "no": "Skjerm", "da": "Skærm", "ru": "Экран",
    },

    "opt_vsync": {
        "fr": "VSync", "en": "VSync", "es": "VSync", "de": "VSync",
        "it": "VSync", "pt": "VSync", "nl": "VSync", "pl": "VSync",
        "tr": "VSync", "sv": "VSync", "no": "VSync", "da": "VSync", "ru": "VSync",
    },
    "vsync_on": {
        "fr": "Oui", "en": "On", "es": "Sí", "de": "Ein",
        "it": "Sì", "pt": "Ligado", "nl": "Aan", "pl": "Wł.",
        "tr": "Açık", "sv": "På", "no": "På", "da": "Til", "ru": "Вкл.",
    },
    "vsync_adaptive": {
        "fr": "Adaptatif", "en": "Adaptive", "es": "Adaptativo", "de": "Adaptiv",
        "it": "Adattivo", "pt": "Adaptativo", "nl": "Adaptief", "pl": "Adaptacyjny",
        "tr": "Uyarlanabilir", "sv": "Adaptiv", "no": "Adaptiv", "da": "Adaptiv",
        "ru": "Адаптив.",
    },
    "vsync_off": {
        "fr": "Non", "en": "Off", "es": "No", "de": "Aus",
        "it": "No", "pt": "Desligado", "nl": "Uit", "pl": "Wył.",
        "tr": "Kapalı", "sv": "Av", "no": "Av", "da": "Fra", "ru": "Выкл.",
    },
    "opt_hz": {
        "fr": "Fréquence", "en": "Refresh", "es": "Frecuencia", "de": "Frequenz",
        "it": "Frequenza", "pt": "Frequência", "nl": "Frequentie", "pl": "Odświeżanie",
        "tr": "Yenileme", "sv": "Uppdatering", "no": "Oppdatering", "da": "Opdatering",
        "ru": "Частота",
    },
    "opt_gpu": {
        "fr": "Rendu GPU", "en": "GPU render", "es": "Render GPU", "de": "GPU-Render",
        "it": "Render GPU", "pt": "Render GPU", "nl": "GPU-render", "pl": "Render GPU",
        "tr": "GPU çıktısı", "sv": "GPU-render", "no": "GPU-visning", "da": "GPU-render",
        "ru": "Рендер GPU",
    },
    "opt_bezel": {
        "fr": "Bezel", "en": "Bezel", "es": "Marco", "de": "Bezel",
        "it": "Cornice", "pt": "Moldura", "nl": "Bezel", "pl": "Ramka",
        "tr": "Çerçeve", "sv": "Ram", "no": "Ramme", "da": "Ramme", "ru": "Рамка",
    },
    "opt_bezel_motion": {
        "fr": "Mode des bezels",
        "en": "Bezel mode",
        "es": "Modo del marco",
        "de": "Rahmenmodus",
        "it": "Modalità cornici",
        "pt": "Modo da moldura",
        "nl": "Randmodus",
        "pl": "Tryb ramek",
        "tr": "Çerçeve modu",
        "sv": "Ramtyp",
        "no": "Rammemodus",
        "da": "Rammetilstand",
        "ru": "Режим рамок",
    },
    "bezel_static": {
        "fr": "Fixes",
        "en": "Static",
        "es": "Fijo",
        "de": "Statisch",
        "it": "Fisse",
        "pt": "Fixa",
        "nl": "Statisch",
        "pl": "Statyczne",
        "tr": "Sabit",
        "sv": "Statiska",
        "no": "Statiske",
        "da": "Statiske",
        "ru": "Статичные",
    },
    "bezel_animated": {
        "fr": "Animés",
        "en": "Animated",
        "es": "Animado",
        "de": "Animiert",
        "it": "Animate",
        "pt": "Animada",
        "nl": "Geanimeerd",
        "pl": "Animowane",
        "tr": "Hareketli",
        "sv": "Animerade",
        "no": "Animerte",
        "da": "Animerede",
        "ru": "Анимированные",
    },
    "opt_help_bezel_motion": {
        "fr": "Choisis des bordures fixes ou animées en plein écran. Le mode fixe coupe aussi les reflets lumineux.",
        "en": "Choose static or animated borders in fullscreen. Static mode also stops moving reflections.",
        "es": "Elige un marco fijo o animado a pantalla completa. El modo fijo también detiene los reflejos.",
        "de": "Wähle im Vollbild einen statischen oder animierten Rahmen. Statisch bleiben auch die Reflexe stehen.",
        "it": "Scegli cornici fisse o animate a schermo intero. Le cornici fisse fermano anche i riflessi.",
        "pt": "Escolhe uma moldura fixa ou animada em ecrã inteiro. O modo fixo também para os reflexos.",
        "nl": "Kies statische of bewegende randen op volledig scherm. Bij statische randen staan ook de reflecties stil.",
        "pl": "Wybierz statyczne lub animowane ramki na pełnym ekranie. Tryb statyczny zatrzymuje też odblaski.",
        "tr": "Tam ekranda sabit veya hareketli çerçeve seç. Sabit mod yansımaları da durdurur.",
        "sv": "Välj statiska eller animerade ramar i helskärm. Statiskt läge stoppar även reflexerna.",
        "no": "Velg statiske eller animerte rammer i fullskjerm. Statisk modus stopper også refleksene.",
        "da": "Vælg statiske eller animerede rammer i fuld skærm. Statisk tilstand stopper også reflekserne.",
        "ru": "Выбери статичные или анимированные рамки в полноэкранном режиме. В статичном режиме блики тоже неподвижны.",
    },
    "bezel_random": {
        "fr": "Aléatoire", "en": "Random", "es": "Aleatorio", "de": "Zufällig",
        "it": "Casuale", "pt": "Aleatório", "nl": "Willekeurig", "pl": "Losowo",
        "tr": "Rastgele", "sv": "Slumpmässig", "no": "Tilfeldig", "da": "Tilfældig", "ru": "Случайно",
    },
    "bezel_off": {
        "fr": "Désactivé", "en": "Off", "es": "Desactivado", "de": "Aus",
        "it": "Disattivo", "pt": "Desligado", "nl": "Uit", "pl": "Wył.",
        "tr": "Kapalı", "sv": "Av", "no": "Av", "da": "Fra", "ru": "Выкл.",
    },
    "bezel_phoenix": {
        "fr": "Phenix", "en": "Phoenix", "es": "Fénix", "de": "Phoenix",
        "it": "Fenice", "pt": "Fénix", "nl": "Phoenix", "pl": "Feniks",
        "tr": "Anka", "sv": "Fenix", "no": "Fenix", "da": "Fenix", "ru": "Феникс",
    },
    "bezel_tesla": {
        "fr": "Tesla", "en": "Tesla", "es": "Tesla", "de": "Tesla",
        "it": "Tesla", "pt": "Tesla", "nl": "Tesla", "pl": "Tesla",
        "tr": "Tesla", "sv": "Tesla", "no": "Tesla", "da": "Tesla", "ru": "Тесла",
    },
    "bezel_blue": {
        "fr": "Phenix bleu", "en": "Blue Phenix", "es": "Phenix azul", "de": "Blauer Phenix",
        "it": "Phenix blu", "pt": "Phenix azul", "nl": "Blauwe Phenix", "pl": "Niebieski Phenix",
        "tr": "Mavi Phenix", "sv": "Blå Phenix", "no": "Blå Phenix", "da": "Blå Phenix",
        "ru": "Синий Phenix",
    },
    "bezel_fire": {
        "fr": "Phenix flamme", "en": "Flame Phenix", "es": "Phenix llama", "de": "Flammen-Phenix",
        "it": "Phenix fiamma", "pt": "Phenix chama", "nl": "Vlam-Phenix", "pl": "Płomienny Phenix",
        "tr": "Alev Phenix", "sv": "Eld-Phenix", "no": "Flamme-Phenix", "da": "Flamme-Phenix",
        "ru": "Пламенный Phenix",
    },
    "opt_fps": {
        "fr": "Compteur FPS", "en": "FPS Counter", "es": "Contador FPS", "de": "FPS-Zähler",
        "it": "Contatore FPS", "pt": "Contador FPS", "nl": "FPS-teller", "pl": "Licznik FPS",
        "tr": "FPS Sayacı", "sv": "FPS-räknare", "no": "FPS-teller", "da": "FPS-tæller",
        "ru": "Счётчик FPS",
    },
    "opt_scanlines": {
        "fr": "Scanlines", "en": "Scanlines", "es": "Líneas de barrido", "de": "Scanlines",
        "it": "Scanline", "pt": "Scanlines", "nl": "Scanlines", "pl": "Linie skanowania",
        "tr": "Tarama çizgileri", "sv": "Scanlines", "no": "Scanlines", "da": "Scanlines",
        "ru": "Развёртка",
    },
    "opt_language": {
        "fr": "Langue", "en": "Language", "es": "Idioma", "de": "Sprache", "it": "Lingua",
        "pt": "Idioma", "nl": "Taal", "pl": "Język", "tr": "Dil", "sv": "Språk",
        "no": "Språk", "da": "Sprog", "ru": "Язык",
    },
    "opt_reset_hs": {
        "fr": "Effacer les high scores", "en": "Reset High Scores", "es": "Borrar récords",
        "de": "Highscores zurücksetzen", "it": "Azzera classifica", "pt": "Repor recordes",
        "nl": "Highscores resetten", "pl": "Reset rekordów", "tr": "Skorları sıfırla",
        "sv": "Återställ topplista", "no": "Nullstill toppliste", "da": "Nulstil high scores",
        "ru": "Сброс рекордов",
    },

    "opt_help_control": {
        "fr": "Auto : le dernier périphérique utilisé (clavier ou manette) pilote le vaisseau. Tu peux aussi imposer le clavier ou la manette.",
        "en": "Auto: the last device you used (keyboard or gamepad) flies the ship. You can also lock it to the keyboard or the gamepad.",
        "es": "Auto: el último dispositivo que uses (teclado o mando) pilota la nave. También puedes fijar el teclado o el mando.",
        "de": "Auto: das zuletzt benutzte Gerät (Tastatur oder Gamepad) steuert das Schiff. Du kannst auch Tastatur oder Gamepad fest wählen.",
        "it": "Auto: l'ultimo dispositivo usato (tastiera o controller) pilota la nave. Puoi anche bloccare tastiera o controller.",
        "pt": "Auto: o último dispositivo usado (teclado ou comando) pilota a nave. Também podes fixar o teclado ou o comando.",
        "nl": "Auto: het laatst gebruikte apparaat (toetsenbord of controller) bestuurt het schip. Je kunt ook het toetsenbord of de controller vastzetten.",
        "pl": "Auto: ostatnio użyte urządzenie (klawiatura lub pad) steruje statkiem. Możesz też na stałe wybrać klawiaturę lub pad.",
        "tr": "Otomatik: en son kullanılan aygıt (klavye veya kol) gemiyi uçurur. İstersen klavyeyi veya kolu sabitleyebilirsin.",
        "sv": "Auto: den senast använda enheten (tangentbord eller handkontroll) styr skeppet. Du kan också låsa tangentbordet eller handkontrollen.",
        "no": "Auto: den sist brukte enheten (tastatur eller kontroller) styrer skipet. Du kan også låse tastaturet eller kontrolleren.",
        "da": "Auto: den sidst brugte enhed (tastatur eller controller) styrer skibet. Du kan også låse tastaturet eller controlleren.",
        "ru": "Авто: последнее использованное устройство (клавиатура или геймпад) управляет кораблём. Можно также закрепить клавиатуру или геймпад.",
    },
    "opt_help_autofire": {
        "fr": "Oui : maintenir le tir suffit. Non : un appui = un tir (quand le précédent a disparu).",
        "en": "On: hold fire to shoot again. Off: one press per shot (when the last one is gone).",
        "es": "Sí: basta con mantener el disparo. No: una pulsación por disparo (cuando el anterior ha desaparecido).",
        "de": "Ein: Feuer gedrückt halten genügt. Aus: ein Druck pro Schuss (wenn der vorige verschwunden ist).",
        "it": "Sì: basta tenere premuto il fuoco. No: una pressione = un colpo (quando il precedente è sparito).",
        "pt": "Sim: basta manter o tiro. Não: um toque = um tiro (quando o anterior desapareceu).",
        "nl": "Aan: vuurknop ingedrukt houden volstaat. Uit: één druk per schot (als het vorige weg is).",
        "pl": "Tak: wystarczy trzymać strzał. Nie: jedno naciśnięcie = jeden strzał (gdy poprzedni zniknie).",
        "tr": "Açık: ateşi basılı tutmak yeter. Kapalı: her basış bir atış (önceki kaybolunca).",
        "sv": "På: håll inne eldknappen. Av: ett tryck per skott (när det förra har försvunnit).",
        "no": "På: hold inne skyteknappen. Av: ett trykk per skudd (når det forrige er borte).",
        "da": "Til: hold skydeknappen inde. Fra: ét tryk pr. skud (når det forrige er væk).",
        "ru": "Вкл: достаточно держать огонь. Выкл: одно нажатие — один выстрел (когда предыдущий исчез).",
    },
    "opt_help_sfx": {
        "fr": "Volume des tirs, explosions, bords électriques et bonus.",
        "en": "Volume of shots, explosions, edge sparks and bonuses.",
        "es": "Volumen de disparos, explosiones, chispas de los bordes y bonus.",
        "de": "Lautstärke von Schüssen, Explosionen, Randfunken und Boni.",
        "it": "Volume di colpi, esplosioni, scintille dei bordi e bonus.",
        "pt": "Volume dos tiros, explosões, faíscas das bordas e bónus.",
        "nl": "Volume van schoten, explosies, randvonken en bonussen.",
        "pl": "Głośność strzałów, wybuchów, iskier na krawędziach i bonusów.",
        "tr": "Atış, patlama, kenar kıvılcımları ve bonus sesi.",
        "sv": "Volym för skott, explosioner, kantgnistor och bonusar.",
        "no": "Volum for skudd, eksplosjoner, kantgnister og bonuser.",
        "da": "Lydstyrke for skud, eksplosioner, kantgnister og bonusser.",
        "ru": "Громкость выстрелов, взрывов, искр по краям и бонусов.",
    },
    "opt_help_music": {
        "fr": "Volume des thèmes (menus, game over, crédits).",
        "en": "Volume of the themes (menus, game over, credits).",
        "es": "Volumen de la música (menús, game over, créditos).",
        "de": "Lautstärke der Themen (Menüs, Game Over, Credits).",
        "it": "Volume dei temi (menu, game over, crediti).",
        "pt": "Volume dos temas (menus, game over, créditos).",
        "nl": "Muziekvolume (menu's, game over, credits).",
        "pl": "Głośność motywów (menu, game over, napisy).",
        "tr": "Temaların sesi (menüler, game over, jenerik).",
        "sv": "Volym för temana (menyer, game over, eftertext).",
        "no": "Volum for temaene (menyer, game over, rulletekst).",
        "da": "Lydstyrke for temaerne (menuer, game over, rulletekster).",
        "ru": "Громкость тем (меню, game over, титры).",
    },
    "opt_help_audio_mix": {
        "fr": "En partie : bruitages seuls (défaut), bruitages + thème, musique seule, ou silence. Non sauvegardé.",
        "en": "In play: SFX only (default), SFX + theme, music only, or mute. Not saved.",
        "es": "En partida: solo efectos (por defecto), efectos + tema, solo música o silencio. No se guarda.",
        "de": "Im Spiel: nur Effekte (Standard), Effekte + Thema, nur Musik oder stumm. Wird nicht gespeichert.",
        "it": "In partita: solo effetti (predefinito), effetti + tema, solo musica o silenzio. Non salvato.",
        "pt": "Em jogo: só efeitos (padrão), efeitos + tema, só música ou silêncio. Não é guardado.",
        "nl": "In het spel: alleen effecten (standaard), effecten + thema, alleen muziek of stil. Niet opgeslagen.",
        "pl": "W grze: tylko efekty (domyślnie), efekty + motyw, tylko muzyka lub cisza. Nie jest zapisywane.",
        "tr": "Oyunda: sadece efektler (varsayılan), efektler + tema, sadece müzik veya sessiz. Kaydedilmez.",
        "sv": "I spelet: bara effekter (standard), effekter + tema, bara musik eller tyst. Sparas inte.",
        "no": "I spillet: bare effekter (standard), effekter + tema, bare musikk eller stille. Lagres ikke.",
        "da": "I spillet: kun effekter (standard), effekter + tema, kun musik eller lydløs. Gemmes ikke.",
        "ru": "В игре: только эффекты (по умолчанию), эффекты + тема, только музыка или тишина. Не сохраняется.",
    },
    "opt_help_ingame_music": {
        "fr": "Thème pendant une partie. Aucune par défaut, une piste du jukebox (dont les chansons de Lyra Voss) ou l'un de tes fichiers mp3, wav, ogg... posés dans le dossier « musique_perso » du jeu. Sauvegardé.",
        "en": "Theme during a run. None by default, a jukebox track (Lyra Voss's songs included) or one of your own mp3, wav, ogg... files put in the game's \"musique_perso\" folder. Saved.",
        "es": "Tema durante la partida. Ninguna por defecto, una pista del jukebox (incluidas las canciones de Lyra Voss) o uno de tus archivos mp3, wav, ogg... en la carpeta «musique_perso» del juego. Se guarda.",
        "de": "Thema während einer Runde. Standardmäßig keins, ein Jukebox-Titel (auch die Lieder von Lyra Voss) oder eine deiner mp3-, wav-, ogg-... Dateien im Ordner „musique_perso“ des Spiels. Wird gespeichert.",
        "it": "Tema durante la partita. Nessuno di default, una traccia del jukebox (comprese le canzoni di Lyra Voss) o uno dei tuoi file mp3, wav, ogg... nella cartella «musique_perso» del gioco. Salvato.",
        "pt": "Tema durante a partida. Nenhum por padrão, uma faixa do jukebox (incluindo as canções de Lyra Voss) ou um dos teus ficheiros mp3, wav, ogg... na pasta «musique_perso» do jogo. É guardado.",
        "nl": "Thema tijdens een run. Standaard geen, een jukebox-track (ook de liedjes van Lyra Voss) of een van je eigen mp3-, wav-, ogg-... bestanden in de map „musique_perso” van het spel. Wordt opgeslagen.",
        "pl": "Motyw w trakcie gry. Domyślnie brak, utwór z jukeboxa (także piosenki Lyry Voss) albo jeden z twoich plików mp3, wav, ogg... w folderze „musique_perso” gry. Zapisywane.",
        "tr": "Oyun sırasında tema. Varsayılan olarak yok; jukebox'taki bir parça (Lyra Voss şarkıları dahil) ya da oyunun «musique_perso» klasörüne koyduğun mp3, wav, ogg... dosyalarından biri. Kaydedilir.",
        "sv": "Tema under en runda. Ingen som standard, ett spår från jukeboxen (även Lyra Voss låtar) eller en av dina egna mp3-, wav-, ogg-filer i spelets mapp «musique_perso». Sparas.",
        "no": "Tema under en runde. Ingen som standard, et spor fra jukeboksen (også Lyra Voss' sanger) eller en av dine egne mp3-, wav-, ogg-filer i spillets mappe «musique_perso». Lagres.",
        "da": "Tema under en runde. Ingen som standard, et spor fra jukeboxen (også Lyra Voss' sange) eller en af dine egne mp3-, wav-, ogg-filer i spillets mappe «musique_perso». Gemmes.",
        "ru": "Тема во время партии. По умолчанию нет, трек из jukebox (включая песни Lyra Voss) или один из твоих файлов mp3, wav, ogg... в папке «musique_perso» игры. Сохраняется.",
    },
    "opt_help_rumble": {
        "fr": "Intensité de la vibration manette. 0 = off, 3 = normal, 5 = max.",
        "en": "Gamepad rumble strength. 0 = off, 3 = normal, 5 = max.",
        "es": "Intensidad de la vibración del mando. 0 = apagado, 3 = normal, 5 = máx.",
        "de": "Vibrationsstärke des Gamepads. 0 = aus, 3 = normal, 5 = max.",
        "it": "Intensità della vibrazione del controller. 0 = off, 3 = normale, 5 = max.",
        "pt": "Intensidade da vibração do comando. 0 = off, 3 = normal, 5 = máx.",
        "nl": "Trilsterkte. 0 = uit, 3 = normaal, 5 = max.",
        "pl": "Siła wibracji pada. 0 = wył., 3 = normalna, 5 = maks.",
        "tr": "Oyun kolu titreşim gücü. 0 = kapalı, 3 = normal, 5 = maks.",
        "sv": "Handkontrollens vibrationsstyrka. 0 = av, 3 = normal, 5 = max.",
        "no": "Kontrollerens vibrasjonsstyrke. 0 = av, 3 = normal, 5 = maks.",
        "da": "Controllerens vibrationsstyrke. 0 = fra, 3 = normal, 5 = maks.",
        "ru": "Сила вибрации геймпада. 0 = выкл, 3 = норма, 5 = макс.",
    },
    "opt_help_display": {
        "fr": "Fenêtre, plein écran ou fenêtre sans bord. Les bezels ne s'affichent qu'en plein écran.",
        "en": "Window, fullscreen or borderless. Bezels only show in fullscreen.",
        "es": "Ventana, pantalla completa o sin bordes. Los marcos solo se ven en pantalla completa.",
        "de": "Fenster, Vollbild oder rahmenlos. Bezels nur im Vollbild.",
        "it": "Finestra, schermo intero o senza bordi. Le cornici solo a schermo intero.",
        "pt": "Janela, ecrã inteiro ou sem bordas. As molduras só aparecem em ecrã inteiro.",
        "nl": "Venster, volledig scherm of randloos. Bezels alleen in volledig scherm.",
        "pl": "Okno, pełny ekran lub bez ramki. Ramki tylko na pełnym ekranie.",
        "tr": "Pencere, tam ekran veya kenarlıksız. Çerçeveler sadece tam ekranda.",
        "sv": "Fönster, helskärm eller ramlöst. Bezels visas bara i helskärm.",
        "no": "Vindu, fullskjerm eller kantløs. Rammer vises bare i fullskjerm.",
        "da": "Vindue, fuld skærm eller kantløs. Rammer vises kun i fuld skærm.",
        "ru": "Окно, полный экран или без рамки. Рамки (bezel) только в полном экране.",
    },
    "opt_help_bezel": {
        "fr": "En plein écran au-delà du 16:9, le mode Aléatoire choisit un thème différent à chaque partie.",
        "en": "In fullscreen wider than 16:9, Random picks a different theme for each game.",
        "es": "En pantalla completa más ancha que 16:9, Aleatorio cambia el tema en cada partida.",
        "de": "Im Vollbild breiter als 16:9 wählt Zufällig für jedes Spiel ein anderes Motiv.",
        "it": "A schermo intero oltre i 16:9, Casuale cambia tema a ogni partita.",
        "pt": "Em ecrã inteiro acima de 16:9, Aleatório muda o tema a cada partida.",
        "nl": "Op volledig scherm breder dan 16:9 kiest Willekeurig elk spel een ander thema.",
        "pl": "Na pełnym ekranie szerszym niż 16:9 tryb losowy zmienia motyw co grę.",
        "tr": "16:9’dan geniş tam ekranda Rastgele her oyunda farklı bir tema seçer.",
        "sv": "I helskärm bredare än 16:9 väljer Slumpmässig ett nytt tema för varje spel.",
        "no": "I fullskjerm bredere enn 16:9 velger Tilfeldig et nytt tema for hvert spill.",
        "da": "I fuld skærm bredere end 16:9 vælger Tilfældig et nyt tema for hvert spil.",
        "ru": "На полном экране шире 16:9 случайный режим меняет тему в каждой новой игре.",
    },
    "opt_help_fps": {
        "fr": "Affiche le compteur FPS en haut à droite.",
        "en": "Show the FPS counter in the top-right corner.",
        "es": "Muestra el contador FPS arriba a la derecha.",
        "de": "FPS-Zähler oben rechts anzeigen.",
        "it": "Mostra il contatore FPS in alto a destra.",
        "pt": "Mostra o contador FPS no canto superior direito.",
        "nl": "Toon de FPS-teller rechtsboven.",
        "pl": "Pokazuje licznik FPS w prawym górnym rogu.",
        "tr": "FPS sayacını sağ üst köşede gösterir.",
        "sv": "Visa FPS-räknaren uppe till höger.",
        "no": "Vis FPS-teller oppe til høyre.",
        "da": "Vis FPS-tæller øverst til højre.",
        "ru": "Показывает счётчик FPS в правом верхнем углу.",
    },
    "opt_help_scanlines": {
        "fr": "Scanlines CRT. 0 = off, 1 léger, 2 moyen, 3 fort.",
        "en": "CRT scanlines. 0 = off, 1 light, 2 medium, 3 heavy.",
        "es": "Scanlines CRT. 0 = no, 1 suave, 2 medio, 3 fuerte.",
        "de": "CRT-Scanlines. 0 = aus, 1 leicht, 2 mittel, 3 stark.",
        "it": "Scanline CRT. 0 = off, 1 leggere, 2 medie, 3 forti.",
        "pt": "Scanlines CRT. 0 = off, 1 leve, 2 médio, 3 forte.",
        "nl": "CRT-scanlines. 0 = uit, 1 licht, 2 midden, 3 zwaar.",
        "pl": "Scanlines CRT. 0 = off, 1 lekkie, 2 średnie, 3 mocne.",
        "tr": "CRT tarama çizgileri. 0 = kapalı, 1 hafif, 2 orta, 3 yoğun.",
        "sv": "CRT-scanlines. 0 = av, 1 lätt, 2 medel, 3 stark.",
        "no": "CRT-scanlines. 0 = av, 1 lett, 2 middels, 3 sterk.",
        "da": "CRT-scanlines. 0 = fra, 1 let, 2 middel, 3 stærk.",
        "ru": "Линии развёртки CRT. 0 = выкл, 1 слабо, 2 средне, 3 сильно.",
    },
    "opt_help_gpu": {
        "fr": "Laisse la carte graphique agrandir l'image. C'est plus fluide. Désactive si un écran se comporte mal.",
        "en": "Lets the graphics card scale the picture. Smoother. Turn off if a display misbehaves.",
        "es": "Deja que la tarjeta gráfica escale la imagen. Más fluido. Desactívalo si una pantalla da problemas.",
        "de": "Die Grafikkarte skaliert das Bild. Flüssiger. Ausschalten, wenn ein Bildschirm Probleme macht.",
        "it": "La scheda video ingrandisce l'immagine. Più fluido. Disattivalo se uno schermo dà problemi.",
        "pt": "A placa gráfica ajusta o tamanho da imagem. Mais fluido. Desliga se um ecrã se portar mal.",
        "nl": "De videokaart schaalt het beeld. Vloeiender. Zet uit als een scherm problemen geeft.",
        "pl": "Karta graficzna skaluje obraz. Płynniej. Wyłącz, jeśli ekran sprawia problemy.",
        "tr": "Görüntüyü ekran kartı ölçekler. Daha akıcı. Bir ekran sorun çıkarırsa kapat.",
        "sv": "Grafikkortet skalar bilden. Mjukare. Stäng av om en skärm krånglar.",
        "no": "Skjermkortet skalerer bildet. Mykere. Slå av hvis en skjerm krangler.",
        "da": "Grafikkortet skalerer billedet. Blødere. Slå fra, hvis en skærm driller.",
        "ru": "Видеокарта масштабирует изображение. Плавнее. Выключи, если экран глючит.",
    },
    "opt_help_vsync": {
        "fr": "Oui = synchro stricte. Adaptatif = FreeSync / G-Sync. Non = cap logiciel seul.",
        "en": "On = hard sync. Adaptive = FreeSync / G-Sync. Off = software cap only.",
        "es": "Sí = sincronización estricta. Adaptativo = FreeSync / G-Sync. No = solo límite por software.",
        "de": "Ein = harter Sync. Adaptiv = FreeSync / G-Sync. Aus = nur Software-Limit.",
        "it": "Sì = sincronia rigida. Adattivo = FreeSync / G-Sync. No = solo limite software.",
        "pt": "Sim = sincronização estrita. Adaptativo = FreeSync / G-Sync. Não = só limite por software.",
        "nl": "Aan = strikte sync. Adaptief = FreeSync / G-Sync. Uit = alleen softwarelimiet.",
        "pl": "Tak = ścisła synchronizacja. Adaptacyjny = FreeSync / G-Sync. Nie = tylko limit programowy.",
        "tr": "Açık = katı senkron. Uyarlanabilir = FreeSync / G-Sync. Kapalı = sadece yazılım sınırı.",
        "sv": "På = strikt synk. Adaptiv = FreeSync / G-Sync. Av = bara mjukvarutak.",
        "no": "På = streng synk. Adaptiv = FreeSync / G-Sync. Av = bare programvaretak.",
        "da": "Til = streng synk. Adaptiv = FreeSync / G-Sync. Fra = kun softwareloft.",
        "ru": "Вкл = строгая синхронизация. Адаптив = FreeSync / G-Sync. Выкл = только программный лимит.",
    },
    "opt_help_hz": {
        "fr": "Plafond d'images par seconde : 60, 75, 120 ou 144. Le jeu reste à la même vitesse.",
        "en": "Frame cap: 60, 75, 120 or 144. Game speed stays the same.",
        "es": "Tope de FPS: 60, 75, 120 o 144. La velocidad del juego no cambia.",
        "de": "FPS-Limit: 60, 75, 120 oder 144. Die Spielgeschwindigkeit bleibt gleich.",
        "it": "Limite FPS: 60, 75, 120 o 144. La velocità di gioco non cambia.",
        "pt": "Teto de FPS: 60, 75, 120 ou 144. A velocidade do jogo não muda.",
        "nl": "FPS-limiet: 60, 75, 120 of 144. Spelsnelheid blijft gelijk.",
        "pl": "Limit FPS: 60, 75, 120 lub 144. Prędkość gry bez zmian.",
        "tr": "FPS sınırı: 60, 75, 120 veya 144. Oyun hızı aynı kalır.",
        "sv": "FPS-tak: 60, 75, 120 eller 144. Spelhastigheten är densamma.",
        "no": "FPS-tak: 60, 75, 120 eller 144. Spillfarten er den samme.",
        "da": "FPS-loft: 60, 75, 120 eller 144. Spilhastigheden er den samme.",
        "ru": "Лимит FPS: 60, 75, 120 или 144. Скорость игры не меняется.",
    },
    "opt_help_language": {
        "fr": "Langue des menus, de l'aide et des crédits.",
        "en": "Language for menus, help and credits.",
        "es": "Idioma de menús, ayuda y créditos.",
        "de": "Sprache für Menüs, Hilfe und Credits.",
        "it": "Lingua di menu, guida e crediti.",
        "pt": "Idioma dos menus, ajuda e créditos.",
        "nl": "Taal voor menu's, help en credits.",
        "pl": "Język menu, pomocy i napisów.",
        "tr": "Menü, yardım ve jenerik dili.",
        "sv": "Språk för menyer, hjälp och eftertext.",
        "no": "Språk for menyer, hjelp og rulletekst.",
        "da": "Sprog for menuer, hjælp og rulletekster.",
        "ru": "Язык меню, справки и титров.",
    },
    "opt_help_reset_hs": {
        "fr": "Efface les 15 meilleurs scores, après confirmation.",
        "en": "Erase the top 15 scores, after a confirmation.",
        "es": "Borra los 15 mejores récords, tras confirmar.",
        "de": "Löscht die 15 besten Scores nach einer Bestätigung.",
        "it": "Cancella i 15 migliori punteggi, dopo una conferma.",
        "pt": "Apaga os 15 melhores recordes, após confirmação.",
        "nl": "Wist de 15 beste scores, na bevestiging.",
        "pl": "Kasuje 15 najlepszych wyników po potwierdzeniu.",
        "tr": "Onaydan sonra en iyi 15 skoru siler.",
        "sv": "Raderar de 15 bästa poängen efter bekräftelse.",
        "no": "Sletter de 15 beste poengsummene etter bekreftelse.",
        "da": "Sletter de 15 bedste scores efter bekræftelse.",
        "ru": "Стирает 15 лучших результатов после подтверждения.",
    },
    "opt_help_back": {
        "fr": "Revient au menu précédent. Bouton B / Échap aussi.",
        "en": "Return to the previous menu. B / Esc work too.",
        "es": "Vuelve al menú anterior. B / Esc también.",
        "de": "Zurück zum vorherigen Menü. Auch B / Esc.",
        "it": "Torna al menu precedente. Anche B / Esc.",
        "pt": "Volta ao menu anterior. B / Esc também.",
        "nl": "Terug naar vorig menu. Ook B / Esc.",
        "pl": "Powrót do poprzedniego menu. Także B / Esc.",
        "tr": "Önceki menüye döner. B / Esc de çalışır.",
        "sv": "Tillbaka till förra menyn. Även B / Esc.",
        "no": "Tilbake til forrige meny. Også B / Esc.",
        "da": "Tilbage til forrige menu. Også B / Esc.",
        "ru": "Назад в предыдущее меню. Также B / Esc.",
    },
    "opt_back": {
        "fr": "Retour", "en": "Back", "es": "Volver", "de": "Zurück", "it": "Indietro",
        "pt": "Voltar", "nl": "Terug", "pl": "Wstecz", "tr": "Geri", "sv": "Tillbaka",
        "no": "Tilbake", "da": "Tilbage", "ru": "Назад",
    },
    "ctrl_pad": {
        "fr": "Manette", "en": "Gamepad", "es": "Mando", "de": "Gamepad", "it": "Controller",
        "pt": "Comando", "nl": "Controller", "pl": "Pad", "tr": "Kol", "sv": "Handkontroll",
        "no": "Kontroller", "da": "Controller", "ru": "Геймпад",
    },
    "ctrl_auto": {
        "fr": "Auto", "en": "Auto", "es": "Auto", "de": "Auto", "it": "Auto",
        "pt": "Auto", "nl": "Auto", "pl": "Auto", "tr": "Otomatik", "sv": "Auto",
        "no": "Auto", "da": "Auto", "ru": "Авто",
    },
    "ctrl_pad_n": {
        "fr": "Manette {n}",
        "en": "Gamepad {n}",
        "es": "Mando {n}",
        "de": "Gamepad {n}",
        "it": "Controller {n}",
        "pt": "Comando {n}",
        "nl": "Controller {n}",
        "pl": "Pad {n}",
        "tr": "Kol {n}",
        "sv": "Handkontroll {n}",
        "no": "Kontroller {n}",
        "da": "Controller {n}",
        "ru": "Геймпад {n}",
    },
    "ctrl_kb_arrows": {
        "fr": "Flèches",
        "en": "Arrows",
        "es": "Flechas",
        "de": "Pfeile",
        "it": "Frecce",
        "pt": "Setas",
        "nl": "Pijlen",
        "pl": "Strzałki",
        "tr": "Oklar",
        "sv": "Pilar",
        "no": "Piltaster",
        "da": "Piletaster",
        "ru": "Стрелки",
    },
    "ctrl_kb_left": {
        "fr": "Touches ZQSD/WASD",
        "en": "Keys ZQSD/WASD",
        "es": "Teclas ZQSD/WASD",
        "de": "Tasten ZQSD/WASD",
        "it": "Tasti ZQSD/WASD",
        "pt": "Teclas ZQSD/WASD",
        "nl": "Toetsen ZQSD/WASD",
        "pl": "Klawisze ZQSD/WASD",
        "tr": "Tuşlar ZQSD/WASD",
        "sv": "Tangenter ZQSD/WASD",
        "no": "Taster ZQSD/WASD",
        "da": "Taster ZQSD/WASD",
        "ru": "Клавиши ZQSD/WASD",
    },
    "opt_coop_p1": {
        "fr": "Coop 1",
        "en": "Co-op 1",
        "es": "Coop 1",
        "de": "Koop 1",
        "it": "Coop 1",
        "pt": "Coop 1",
        "nl": "Coop 1",
        "pl": "Co-op 1",
        "tr": "Ortak 1",
        "sv": "Co-op 1",
        "no": "Co-op 1",
        "da": "Co-op 1",
        "ru": "Кооп. 1",
    },
    "opt_coop_p2": {
        "fr": "Coop 2",
        "en": "Co-op 2",
        "es": "Coop 2",
        "de": "Koop 2",
        "it": "Coop 2",
        "pt": "Coop 2",
        "nl": "Coop 2",
        "pl": "Co-op 2",
        "tr": "Ortak 2",
        "sv": "Co-op 2",
        "no": "Co-op 2",
        "da": "Co-op 2",
        "ru": "Кооп. 2",
    },
    "opt_help_coop_p1": {
        "fr": "Coop : le contrôle de ce joueur. Auto : les manettes dans l'ordre de branchement, puis le clavier. S'applique à la prochaine partie.",
        "en": "Co-op: this player's control. Auto: the pads in the order they were plugged in, then the keyboard. Applies to the next game.",
        "es": "Cooperativo: el control de este jugador. Auto: los mandos en el orden de conexión y luego el teclado. Se aplica en la próxima partida.",
        "de": "Koop: die Steuerung dieses Spielers. Auto: Gamepads in der Reihenfolge des Anschlusses, danach die Tastatur. Gilt für das nächste Spiel.",
        "it": "Coop: il comando di questo giocatore. Auto: i controller nell'ordine di collegamento, poi la tastiera. Vale dalla prossima partita.",
        "pt": "Coop: o controlo deste jogador. Auto: os comandos pela ordem de ligação e depois o teclado. Aplica-se ao próximo jogo.",
        "nl": "Coop: de besturing van deze speler. Auto: controllers in de volgorde van aansluiten, daarna het toetsenbord. Geldt voor het volgende spel.",
        "pl": "Co-op: sterowanie tego gracza. Auto: pady w kolejności podłączenia, potem klawiatura. Działa od następnej gry.",
        "tr": "Ortak oyun: bu oyuncunun kontrolü. Otomatik: kollar takılma sırasına göre, sonra klavye. Sonraki oyunda geçerli olur.",
        "sv": "Co-op: den här spelarens kontroll. Auto: handkontroller i den ordning de anslöts, sedan tangentbordet. Gäller nästa spel.",
        "no": "Co-op: kontrollen til denne spilleren. Auto: kontrollere i den rekkefølgen de ble koblet til, deretter tastaturet. Gjelder neste spill.",
        "da": "Co-op: denne spillers styring. Auto: controllere i den rækkefølge de blev tilsluttet, derefter tastaturet. Gælder næste spil.",
        "ru": "Кооператив: управление этого игрока. Авто: геймпады в порядке подключения, затем клавиатура. Действует со следующей игры.",
    },
    "opt_help_coop_p2": {
        "fr": "Coop : le contrôle de ce joueur. Auto : les manettes dans l'ordre de branchement, puis le clavier. S'applique à la prochaine partie.",
        "en": "Co-op: this player's control. Auto: the pads in the order they were plugged in, then the keyboard. Applies to the next game.",
        "es": "Cooperativo: el control de este jugador. Auto: los mandos en el orden de conexión y luego el teclado. Se aplica en la próxima partida.",
        "de": "Koop: die Steuerung dieses Spielers. Auto: Gamepads in der Reihenfolge des Anschlusses, danach die Tastatur. Gilt für das nächste Spiel.",
        "it": "Coop: il comando di questo giocatore. Auto: i controller nell'ordine di collegamento, poi la tastiera. Vale dalla prossima partita.",
        "pt": "Coop: o controlo deste jogador. Auto: os comandos pela ordem de ligação e depois o teclado. Aplica-se ao próximo jogo.",
        "nl": "Coop: de besturing van deze speler. Auto: controllers in de volgorde van aansluiten, daarna het toetsenbord. Geldt voor het volgende spel.",
        "pl": "Co-op: sterowanie tego gracza. Auto: pady w kolejności podłączenia, potem klawiatura. Działa od następnej gry.",
        "tr": "Ortak oyun: bu oyuncunun kontrolü. Otomatik: kollar takılma sırasına göre, sonra klavye. Sonraki oyunda geçerli olur.",
        "sv": "Co-op: den här spelarens kontroll. Auto: handkontroller i den ordning de anslöts, sedan tangentbordet. Gäller nästa spel.",
        "no": "Co-op: kontrollen til denne spilleren. Auto: kontrollere i den rekkefølgen de ble koblet til, deretter tastaturet. Gjelder neste spill.",
        "da": "Co-op: denne spillers styring. Auto: controllere i den rækkefølge de blev tilsluttet, derefter tastaturet. Gælder næste spil.",
        "ru": "Кооператив: управление этого игрока. Авто: геймпады в порядке подключения, затем клавиатура. Действует со следующей игры.",
    },
    "ctrl_kb": {
        "fr": "Clavier", "en": "Keyboard", "es": "Teclado", "de": "Tastatur", "it": "Tastiera",
        "pt": "Teclado", "nl": "Toetsenbord", "pl": "Klawiatura", "tr": "Klavye", "sv": "Tangentbord",
        "no": "Tastatur", "da": "Tastatur", "ru": "Клавиатура",
    },
    "disp_window": {
        "fr": "Fenêtre", "en": "Window", "es": "Ventana", "de": "Fenster", "it": "Finestra",
        "pt": "Janela", "nl": "Venster", "pl": "Okno", "tr": "Pencere", "sv": "Fönster",
        "no": "Vindu", "da": "Vindue", "ru": "Окно",
    },
    "disp_fullscreen": {
        "fr": "Plein écran", "en": "Fullscreen", "es": "Pantalla completa", "de": "Vollbild",
        "it": "Schermo intero", "pt": "Ecrã inteiro", "nl": "Volledig scherm", "pl": "Pełny ekran",
        "tr": "Tam ekran", "sv": "Helskärm", "no": "Fullskjerm", "da": "Fuld skærm",
        "ru": "Полный экран",
    },
    "disp_borderless": {
        "fr": "Fenêtre sans bord", "en": "Borderless", "es": "Sin bordes", "de": "Rahmenlos",
        "it": "Senza bordi", "pt": "Sem bordas", "nl": "Randloos", "pl": "Bez ramek",
        "tr": "Kenarlıksız", "sv": "Ramlös", "no": "Kantløs", "da": "Kantløs",
        "ru": "Без рамки",
    },
    "yes": {
        "fr": "Oui", "en": "Yes", "es": "Sí", "de": "Ja", "it": "Sì", "pt": "Sim",
        "nl": "Ja", "pl": "Tak", "tr": "Evet", "sv": "Ja", "no": "Ja", "da": "Ja", "ru": "Да",
    },
    "no": {
        "fr": "Non", "en": "No", "es": "No", "de": "Nein", "it": "No", "pt": "Não",
        "nl": "Nee", "pl": "Nie", "tr": "Hayır", "sv": "Nej", "no": "Nei", "da": "Nej", "ru": "Нет",
    },
    "reset_hs_title": {
        "fr": "EFFACER LES HIGH SCORES ?", "en": "RESET HIGH SCORES ?", "es": "¿BORRAR LOS RÉCORDS?",
        "de": "HIGHSCORES ZURÜCKSETZEN?", "it": "AZZERARE LA CLASSIFICA?", "pt": "REPOR OS RECORDES?",
        "nl": "HIGHSCORES RESETTEN?", "pl": "ZRESETOWAĆ REKORDY?", "tr": "SKORLAR SIFIRLANSIN MI?",
        "sv": "ÅTERSTÄLL TOPPLISTAN?", "no": "NULLSTILLE TOPPLISTEN?", "da": "NULSTIL HIGH SCORES?",
        "ru": "СБРОСИТЬ РЕКОРДЫ?",
    },
    "reset_hs_warn": {
        "fr": "Les scores reviendront aux valeurs par défaut.",
        "en": "Scores will return to default values.",
        "es": "Los récords volverán a los valores por defecto.",
        "de": "Die Scores werden auf Standardwerte zurückgesetzt.",
        "it": "I punteggi torneranno ai valori predefiniti.",
        "pt": "Os recordes voltarão aos valores padrão.",
        "nl": "Scores keren terug naar standaardwaarden.",
        "pl": "Wyniki wrócą do wartości domyślnych.",
        "tr": "Skorlar varsayılan değerlere dönecek.",
        "sv": "Poängen återgår till standardvärden.",
        "no": "Poengsummene går tilbake til standard.",
        "da": "Scorene vender tilbage til standard.",
        "ru": "Очки вернутся к значениям по умолчанию.",
    },
    # Pause / quit

    "pad_unplugged": {
        "fr": "Manette débranchée — pause",
        "en": "Controller unplugged — paused",
        "es": "Mando desconectado — pausa",
        "de": "Controller getrennt — Pause",
        "it": "Controller scollegato — pausa",
        "pt": "Comando desligado — pausa",
        "nl": "Controller los — pauze",
        "pl": "Pad odłączony — pauza",
        "tr": "Kol çıkarıldı — duraklatıldı",
        "sv": "Handkontroll urkopplad — paus",
        "no": "Kontroller koblet fra — pause",
        "da": "Controller fjernet — pause",
        "ru": "Геймпад отключён — пауза",
    },
    "pad_unplugged_n": {
        "fr": "Manette du joueur {n} débranchée — pause",
        "en": "Player {n} controller unplugged — paused",
        "es": "Mando del jugador {n} desconectado — pausa",
        "de": "Controller von Spieler {n} getrennt — Pause",
        "it": "Controller del giocatore {n} scollegato — pausa",
        "pt": "Comando do jogador {n} desligado — pausa",
        "nl": "Controller van speler {n} los — pauze",
        "pl": "Pad gracza {n} odłączony — pauza",
        "tr": "{n}. oyuncunun kolu çıkarıldı — duraklatıldı",
        "sv": "Spelare {n}s handkontroll urkopplad — paus",
        "no": "Spiller {n} sin kontroller koblet fra — pause",
        "da": "Spiller {n}s controller fjernet — pause",
        "ru": "Геймпад игрока {n} отключён — пауза",
    },

    "opt_keybinds": {
        "fr": "Touches et boutons",
        "en": "Keys and buttons",
        "es": "Teclas y botones",
        "de": "Tasten und Knöpfe",
        "it": "Tasti e pulsanti",
        "pt": "Teclas e botões",
        "nl": "Toetsen en knoppen",
        "pl": "Klawisze i przyciski",
        "tr": "Tuşlar ve düğmeler",
        "sv": "Tangenter och knappar",
        "no": "Taster og knapper",
        "da": "Taster og knapper",
        "ru": "Клавиши и кнопки",
    },
    "opt_help_keybinds": {
        "fr": "Change les touches du clavier et les boutons de la manette. Les valeurs par défaut reviennent en un clic.",
        "en": "Change the keyboard keys and the gamepad buttons. The defaults come back in one click.",
        "es": "Cambia las teclas del teclado y los botones del mando. Los valores por defecto vuelven con un clic.",
        "de": "Ändert die Tasten der Tastatur und die Knöpfe des Controllers. Die Standardwerte sind mit einem Klick zurück.",
        "it": "Cambia i tasti della tastiera e i pulsanti del controller. I valori predefiniti tornano con un clic.",
        "pt": "Muda as teclas do teclado e os botões do comando. Os valores predefinidos voltam com um clique.",
        "nl": "Wijzig de toetsen van het toetsenbord en de knoppen van de controller. De standaardwaarden zijn met één klik terug.",
        "pl": "Zmienia klawisze klawiatury i przyciski pada. Wartości domyślne wracają jednym kliknięciem.",
        "tr": "Klavye tuşlarını ve oyun kolu düğmelerini değiştirir. Varsayılanlar tek tıkla geri gelir.",
        "sv": "Ändra tangenterna på tangentbordet och knapparna på handkontrollen. Standardvärdena är tillbaka med ett klick.",
        "no": "Endre tastene på tastaturet og knappene på kontrolleren. Standardverdiene er tilbake med ett klikk.",
        "da": "Skift tasterne på tastaturet og knapperne på controlleren. Standardværdierne er tilbage med et klik.",
        "ru": "Меняет клавиши клавиатуры и кнопки геймпада. Значения по умолчанию возвращаются одним щелчком.",
    },
    "kb_tab": {
        "fr": "CLAVIER {n}",
        "en": "KEYBOARD {n}",
        "es": "TECLADO {n}",
        "de": "TASTATUR {n}",
        "it": "TASTIERA {n}",
        "pt": "TECLADO {n}",
        "nl": "TOETSENBORD {n}",
        "pl": "KLAWIATURA {n}",
        "tr": "KLAVYE {n}",
        "sv": "TANGENTBORD {n}",
        "no": "TASTATUR {n}",
        "da": "TASTATUR {n}",
        "ru": "КЛАВИАТУРА {n}",
    },
    "kb_col_action": {
        "fr": "ACTION",
        "en": "ACTION",
        "es": "ACCIÓN",
        "de": "AKTION",
        "it": "AZIONE",
        "pt": "AÇÃO",
        "nl": "ACTIE",
        "pl": "AKCJA",
        "tr": "EYLEM",
        "sv": "HANDLING",
        "no": "HANDLING",
        "da": "HANDLING",
        "ru": "ДЕЙСТВИЕ",
    },
    "kb_col_key": {
        "fr": "TOUCHE {n}",
        "en": "KEY {n}",
        "es": "TECLA {n}",
        "de": "TASTE {n}",
        "it": "TASTO {n}",
        "pt": "TECLA {n}",
        "nl": "TOETS {n}",
        "pl": "KLAWISZ {n}",
        "tr": "TUŞ {n}",
        "sv": "TANGENT {n}",
        "no": "TAST {n}",
        "da": "TAST {n}",
        "ru": "КЛАВИША {n}",
    },
    "act_left": {
        "fr": "Gauche",
        "en": "Left",
        "es": "Izquierda",
        "de": "Links",
        "it": "Sinistra",
        "pt": "Esquerda",
        "nl": "Links",
        "pl": "Lewo",
        "tr": "Sol",
        "sv": "Vänster",
        "no": "Venstre",
        "da": "Venstre",
        "ru": "Влево",
    },
    "act_right": {
        "fr": "Droite",
        "en": "Right",
        "es": "Derecha",
        "de": "Rechts",
        "it": "Destra",
        "pt": "Direita",
        "nl": "Rechts",
        "pl": "Prawo",
        "tr": "Sağ",
        "sv": "Höger",
        "no": "Høyre",
        "da": "Højre",
        "ru": "Вправо",
    },
    "act_up": {
        "fr": "Haut",
        "en": "Up",
        "es": "Arriba",
        "de": "Hoch",
        "it": "Su",
        "pt": "Cima",
        "nl": "Omhoog",
        "pl": "Góra",
        "tr": "Yukarı",
        "sv": "Upp",
        "no": "Opp",
        "da": "Op",
        "ru": "Вверх",
    },
    "act_down": {
        "fr": "Bas",
        "en": "Down",
        "es": "Abajo",
        "de": "Runter",
        "it": "Giù",
        "pt": "Baixo",
        "nl": "Omlaag",
        "pl": "Dół",
        "tr": "Aşağı",
        "sv": "Ner",
        "no": "Ned",
        "da": "Ned",
        "ru": "Вниз",
    },
    "act_fire": {
        "fr": "Tir",
        "en": "Fire",
        "es": "Disparo",
        "de": "Feuer",
        "it": "Fuoco",
        "pt": "Tiro",
        "nl": "Vuur",
        "pl": "Ogień",
        "tr": "Ateş",
        "sv": "Eld",
        "no": "Ild",
        "da": "Ild",
        "ru": "Огонь",
    },
    "act_phenix": {
        "fr": "Phénix",
        "en": "Phoenix",
        "es": "Fénix",
        "de": "Phoenix",
        "it": "Fenice",
        "pt": "Fénix",
        "nl": "Phoenix",
        "pl": "Feniks",
        "tr": "Anka",
        "sv": "Fenix",
        "no": "Fenix",
        "da": "Fenix",
        "ru": "Феникс",
    },
    "kb_defaults": {
        "fr": "Valeurs par défaut",
        "en": "Default settings",
        "es": "Valores por defecto",
        "de": "Standardwerte",
        "it": "Valori predefiniti",
        "pt": "Valores predefinidos",
        "nl": "Standaardwaarden",
        "pl": "Wartości domyślne",
        "tr": "Varsayılanlar",
        "sv": "Standardvärden",
        "no": "Standardverdier",
        "da": "Standardværdier",
        "ru": "По умолчанию",
    },
    "kb_default_lbl": {
        "fr": "PAR DÉFAUT",
        "en": "DEFAULT",
        "es": "POR DEFECTO",
        "de": "STANDARD",
        "it": "PREDEFINITO",
        "pt": "PREDEFINIÇÃO",
        "nl": "STANDAARD",
        "pl": "DOMYŚLNIE",
        "tr": "VARSAYILAN",
        "sv": "STANDARD",
        "no": "STANDARD",
        "da": "STANDARD",
        "ru": "ПО УМОЛЧАНИЮ",
    },
    "kb_now_lbl": {
        "fr": "ACTUELLEMENT",
        "en": "CURRENTLY",
        "es": "AHORA",
        "de": "AKTUELL",
        "it": "ATTUALE",
        "pt": "ATUAL",
        "nl": "NU",
        "pl": "TERAZ",
        "tr": "ŞİMDİ",
        "sv": "NU",
        "no": "NÅ",
        "da": "NU",
        "ru": "СЕЙЧАС",
    },
    "kb_unchanged": {
        "fr": "inchangé",
        "en": "unchanged",
        "es": "sin cambios",
        "de": "unverändert",
        "it": "invariato",
        "pt": "inalterado",
        "nl": "ongewijzigd",
        "pl": "bez zmian",
        "tr": "değişmedi",
        "sv": "oförändrad",
        "no": "uendret",
        "da": "uændret",
        "ru": "без изменений",
    },
    "kb_legend": {
        "fr": "Touche modifiée (≠ valeur par défaut)",
        "en": "Changed key (not the default)",
        "es": "Tecla cambiada (no es la de por defecto)",
        "de": "Geänderte Taste (nicht Standard)",
        "it": "Tasto modificato (non predefinito)",
        "pt": "Tecla alterada (não é a predefinida)",
        "nl": "Gewijzigde toets (niet standaard)",
        "pl": "Zmieniony klawisz (nie domyślny)",
        "tr": "Değiştirilen tuş (varsayılan değil)",
        "sv": "Ändrad tangent (inte standard)",
        "no": "Endret tast (ikke standard)",
        "da": "Ændret tast (ikke standard)",
        "ru": "Изменённая клавиша (не по умолчанию)",
    },
    "kb_pause_fixed": {
        "fr": "Échap met toujours en pause : cette touche ne change pas.",
        "en": "Esc always pauses: that key cannot change.",
        "es": "Esc siempre pausa: esa tecla no cambia.",
        "de": "Esc pausiert immer: diese Taste lässt sich nicht ändern.",
        "it": "Esc mette sempre in pausa: questo tasto non cambia.",
        "pt": "Esc faz sempre pausa: essa tecla não muda.",
        "nl": "Esc pauzeert altijd: die toets verandert niet.",
        "pl": "Esc zawsze pauzuje: tego klawisza nie można zmienić.",
        "tr": "Esc her zaman duraklatır: bu tuş değişmez.",
        "sv": "Esc pausar alltid: den tangenten kan inte ändras.",
        "no": "Esc setter alltid på pause: den tasten kan ikke endres.",
        "da": "Esc sætter altid på pause: den tast kan ikke ændres.",
        "ru": "Esc всегда ставит на паузу: эту клавишу нельзя изменить.",
    },
    "kb_note_1": {
        "fr": "Clavier 1 : le joueur de gauche en coop (ZQSD ou WASD par défaut).",
        "en": "Keyboard 1: the left-hand player in coop (ZQSD or WASD by default).",
        "es": "Teclado 1: el jugador de la izquierda en cooperativo (ZQSD o WASD por defecto).",
        "de": "Tastatur 1: der linke Spieler im Koop (standardmäßig ZQSD oder WASD).",
        "it": "Tastiera 1: il giocatore di sinistra in coop (ZQSD o WASD di default).",
        "pt": "Teclado 1: o jogador da esquerda no coop (ZQSD ou WASD por predefinição).",
        "nl": "Toetsenbord 1: de linkerspeler in coöp (standaard ZQSD of WASD).",
        "pl": "Klawiatura 1: lewy gracz w trybie koop (domyślnie ZQSD lub WASD).",
        "tr": "Klavye 1: ortak oyunda soldaki oyuncu (varsayılan ZQSD veya WASD).",
        "sv": "Tangentbord 1: vänster spelare i koop (ZQSD eller WASD som standard).",
        "no": "Tastatur 1: venstre spiller i koop (ZQSD eller WASD som standard).",
        "da": "Tastatur 1: venstre spiller i koop (ZQSD eller WASD som standard).",
        "ru": "Клавиатура 1: левый игрок в коопе (по умолчанию ZQSD или WASD).",
    },
    "kb_note_2": {
        "fr": "Clavier 2 : le solo et le joueur de droite en coop (flèches par défaut).",
        "en": "Keyboard 2: solo play and the right-hand player in coop (arrows by default).",
        "es": "Teclado 2: el modo solo y el jugador de la derecha en cooperativo (flechas por defecto).",
        "de": "Tastatur 2: Solo und der rechte Spieler im Koop (standardmäßig die Pfeiltasten).",
        "it": "Tastiera 2: il gioco singolo e il giocatore di destra in coop (frecce di default).",
        "pt": "Teclado 2: o modo solo e o jogador da direita no coop (setas por predefinição).",
        "nl": "Toetsenbord 2: solo en de rechterspeler in coöp (standaard de pijltjes).",
        "pl": "Klawiatura 2: gra solo i prawy gracz w trybie koop (domyślnie strzałki).",
        "tr": "Klavye 2: tek kişilik oyun ve ortak oyunda sağdaki oyuncu (varsayılan oklar).",
        "sv": "Tangentbord 2: solo och höger spelare i koop (piltangenterna som standard).",
        "no": "Tastatur 2: solo og høyre spiller i koop (piltastene som standard).",
        "da": "Tastatur 2: solo og højre spiller i koop (piletasterne som standard).",
        "ru": "Клавиатура 2: одиночная игра и правый игрок в коопе (по умолчанию стрелки).",
    },
    "kb_azerty": {
        "fr": "Q et A, Z et W : le clavier marche en AZERTY comme en QWERTY.",
        "en": "Q and A, Z and W: the keyboard works the same in AZERTY and QWERTY.",
        "es": "Q y A, Z y W: el teclado funciona igual en AZERTY y en QWERTY.",
        "de": "Q und A, Z und W: die Tastatur funktioniert in AZERTY wie in QWERTY.",
        "it": "Q e A, Z e W: la tastiera funziona uguale in AZERTY e in QWERTY.",
        "pt": "Q e A, Z e W: o teclado funciona igual em AZERTY e em QWERTY.",
        "nl": "Q en A, Z en W: het toetsenbord werkt hetzelfde in AZERTY en QWERTY.",
        "pl": "Q i A, Z i W: klawiatura działa tak samo w AZERTY i w QWERTY.",
        "tr": "Q ve A, Z ve W: klavye AZERTY'de de QWERTY'de de aynı çalışır.",
        "sv": "Q och A, Z och W: tangentbordet fungerar likadant i AZERTY och QWERTY.",
        "no": "Q og A, Z og W: tastaturet fungerer likt i AZERTY og QWERTY.",
        "da": "Q og A, Z og W: tastaturet fungerer ens i AZERTY og QWERTY.",
        "ru": "Q и A, Z и W: клавиатура работает одинаково в AZERTY и в QWERTY.",
    },
    "kb_help_left": {
        "fr": "Déplace le vaisseau vers la gauche.",
        "en": "Moves the ship to the left.",
        "es": "Mueve la nave a la izquierda.",
        "de": "Bewegt das Schiff nach links.",
        "it": "Sposta la nave a sinistra.",
        "pt": "Move a nave para a esquerda.",
        "nl": "Beweegt het schip naar links.",
        "pl": "Przesuwa statek w lewo.",
        "tr": "Gemiyi sola hareket ettirir.",
        "sv": "Flyttar skeppet åt vänster.",
        "no": "Flytter skipet til venstre.",
        "da": "Flytter skibet til venstre.",
        "ru": "Двигает корабль влево.",
    },
    "kb_help_right": {
        "fr": "Déplace le vaisseau vers la droite.",
        "en": "Moves the ship to the right.",
        "es": "Mueve la nave a la derecha.",
        "de": "Bewegt das Schiff nach rechts.",
        "it": "Sposta la nave a destra.",
        "pt": "Move a nave para a direita.",
        "nl": "Beweegt het schip naar rechts.",
        "pl": "Przesuwa statek w prawo.",
        "tr": "Gemiyi sağa hareket ettirir.",
        "sv": "Flyttar skeppet åt höger.",
        "no": "Flytter skipet til høyre.",
        "da": "Flytter skibet til højre.",
        "ru": "Двигает корабль вправо.",
    },
    "kb_help_up": {
        "fr": "Monte le vaisseau (quand il peut se déplacer en hauteur).",
        "en": "Moves the ship up (when it can move vertically).",
        "es": "Sube la nave (cuando puede moverse en vertical).",
        "de": "Bewegt das Schiff nach oben (wenn es sich senkrecht bewegen kann).",
        "it": "Sposta la nave in alto (quando può muoversi in verticale).",
        "pt": "Sobe a nave (quando pode mover-se na vertical).",
        "nl": "Beweegt het schip omhoog (als het verticaal kan bewegen).",
        "pl": "Przesuwa statek w górę (gdy może poruszać się w pionie).",
        "tr": "Gemiyi yukarı hareket ettirir (dikey hareket edebildiğinde).",
        "sv": "Flyttar skeppet uppåt (när det kan röra sig i höjdled).",
        "no": "Flytter skipet opp (når det kan bevege seg vertikalt).",
        "da": "Flytter skibet op (når det kan bevæge sig lodret).",
        "ru": "Двигает корабль вверх (когда он может двигаться по вертикали).",
    },
    "kb_help_down": {
        "fr": "Descend le vaisseau (quand il peut se déplacer en hauteur).",
        "en": "Moves the ship down (when it can move vertically).",
        "es": "Baja la nave (cuando puede moverse en vertical).",
        "de": "Bewegt das Schiff nach unten (wenn es sich senkrecht bewegen kann).",
        "it": "Sposta la nave in basso (quando può muoversi in verticale).",
        "pt": "Desce a nave (quando pode mover-se na vertical).",
        "nl": "Beweegt het schip omlaag (als het verticaal kan bewegen).",
        "pl": "Przesuwa statek w dół (gdy może poruszać się w pionie).",
        "tr": "Gemiyi aşağı hareket ettirir (dikey hareket edebildiğinde).",
        "sv": "Flyttar skeppet nedåt (när det kan röra sig i höjdled).",
        "no": "Flytter skipet ned (når det kan bevege seg vertikalt).",
        "da": "Flytter skibet ned (når det kan bevæge sig lodret).",
        "ru": "Двигает корабль вниз (когда он может двигаться по вертикали).",
    },
    "kb_help_fire": {
        "fr": "Tire tant que la touche est maintenue.",
        "en": "Fires while the key is held.",
        "es": "Dispara mientras se mantiene la tecla.",
        "de": "Schießt, solange die Taste gehalten wird.",
        "it": "Spara finché il tasto è premuto.",
        "pt": "Dispara enquanto a tecla estiver premida.",
        "nl": "Schiet zolang de toets ingedrukt is.",
        "pl": "Strzela, dopóki klawisz jest wciśnięty.",
        "tr": "Tuş basılı tutulduğu sürece ateş eder.",
        "sv": "Skjuter så länge tangenten hålls nere.",
        "no": "Skyter så lenge tasten holdes inne.",
        "da": "Skyder så længe tasten holdes nede.",
        "ru": "Стреляет, пока клавиша удерживается.",
    },
    "kb_help_phenix": {
        "fr": "Active la capacité du vaisseau : la transformation en Phénix, ou le bouclier.",
        "en": "Triggers the ship's special power: the Phoenix transformation, or the shield.",
        "es": "Activa el poder de la nave: la transformación en Fénix o el escudo.",
        "de": "Löst die Spezialfähigkeit des Schiffs aus: die Phönix-Verwandlung oder den Schild.",
        "it": "Attiva il potere della nave: la trasformazione in Fenice o lo scudo.",
        "pt": "Ativa o poder da nave: a transformação em Fénix ou o escudo.",
        "nl": "Activeert de speciale kracht van het schip: de Phoenix-gedaante of het schild.",
        "pl": "Uruchamia moc statku: przemianę w Feniksa albo tarczę.",
        "tr": "Geminin özel gücünü çalıştırır: Anka dönüşümü veya kalkan.",
        "sv": "Aktiverar skeppets kraft: Fenix-förvandlingen eller skölden.",
        "no": "Aktiverer skipets kraft: Føniks-forvandlingen eller skjoldet.",
        "da": "Aktiverer skibets kraft: Føniks-forvandlingen eller skjoldet.",
        "ru": "Включает силу корабля: превращение в Феникса или щит.",
    },
    "kb_help_defaults": {
        "fr": "Remet les touches de cet onglet comme à l'origine, après confirmation.",
        "en": "Puts the keys of this tab back as they were, after you confirm.",
        "es": "Devuelve las teclas de esta pestaña a su estado original, tras confirmar.",
        "de": "Setzt die Tasten dieses Reiters zurück, nach Bestätigung.",
        "it": "Rimette i tasti di questa scheda come all'origine, dopo conferma.",
        "pt": "Repõe as teclas deste separador como estavam, após confirmação.",
        "nl": "Zet de toetsen van dit tabblad terug zoals ze waren, na bevestiging.",
        "pl": "Przywraca klawisze tej karty do stanu początkowego, po potwierdzeniu.",
        "tr": "Bu sekmenin tuşlarını başlangıçtaki hâline döndürür, onaydan sonra.",
        "sv": "Återställer flikens tangenter som de var, efter bekräftelse.",
        "no": "Setter tastene i denne fanen tilbake som de var, etter bekreftelse.",
        "da": "Sætter fanens taster tilbage, som de var, efter bekræftelse.",
        "ru": "Возвращает клавиши этой вкладки к исходным, после подтверждения.",
    },
    "kb_wait_text": {
        "fr": "Appuie sur la touche voulue",
        "en": "Press the key you want",
        "es": "Pulsa la tecla que quieras",
        "de": "Drücke die gewünschte Taste",
        "it": "Premi il tasto che vuoi",
        "pt": "Prime a tecla que quiseres",
        "nl": "Druk op de gewenste toets",
        "pl": "Naciśnij wybrany klawisz",
        "tr": "İstediğin tuşa bas",
        "sv": "Tryck på önskad tangent",
        "no": "Trykk på ønsket tast",
        "da": "Tryk på den ønskede tast",
        "ru": "Нажми нужную клавишу",
    },
    "kb_wait_timeout": {
        "fr": "Annulation automatique dans {n} s",
        "en": "Cancels by itself in {n} s",
        "es": "Se cancela sola en {n} s",
        "de": "Abbruch automatisch in {n} s",
        "it": "Annullamento automatico tra {n} s",
        "pt": "Cancela sozinho em {n} s",
        "nl": "Annuleert vanzelf over {n} s",
        "pl": "Anulowanie automatyczne za {n} s",
        "tr": "{n} sn sonra kendiliğinden iptal olur",
        "sv": "Avbryts automatiskt om {n} s",
        "no": "Avbrytes automatisk om {n} s",
        "da": "Annulleres automatisk om {n} s",
        "ru": "Автоматическая отмена через {n} с",
    },
    "kb_conflict_title": {
        "fr": "{key} est déjà prise",
        "en": "{key} is already used",
        "es": "{key} ya está en uso",
        "de": "{key} ist schon belegt",
        "it": "{key} è già usato",
        "pt": "{key} já está em uso",
        "nl": "{key} is al in gebruik",
        "pl": "{key} jest już zajęty",
        "tr": "{key} zaten kullanılıyor",
        "sv": "{key} används redan",
        "no": "{key} er allerede i bruk",
        "da": "{key} er allerede i brug",
        "ru": "{key} уже занята",
    },
    "kb_conflict_swap": {
        "fr": "{key} sert déjà à « {action} » ({where}). Échanger les deux touches ?",
        "en": "{key} already does “{action}” ({where}). Swap the two keys?",
        "es": "{key} ya sirve para «{action}» ({where}). ¿Intercambiar las dos teclas?",
        "de": "{key} gehört schon zu „{action}“ ({where}). Die beiden Tasten tauschen?",
        "it": "{key} serve già per «{action}» ({where}). Scambiare i due tasti?",
        "pt": "{key} já serve para «{action}» ({where}). Trocar as duas teclas?",
        "nl": "{key} hoort al bij “{action}” ({where}). De twee toetsen omwisselen?",
        "pl": "{key} służy już do „{action}” ({where}). Zamienić oba klawisze?",
        "tr": "{key} zaten “{action}” için kullanılıyor ({where}). İki tuş değiştirilsin mi?",
        "sv": "{key} används redan för ”{action}” ({where}). Byta de två tangenterna?",
        "no": "{key} brukes allerede til «{action}» ({where}). Bytte de to tastene?",
        "da": "{key} bruges allerede til »{action}« ({where}). Bytte de to taster?",
        "ru": "{key} уже используется для «{action}» ({where}). Поменять две клавиши местами?",
    },
    "kb_conflict_take": {
        "fr": "{key} sert déjà à « {action} » ({where}). La lui retirer ?",
        "en": "{key} already does “{action}” ({where}). Take it away from there?",
        "es": "{key} ya sirve para «{action}» ({where}). ¿Quitársela?",
        "de": "{key} gehört schon zu „{action}“ ({where}). Dort wegnehmen?",
        "it": "{key} serve già per «{action}» ({where}). Toglierlo da lì?",
        "pt": "{key} já serve para «{action}» ({where}). Retirá-la de lá?",
        "nl": "{key} hoort al bij “{action}” ({where}). Daar weghalen?",
        "pl": "{key} służy już do „{action}” ({where}). Zabrać go stamtąd?",
        "tr": "{key} zaten “{action}” için kullanılıyor ({where}). Oradan alınsın mı?",
        "sv": "{key} används redan för ”{action}” ({where}). Ta den därifrån?",
        "no": "{key} brukes allerede til «{action}» ({where}). Ta den derfra?",
        "da": "{key} bruges allerede til »{action}« ({where}). Tage den derfra?",
        "ru": "{key} уже используется для «{action}» ({where}). Забрать её оттуда?",
    },
    "kb_swap": {
        "fr": "Échanger",
        "en": "Swap",
        "es": "Intercambiar",
        "de": "Tauschen",
        "it": "Scambia",
        "pt": "Trocar",
        "nl": "Omwisselen",
        "pl": "Zamień",
        "tr": "Değiştir",
        "sv": "Byt",
        "no": "Bytt",
        "da": "Byt",
        "ru": "Поменять",
    },
    "kb_take": {
        "fr": "Remplacer",
        "en": "Replace",
        "es": "Reemplazar",
        "de": "Ersetzen",
        "it": "Sostituisci",
        "pt": "Substituir",
        "nl": "Vervangen",
        "pl": "Zastąp",
        "tr": "Değiştir",
        "sv": "Ersätt",
        "no": "Erstatt",
        "da": "Erstat",
        "ru": "Заменить",
    },
    "kb_reset_title": {
        "fr": "Remettre les valeurs par défaut ?",
        "en": "Restore the defaults?",
        "es": "¿Restablecer los valores por defecto?",
        "de": "Standardwerte wiederherstellen?",
        "it": "Ripristinare i valori predefiniti?",
        "pt": "Repor os valores predefinidos?",
        "nl": "Standaardwaarden terugzetten?",
        "pl": "Przywrócić wartości domyślne?",
        "tr": "Varsayılanlar geri yüklensin mi?",
        "sv": "Återställa standardvärdena?",
        "no": "Gjenopprette standardverdiene?",
        "da": "Gendanne standardværdierne?",
        "ru": "Вернуть значения по умолчанию?",
    },
    "kb_reset_text": {
        "fr": "{what} retrouve ses touches d'origine. Tes autres réglages ne changent pas.",
        "en": "{what} gets its original keys back. Your other settings stay as they are.",
        "es": "{what} recupera sus teclas originales. Los demás ajustes no cambian.",
        "de": "{what} bekommt die ursprünglichen Tasten zurück. Deine anderen Einstellungen bleiben.",
        "it": "{what} ritrova i suoi tasti originali. Le altre impostazioni non cambiano.",
        "pt": "{what} volta às teclas de origem. As outras definições não mudam.",
        "nl": "{what} krijgt de oorspronkelijke toetsen terug. Je andere instellingen blijven zoals ze zijn.",
        "pl": "{what} odzyskuje swoje pierwotne klawisze. Pozostałe ustawienia się nie zmieniają.",
        "tr": "{what} ilk tuşlarına döner. Diğer ayarların değişmez.",
        "sv": "{what} får tillbaka sina ursprungliga tangenter. Dina andra inställningar ändras inte.",
        "no": "{what} får tilbake de opprinnelige tastene. De andre innstillingene endres ikke.",
        "da": "{what} får de oprindelige taster tilbage. Dine andre indstillinger ændres ikke.",
        "ru": "{what} получает исходные клавиши. Остальные настройки не меняются.",
    },
    "kb_reset_ok": {
        "fr": "Remettre",
        "en": "Restore",
        "es": "Restablecer",
        "de": "Zurücksetzen",
        "it": "Ripristina",
        "pt": "Repor",
        "nl": "Terugzetten",
        "pl": "Przywróć",
        "tr": "Geri yükle",
        "sv": "Återställ",
        "no": "Gjenopprett",
        "da": "Gendan",
        "ru": "Вернуть",
    },
    "kb_flash_reserved": {
        "fr": "Cette touche sert au jeu : choisis-en une autre.",
        "en": "The game uses that key: pick another one.",
        "es": "El juego usa esa tecla: elige otra.",
        "de": "Diese Taste braucht das Spiel: wähle eine andere.",
        "it": "Il gioco usa questo tasto: scegline un altro.",
        "pt": "O jogo usa essa tecla: escolhe outra.",
        "nl": "Het spel gebruikt die toets: kies een andere.",
        "pl": "Gra używa tego klawisza: wybierz inny.",
        "tr": "Oyun bu tuşu kullanıyor: başka bir tuş seç.",
        "sv": "Spelet använder den tangenten: välj en annan.",
        "no": "Spillet bruker den tasten: velg en annen.",
        "da": "Spillet bruger den tast: vælg en anden.",
        "ru": "Эта клавиша нужна игре: выбери другую.",
    },
    "kb_flash_last": {
        "fr": "Chaque action garde au moins une touche.",
        "en": "Every action keeps at least one key.",
        "es": "Cada acción conserva al menos una tecla.",
        "de": "Jede Aktion behält mindestens eine Taste.",
        "it": "Ogni azione mantiene almeno un tasto.",
        "pt": "Cada ação mantém pelo menos uma tecla.",
        "nl": "Elke actie houdt minstens één toets.",
        "pl": "Każda akcja zachowuje co najmniej jeden klawisz.",
        "tr": "Her eylem en az bir tuş tutar.",
        "sv": "Varje handling behåller minst en tangent.",
        "no": "Hver handling beholder minst én tast.",
        "da": "Hver handling beholder mindst én tast.",
        "ru": "У каждого действия остаётся хотя бы одна клавиша.",
    },
    "hint_key_slot": {
        "fr": "Touche",
        "en": "Key",
        "es": "Tecla",
        "de": "Taste",
        "it": "Tasto",
        "pt": "Tecla",
        "nl": "Toets",
        "pl": "Klawisz",
        "tr": "Tuş",
        "sv": "Tangent",
        "no": "Tast",
        "da": "Tast",
        "ru": "Клавиша",
    },
    "hint_clear": {
        "fr": "Effacer",
        "en": "Clear",
        "es": "Borrar",
        "de": "Löschen",
        "it": "Cancella",
        "pt": "Apagar",
        "nl": "Wissen",
        "pl": "Wyczyść",
        "tr": "Sil",
        "sv": "Rensa",
        "no": "Slett",
        "da": "Slet",
        "ru": "Стереть",
    },
    "hint_key_del": {
        "fr": "SUPPR",
        "en": "DEL",
        "es": "SUPR",
        "de": "ENTF",
        "it": "CANC",
        "pt": "DEL",
        "nl": "DEL",
        "pl": "DEL",
        "tr": "DEL",
        "sv": "DEL",
        "no": "DEL",
        "da": "SLET",
        "ru": "DEL",
    },
    "key_space": {
        "fr": "Espace",
        "en": "Space",
        "es": "Espacio",
        "de": "Leertaste",
        "it": "Spazio",
        "pt": "Espaço",
        "nl": "Spatie",
        "pl": "Spacja",
        "tr": "Boşluk",
        "sv": "Mellanslag",
        "no": "Mellomrom",
        "da": "Mellemrum",
        "ru": "Пробел",
    },
    "key_lctrl": {
        "fr": "Ctrl gauche",
        "en": "Left Ctrl",
        "es": "Ctrl izq.",
        "de": "Strg links",
        "it": "Ctrl sin.",
        "pt": "Ctrl esq.",
        "nl": "Ctrl links",
        "pl": "Ctrl lewy",
        "tr": "Sol Ctrl",
        "sv": "Vänster Ctrl",
        "no": "Venstre Ctrl",
        "da": "Venstre Ctrl",
        "ru": "Ctrl лев.",
    },
    "key_rctrl": {
        "fr": "Ctrl droit",
        "en": "Right Ctrl",
        "es": "Ctrl der.",
        "de": "Strg rechts",
        "it": "Ctrl des.",
        "pt": "Ctrl dir.",
        "nl": "Ctrl rechts",
        "pl": "Ctrl prawy",
        "tr": "Sağ Ctrl",
        "sv": "Höger Ctrl",
        "no": "Høyre Ctrl",
        "da": "Højre Ctrl",
        "ru": "Ctrl прав.",
    },
    "key_lshift": {
        "fr": "Maj gauche",
        "en": "Left Shift",
        "es": "Mayús izq.",
        "de": "Umschalt links",
        "it": "Maiusc sin.",
        "pt": "Shift esq.",
        "nl": "Shift links",
        "pl": "Shift lewy",
        "tr": "Sol Shift",
        "sv": "Vänster Shift",
        "no": "Venstre Shift",
        "da": "Venstre Shift",
        "ru": "Shift лев.",
    },
    "key_rshift": {
        "fr": "Maj droite",
        "en": "Right Shift",
        "es": "Mayús der.",
        "de": "Umschalt rechts",
        "it": "Maiusc des.",
        "pt": "Shift dir.",
        "nl": "Shift rechts",
        "pl": "Shift prawy",
        "tr": "Sağ Shift",
        "sv": "Höger Shift",
        "no": "Høyre Shift",
        "da": "Højre Shift",
        "ru": "Shift прав.",
    },
    "key_lalt": {
        "fr": "Alt gauche",
        "en": "Left Alt",
        "es": "Alt izq.",
        "de": "Alt links",
        "it": "Alt sin.",
        "pt": "Alt esq.",
        "nl": "Alt links",
        "pl": "Alt lewy",
        "tr": "Sol Alt",
        "sv": "Vänster Alt",
        "no": "Venstre Alt",
        "da": "Venstre Alt",
        "ru": "Alt лев.",
    },
    "key_ralt": {
        "fr": "Alt droit",
        "en": "Right Alt",
        "es": "Alt der.",
        "de": "Alt rechts",
        "it": "Alt des.",
        "pt": "Alt dir.",
        "nl": "Alt rechts",
        "pl": "Alt prawy",
        "tr": "Sağ Alt",
        "sv": "Höger Alt",
        "no": "Høyre Alt",
        "da": "Højre Alt",
        "ru": "Alt прав.",
    },

    "kb_tab_pad": {
        "fr": "MANETTE",
        "en": "GAMEPAD",
        "es": "MANDO",
        "de": "GAMEPAD",
        "it": "CONTROLLER",
        "pt": "COMANDO",
        "nl": "CONTROLLER",
        "pl": "PAD",
        "tr": "OYUN KOLU",
        "sv": "HANDKONTROLL",
        "no": "KONTROLLER",
        "da": "CONTROLLER",
        "ru": "ГЕЙМПАД",
    },
    "kb_note_pad": {
        "fr": "Manette : le tir, le Phénix et la pause. Le déplacement et les menus ne changent pas.",
        "en": "Gamepad: fire, Phoenix and pause. Movement and menus do not change.",
        "es": "Mando: disparo, Fénix y pausa. El movimiento y los menús no cambian.",
        "de": "Gamepad: Feuer, Phönix und Pause. Bewegung und Menüs bleiben unverändert.",
        "it": "Controller: fuoco, Fenice e pausa. Il movimento e i menu non cambiano.",
        "pt": "Comando: tiro, Fénix e pausa. O movimento e os menus não mudam.",
        "nl": "Controller: vuur, Feniks en pauze. Beweging en menu's blijven hetzelfde.",
        "pl": "Pad: strzał, Feniks i pauza. Ruch i menu się nie zmieniają.",
        "tr": "Oyun kolu: ateş, Anka ve duraklatma. Hareket ve menüler değişmez.",
        "sv": "Handkontroll: eld, Fenix och paus. Rörelse och menyer ändras inte.",
        "no": "Kontroller: skyting, Føniks og pause. Bevegelse og menyer endres ikke.",
        "da": "Controller: skud, Føniks og pause. Bevægelse og menuer ændres ikke.",
        "ru": "Геймпад: огонь, Феникс и пауза. Движение и меню не меняются.",
    },
    "kb_pad_found_n": {
        "fr": "Manettes détectées : {n}",
        "en": "Gamepads detected: {n}",
        "es": "Mandos detectados: {n}",
        "de": "Gamepads erkannt: {n}",
        "it": "Controller rilevati: {n}",
        "pt": "Comandos detetados: {n}",
        "nl": "Controllers gedetecteerd: {n}",
        "pl": "Wykryte pady: {n}",
        "tr": "Algılanan oyun kolları: {n}",
        "sv": "Handkontroller upptäckta: {n}",
        "no": "Kontrollere oppdaget: {n}",
        "da": "Controllere registreret: {n}",
        "ru": "Найдено геймпадов: {n}",
    },
    "kb_shared_lbl": {
        "fr": "Mêmes boutons pour toutes les manettes",
        "en": "Same buttons for every gamepad",
        "es": "Los mismos botones para todos los mandos",
        "de": "Gleiche Knöpfe für alle Gamepads",
        "it": "Stessi pulsanti per tutti i controller",
        "pt": "Os mesmos botões para todos os comandos",
        "nl": "Dezelfde knoppen voor alle controllers",
        "pl": "Te same przyciski dla wszystkich padów",
        "tr": "Tüm oyun kolları için aynı düğmeler",
        "sv": "Samma knappar för alla handkontroller",
        "no": "Samme knapper for alle kontrollere",
        "da": "Samme knapper til alle controllere",
        "ru": "Одни и те же кнопки для всех геймпадов",
    },
    "kb_copy": {
        "fr": "Copier la manette {n}",
        "en": "Copy gamepad {n}",
        "es": "Copiar el mando {n}",
        "de": "Gamepad {n} kopieren",
        "it": "Copia il controller {n}",
        "pt": "Copiar o comando {n}",
        "nl": "Controller {n} kopiëren",
        "pl": "Kopiuj pada {n}",
        "tr": "Kol {n} kopyala",
        "sv": "Kopiera handkontroll {n}",
        "no": "Kopier kontroller {n}",
        "da": "Kopiér controller {n}",
        "ru": "Копировать геймпад {n}",
    },
    "kb_copy_title": {
        "fr": "Copier les boutons ?",
        "en": "Copy the buttons?",
        "es": "¿Copiar los botones?",
        "de": "Knöpfe kopieren?",
        "it": "Copiare i pulsanti?",
        "pt": "Copiar os botões?",
        "nl": "Knoppen kopiëren?",
        "pl": "Skopiować przyciski?",
        "tr": "Düğmeler kopyalansın mı?",
        "sv": "Kopiera knapparna?",
        "no": "Kopiere knappene?",
        "da": "Kopiere knapperne?",
        "ru": "Скопировать кнопки?",
    },
    "kb_copy_text": {
        "fr": "{to} reprend les boutons de {src}. Ses réglages actuels sont remplacés.",
        "en": "{to} takes the buttons of {src}. Its current settings are replaced.",
        "es": "{to} toma los botones de {src}. Sus ajustes actuales se sustituyen.",
        "de": "{to} übernimmt die Knöpfe von {src}. Die aktuellen Einstellungen werden ersetzt.",
        "it": "{to} prende i pulsanti di {src}. Le sue impostazioni attuali vengono sostituite.",
        "pt": "{to} fica com os botões de {src}. As definições atuais são substituídas.",
        "nl": "{to} neemt de knoppen van {src} over. De huidige instellingen worden vervangen.",
        "pl": "{to} przejmuje przyciski z {src}. Jego obecne ustawienia zostaną zastąpione.",
        "tr": "{to}, {src} düğmelerini alır. Mevcut ayarları değiştirilir.",
        "sv": "{to} tar över knapparna från {src}. De nuvarande inställningarna ersätts.",
        "no": "{to} overtar knappene fra {src}. De gjeldende innstillingene erstattes.",
        "da": "{to} overtager knapperne fra {src}. De nuværende indstillinger erstattes.",
        "ru": "{to} получает кнопки от {src}. Текущие настройки будут заменены.",
    },
    "kb_copy_ok": {
        "fr": "Copier",
        "en": "Copy",
        "es": "Copiar",
        "de": "Kopieren",
        "it": "Copia",
        "pt": "Copiar",
        "nl": "Kopiëren",
        "pl": "Kopiuj",
        "tr": "Kopyala",
        "sv": "Kopiera",
        "no": "Kopier",
        "da": "Kopiér",
        "ru": "Копировать",
    },
    "act_pause": {
        "fr": "Pause",
        "en": "Pause",
        "es": "Pausa",
        "de": "Pause",
        "it": "Pausa",
        "pt": "Pausa",
        "nl": "Pauze",
        "pl": "Pauza",
        "tr": "Duraklat",
        "sv": "Paus",
        "no": "Pause",
        "da": "Pause",
        "ru": "Пауза",
    },
    "act_move": {
        "fr": "Déplacer",
        "en": "Move",
        "es": "Mover",
        "de": "Bewegen",
        "it": "Muovere",
        "pt": "Mover",
        "nl": "Bewegen",
        "pl": "Ruch",
        "tr": "Hareket",
        "sv": "Flytta",
        "no": "Flytt",
        "da": "Flyt",
        "ru": "Движение",
    },
    "act_menus": {
        "fr": "Menus",
        "en": "Menus",
        "es": "Menús",
        "de": "Menüs",
        "it": "Menu",
        "pt": "Menus",
        "nl": "Menu's",
        "pl": "Menu",
        "tr": "Menüler",
        "sv": "Menyer",
        "no": "Menyer",
        "da": "Menuer",
        "ru": "Меню",
    },
    "kb_default_short": {
        "fr": "par défaut : {keys}",
        "en": "default: {keys}",
        "es": "por defecto: {keys}",
        "de": "Standard: {keys}",
        "it": "predefinito: {keys}",
        "pt": "predefinição: {keys}",
        "nl": "standaard: {keys}",
        "pl": "domyślnie: {keys}",
        "tr": "varsayılan: {keys}",
        "sv": "standard: {keys}",
        "no": "standard: {keys}",
        "da": "standard: {keys}",
        "ru": "по умолчанию: {keys}",
    },
    "kb_pad_hint": {
        "fr": "Valide, puis appuie sur les boutons",
        "en": "Confirm, then press the buttons",
        "es": "Confirma y pulsa los botones",
        "de": "Bestätigen, dann Knöpfe drücken",
        "it": "Conferma, poi premi i pulsanti",
        "pt": "Confirma e carrega nos botões",
        "nl": "Bevestig en druk op de knoppen",
        "pl": "Zatwierdź, potem naciśnij przyciski",
        "tr": "Onayla, sonra düğmelere bas",
        "sv": "Bekräfta och tryck på knapparna",
        "no": "Bekreft, og trykk på knappene",
        "da": "Bekræft, og tryk på knapperne",
        "ru": "Подтверди и нажимай кнопки",
    },
    "kb_pad_stick": {
        "fr": "Stick gauche",
        "en": "Left stick",
        "es": "Stick izquierdo",
        "de": "Linker Stick",
        "it": "Stick sinistro",
        "pt": "Stick esquerdo",
        "nl": "Linkerstick",
        "pl": "Lewy drążek",
        "tr": "Sol çubuk",
        "sv": "Vänster spak",
        "no": "Venstre stikke",
        "da": "Venstre stick",
        "ru": "Левый стик",
    },
    "kb_pad_dpad": {
        "fr": "Croix",
        "en": "D-pad",
        "es": "Cruceta",
        "de": "Steuerkreuz",
        "it": "Croce",
        "pt": "Cruzeta",
        "nl": "D-pad",
        "pl": "Krzyżak",
        "tr": "Yön tuşları",
        "sv": "Styrkors",
        "no": "Styrekors",
        "da": "Retningskors",
        "ru": "Крестовина",
    },
    # the face buttons of a PlayStation pad, in the texts (src/pad_style.py)
    "pad_ps_cross": {
        "fr": "Croix",
        "en": "Cross",
        "es": "Cruz",
        "de": "Kreuz",
        "it": "Croce",
        "pt": "Cruz",
        "nl": "Kruis",
        "pl": "Krzyżyk",
        "tr": "Çarpı",
        "sv": "Kryss",
        "no": "Kryss",
        "da": "Kryds",
        "ru": "Крест",
    },
    "pad_ps_circle": {
        "fr": "Rond",
        "en": "Circle",
        "es": "Círculo",
        "de": "Kreis",
        "it": "Cerchio",
        "pt": "Círculo",
        "nl": "Rondje",
        "pl": "Kółko",
        "tr": "Daire",
        "sv": "Cirkel",
        "no": "Sirkel",
        "da": "Cirkel",
        "ru": "Круг",
    },
    "pad_ps_square": {
        "fr": "Carré",
        "en": "Square",
        "es": "Cuadrado",
        "de": "Quadrat",
        "it": "Quadrato",
        "pt": "Quadrado",
        "nl": "Vierkant",
        "pl": "Kwadrat",
        "tr": "Kare",
        "sv": "Fyrkant",
        "no": "Firkant",
        "da": "Firkant",
        "ru": "Квадрат",
    },
    "pad_ps_triangle": {
        "fr": "Triangle",
        "en": "Triangle",
        "es": "Triángulo",
        "de": "Dreieck",
        "it": "Triangolo",
        "pt": "Triângulo",
        "nl": "Driehoek",
        "pl": "Trójkąt",
        "tr": "Üçgen",
        "sv": "Triangel",
        "no": "Trekant",
        "da": "Trekant",
        "ru": "Треугольник",
    },
    "kb_pad_wait_text": {
        "fr": "Appuie sur un bouton pour l'ajouter ou le retirer",
        "en": "Press a button to add or remove it",
        "es": "Pulsa un botón para añadirlo o quitarlo",
        "de": "Drücke einen Knopf, um ihn hinzuzufügen oder zu entfernen",
        "it": "Premi un pulsante per aggiungerlo o toglierlo",
        "pt": "Carrega num botão para o juntar ou retirar",
        "nl": "Druk op een knop om hem toe te voegen of te verwijderen",
        "pl": "Naciśnij przycisk, aby go dodać lub usunąć",
        "tr": "Eklemek veya kaldırmak için bir düğmeye bas",
        "sv": "Tryck på en knapp för att lägga till eller ta bort den",
        "no": "Trykk på en knapp for å legge den til eller fjerne den",
        "da": "Tryk på en knap for at tilføje eller fjerne den",
        "ru": "Нажми кнопку, чтобы добавить или убрать её",
    },
    "kb_pad_wait_done": {
        "fr": "Croix, Entrée ou Échap : terminé",
        "en": "D-pad, Enter or Esc: done",
        "es": "Cruceta, Intro o Esc: listo",
        "de": "Steuerkreuz, Enter oder Esc: fertig",
        "it": "Croce, Invio o Esc: fatto",
        "pt": "Cruzeta, Enter ou Esc: concluído",
        "nl": "D-pad, Enter of Esc: klaar",
        "pl": "Krzyżak, Enter lub Esc: gotowe",
        "tr": "Yön tuşları, Enter veya Esc: bitti",
        "sv": "Styrkors, Enter eller Esc: klart",
        "no": "Styrekors, Enter eller Esc: ferdig",
        "da": "Retningskors, Enter eller Esc: færdig",
        "ru": "Крестовина, Enter или Esc: готово",
    },
    "kb_pad_wait_timeout": {
        "fr": "Fin automatique dans {n} s",
        "en": "Ends by itself in {n} s",
        "es": "Termina solo en {n} s",
        "de": "Endet automatisch in {n} s",
        "it": "Termina da solo tra {n} s",
        "pt": "Termina sozinho em {n} s",
        "nl": "Stopt vanzelf over {n} s",
        "pl": "Koniec automatycznie za {n} s",
        "tr": "{n} sn sonra kendiliğinden biter",
        "sv": "Slutar av sig själv om {n} s",
        "no": "Avsluttes automatisk om {n} s",
        "da": "Slutter af sig selv om {n} s",
        "ru": "Завершится сам через {n} с",
    },
    "kb_flash_pad_taken": {
        "fr": "Bouton repris à « {action} ».",
        "en": "Button taken from \"{action}\".",
        "es": "Botón quitado a «{action}».",
        "de": "Knopf von „{action}“ übernommen.",
        "it": "Pulsante tolto a «{action}».",
        "pt": "Botão retirado a «{action}».",
        "nl": "Knop overgenomen van \"{action}\".",
        "pl": "Przycisk zabrany akcji „{action}”.",
        "tr": "Düğme \"{action}\" eyleminden alındı.",
        "sv": "Knappen togs från ”{action}”.",
        "no": "Knappen ble tatt fra «{action}».",
        "da": "Knappen blev taget fra »{action}«.",
        "ru": "Кнопка забрана у действия «{action}».",
    },
    "kb_flash_pad_refused": {
        "fr": "Refusé : chaque action garde de 1 à 4 boutons.",
        "en": "Refused: every action keeps 1 to 4 buttons.",
        "es": "Rechazado: cada acción conserva de 1 a 4 botones.",
        "de": "Abgelehnt: Jede Aktion behält 1 bis 4 Knöpfe.",
        "it": "Rifiutato: ogni azione mantiene da 1 a 4 pulsanti.",
        "pt": "Recusado: cada ação mantém de 1 a 4 botões.",
        "nl": "Geweigerd: elke actie houdt 1 tot 4 knoppen.",
        "pl": "Odrzucono: każda akcja zachowuje od 1 do 4 przycisków.",
        "tr": "Reddedildi: her eylem 1 ila 4 düğme tutar.",
        "sv": "Nekat: varje handling behåller 1 till 4 knappar.",
        "no": "Avvist: hver handling beholder 1 til 4 knapper.",
        "da": "Afvist: hver handling beholder 1 til 4 knapper.",
        "ru": "Отказано: у каждого действия от 1 до 4 кнопок.",
    },
    "kb_flash_pad_pause": {
        "fr": "A, B, LB et RB servent aux menus : choisis un autre bouton.",
        "en": "A, B, LB and RB run the menus: pick another button.",
        "es": "A, B, LB y RB sirven para los menús: elige otro botón.",
        "de": "A, B, LB und RB steuern die Menüs: wähle einen anderen Knopf.",
        "it": "A, B, LB e RB servono per i menu: scegli un altro pulsante.",
        "pt": "A, B, LB e RB servem para os menus: escolhe outro botão.",
        "nl": "A, B, LB en RB bedienen de menu's: kies een andere knop.",
        "pl": "A, B, LB i RB obsługują menu: wybierz inny przycisk.",
        "tr": "A, B, LB ve RB menüler için kullanılır: başka bir düğme seç.",
        "sv": "A, B, LB och RB styr menyerna: välj en annan knapp.",
        "no": "A, B, LB og RB styrer menyene: velg en annen knapp.",
        "da": "A, B, LB og RB styrer menuerne: vælg en anden knap.",
        "ru": "A, B, LB и RB управляют меню: выбери другую кнопку.",
    },
    "kb_flash_no_pad": {
        "fr": "Aucune manette détectée : branches-en une.",
        "en": "No gamepad detected: plug one in.",
        "es": "Ningún mando detectado: conecta uno.",
        "de": "Kein Gamepad erkannt: schließe eines an.",
        "it": "Nessun controller rilevato: collegane uno.",
        "pt": "Nenhum comando detetado: liga um.",
        "nl": "Geen controller gedetecteerd: sluit er een aan.",
        "pl": "Nie wykryto pada: podłącz jeden.",
        "tr": "Oyun kolu algılanmadı: bir tane tak.",
        "sv": "Ingen handkontroll upptäckt: anslut en.",
        "no": "Ingen kontroller oppdaget: koble til en.",
        "da": "Ingen controller registreret: tilslut en.",
        "ru": "Геймпад не найден: подключи его.",
    },
    "hint_done": {
        "fr": "Terminé",
        "en": "Done",
        "es": "Listo",
        "de": "Fertig",
        "it": "Fatto",
        "pt": "Concluído",
        "nl": "Klaar",
        "pl": "Gotowe",
        "tr": "Bitti",
        "sv": "Klart",
        "no": "Ferdig",
        "da": "Færdig",
        "ru": "Готово",
    },
    "hint_pad_place": {
        "fr": "Manette",
        "en": "Gamepad",
        "es": "Mando",
        "de": "Gamepad",
        "it": "Controller",
        "pt": "Comando",
        "nl": "Controller",
        "pl": "Pad",
        "tr": "Kol",
        "sv": "Handkontroll",
        "no": "Kontroller",
        "da": "Controller",
        "ru": "Геймпад",
    },
    "kb_reset_text_pad": {
        "fr": "{what} retrouve ses boutons d'origine. Tes autres réglages ne changent pas.",
        "en": "{what} gets its original buttons back. Your other settings stay as they are.",
        "es": "{what} recupera sus botones originales. Los demás ajustes no cambian.",
        "de": "{what} erhält die ursprünglichen Knöpfe zurück. Deine anderen Einstellungen bleiben unverändert.",
        "it": "{what} riprende i pulsanti originali. Le altre impostazioni non cambiano.",
        "pt": "{what} recupera os botões originais. As outras definições não mudam.",
        "nl": "{what} krijgt de oorspronkelijke knoppen terug. Je andere instellingen blijven zoals ze zijn.",
        "pl": "{what} odzyskuje oryginalne przyciski. Pozostałe ustawienia się nie zmieniają.",
        "tr": "{what} orijinal düğmelerine geri döner. Diğer ayarların değişmez.",
        "sv": "{what} får tillbaka sina ursprungliga knappar. Dina andra inställningar ändras inte.",
        "no": "{what} får tilbake de opprinnelige knappene. De andre innstillingene dine endres ikke.",
        "da": "{what} får de oprindelige knapper tilbage. Dine andre indstillinger ændres ikke.",
        "ru": "{what} получает исходные кнопки. Остальные настройки не меняются.",
    },
    "kb_pad_all": {
        "fr": "Toutes les manettes",
        "en": "All the gamepads",
        "es": "Todos los mandos",
        "de": "Alle Gamepads",
        "it": "Tutti i controller",
        "pt": "Todos os comandos",
        "nl": "Alle controllers",
        "pl": "Wszystkie pady",
        "tr": "Tüm oyun kolları",
        "sv": "Alla handkontroller",
        "no": "Alle kontrollere",
        "da": "Alle controllere",
        "ru": "Все геймпады",
    },
    "kb_pad_footer": {
        "fr": "Appuie sur un bouton d'une manette : son onglet s'allume. « Valeurs par défaut » remet la manette affichée.",
        "en": "Press a button on a gamepad: its tab lights up. \"Default settings\" restores the gamepad shown.",
        "es": "Pulsa un botón de un mando: su pestaña se enciende. «Valores por defecto» restablece el mando mostrado.",
        "de": "Drücke einen Knopf an einem Gamepad: sein Reiter leuchtet auf. „Standardwerte“ setzt das angezeigte Gamepad zurück.",
        "it": "Premi un pulsante di un controller: la sua scheda si accende. «Valori predefiniti» ripristina il controller mostrato.",
        "pt": "Carrega num botão de um comando: o separador acende-se. «Valores predefinidos» repõe o comando mostrado.",
        "nl": "Druk op een knop van een controller: zijn tabblad licht op. „Standaardwaarden” herstelt de getoonde controller.",
        "pl": "Naciśnij przycisk na padzie: jego karta się zaświeci. „Wartości domyślne” przywracają wyświetlany pad.",
        "tr": "Bir oyun kolunun düğmesine bas: sekmesi yanar. „Varsayılanlar” gösterilen kolu sıfırlar.",
        "sv": "Tryck på en knapp på en handkontroll: dess flik tänds. ”Standardvärden” återställer den visade handkontrollen.",
        "no": "Trykk på en knapp på en kontroller: fanen lyser opp. «Standardverdier» tilbakestiller kontrolleren som vises.",
        "da": "Tryk på en knap på en controller: dens fane lyser op. »Standardværdier« gendanner den viste controller.",
        "ru": "Нажми кнопку на геймпаде: его вкладка загорится. «Значения по умолчанию» сбрасывают показанный геймпад.",
    },
    "kb_pad_footer_shared": {
        "fr": "Les réglages valent pour toutes les manettes. « Valeurs par défaut » les remet tous.",
        "en": "The settings apply to every gamepad. \"Default settings\" restores them all.",
        "es": "Los ajustes valen para todos los mandos. «Valores por defecto» los restablece todos.",
        "de": "Die Einstellungen gelten für alle Gamepads. „Standardwerte“ setzt sie alle zurück.",
        "it": "Le impostazioni valgono per tutti i controller. «Valori predefiniti» le ripristina tutte.",
        "pt": "As definições valem para todos os comandos. «Valores predefinidos» repõe-nas todas.",
        "nl": "De instellingen gelden voor alle controllers. „Standaardwaarden” herstelt ze allemaal.",
        "pl": "Ustawienia dotyczą wszystkich padów. „Wartości domyślne” przywracają je wszystkie.",
        "tr": "Ayarlar tüm oyun kolları için geçerlidir. „Varsayılanlar” hepsini sıfırlar.",
        "sv": "Inställningarna gäller alla handkontroller. ”Standardvärden” återställer dem alla.",
        "no": "Innstillingene gjelder alle kontrollere. «Standardverdier» tilbakestiller dem alle.",
        "da": "Indstillingerne gælder alle controllere. »Standardværdier« gendanner dem alle.",
        "ru": "Настройки действуют для всех геймпадов. «Значения по умолчанию» сбрасывают их все.",
    },

    "ingame_now": {
        "fr": "Piste choisie :",
        "en": "Chosen track:",
        "es": "Pista elegida:",
        "de": "Gewählter Titel:",
        "it": "Traccia scelta:",
        "pt": "Faixa escolhida:",
        "nl": "Gekozen track:",
        "pl": "Wybrany utwór:",
        "tr": "Seçilen parça:",
        "sv": "Valt spår:",
        "no": "Valgt spor:",
        "da": "Valgt spor:",
        "ru": "Выбранный трек:",
    },

    "story_item_missed": {
        "fr": "{name} non récupéré : ni gain ni perte. La mission est reproposée.",
        "en": "{name} not caught: nothing gained, nothing lost. The mission is offered again.",
        "es": "{name} no recogido: ni ganas ni pierdes nada. La misión se ofrece de nuevo.",
        "de": "{name} nicht eingesammelt: nichts gewonnen, nichts verloren. Die Mission wird erneut angeboten.",
        "it": "{name} non raccolto: niente guadagnato, niente perso. La missione viene riproposta.",
        "pt": "{name} não apanhado: nada ganho, nada perdido. A missão é proposta de novo.",
        "nl": "{name} niet opgepakt: niets gewonnen, niets verloren. De missie wordt opnieuw aangeboden.",
        "pl": "{name} nie złapany: nic nie zyskujesz ani nie tracisz. Misja jest ponownie dostępna.",
        "tr": "{name} alınmadı: ne kazanç ne kayıp. Görev yeniden önerilir.",
        "sv": "{name} inte fångad: inget vunnet, inget förlorat. Uppdraget erbjuds igen.",
        "no": "{name} ikke fanget: ingenting vunnet, ingenting tapt. Oppdraget tilbys på nytt.",
        "da": "{name} ikke fanget: intet vundet, intet tabt. Missionen tilbydes igen.",
        "ru": "{name}: не подобрано, ничего не получено и не потеряно. Миссия предлагается снова.",
    },

    "pause": {
        "fr": "PAUSE", "en": "PAUSE", "es": "PAUSA", "de": "PAUSE", "it": "PAUSA",
        "pt": "PAUSA", "nl": "PAUZE", "pl": "PAUZA", "tr": "DURAKLAT", "sv": "PAUS",
        "no": "PAUSE", "da": "PAUSE", "ru": "ПАУЗА",
    },
    "resume": {
        "fr": "REPRENDRE", "en": "RESUME", "es": "CONTINUAR", "de": "FORTSETZEN", "it": "RIPRENDI",
        "pt": "CONTINUAR", "nl": "HERVATTEN", "pl": "WZNÓW", "tr": "DEVAM", "sv": "FORTSÄTT",
        "no": "FORTSETT", "da": "FORTSÆT", "ru": "ПРОДОЛЖИТЬ",
    },
    # the "Help / Controls" row of the pause menu
    "pause_help": {
        "fr": "AIDE / COMMANDES", "en": "HELP / CONTROLS", "es": "AYUDA / CONTROLES", "de": "HILFE / STEUERUNG",
        "it": "AIUTO / COMANDI", "pt": "AJUDA / COMANDOS", "nl": "HULP / BESTURING", "pl": "POMOC / STEROWANIE",
        "tr": "YARDIM / KONTROLLER", "sv": "HJÄLP / KONTROLLER", "no": "HJELP / KONTROLLER", "da": "HJÆLP / STYRING",
        "ru": "ПОМОЩЬ / УПРАВЛЕНИЕ",
    },
    "pause_abandon": {
        "fr": "ABANDONNER LA MISSION", "en": "ABANDON MISSION", "es": "ABANDONAR LA MISIÓN",
        "de": "MISSION ABBRECHEN", "it": "ABBANDONA LA MISSIONE", "pt": "ABANDONAR A MISSÃO",
        "nl": "MISSIE STOPPEN", "pl": "PORZUĆ MISJĘ", "tr": "GÖREVİ BIRAK",
        "sv": "AVBRYT UPPDRAGET", "no": "AVBRYT OPPDRAGET", "da": "OPGIV MISSIONEN",
        "ru": "ПРЕРВАТЬ МИССИЮ",
    },
    "abandon_title": {
        "fr": "ABANDONNER ?", "en": "ABANDON?", "es": "¿ABANDONAR?",
        "de": "ABBRECHEN?", "it": "ABBANDONARE?", "pt": "ABANDONAR?",
        "nl": "STOPPEN?", "pl": "PORZUCIĆ?", "tr": "BIRAKILSIN MI?",
        "sv": "AVBRYTA?", "no": "AVBRYTE?", "da": "OPGIVE?",
        "ru": "ПРЕРВАТЬ?",
    },
    "abandon_q": {
        "fr": "Retour au hangar, sans gain ni perte.", "en": "Back to the hangar, nothing gained or lost.",
        "es": "Vuelves al hangar, sin ganar ni perder nada.", "de": "Zurück zum Hangar, ohne Gewinn und ohne Verlust.",
        "it": "Torni all'hangar, senza guadagni né perdite.", "pt": "Voltas ao hangar, sem ganhos nem perdas.",
        "nl": "Terug naar de hangar, zonder winst of verlies.", "pl": "Powrót do hangaru, bez zysków i strat.",
        "tr": "Hangara dönersin, kazanç da kayıp da yok.", "sv": "Tillbaka till hangaren, utan vinst eller förlust.",
        "no": "Tilbake til hangaren, uten gevinst eller tap.", "da": "Tilbage til hangaren, uden gevinst eller tab.",
        "ru": "Возврат в ангар, без выигрыша и потерь.",
    },
    "quit_run": {
        "fr": "QUITTER LA PARTIE", "en": "QUIT RUN", "es": "SALIR DE LA PARTIDA",
        "de": "SPIEL BEENDEN", "it": "ESCI DALLA PARTITA", "pt": "SAIR DA PARTIDA",
        "nl": "SPEL VERLATEN", "pl": "OPUŚĆ ROZGRYWKĘ", "tr": "OYUNDAN ÇIK",
        "sv": "AVSLUTA OMGÅNG", "no": "AVSLUTT RUNDE", "da": "AFSLUT SPIL",
        "ru": "ВЫЙТИ ИЗ ИГРЫ",
    },
    "quit_game": {
        "fr": "QUITTER", "en": "QUIT", "es": "SALIR", "de": "BEENDEN", "it": "ESCI",
        "pt": "SAIR", "nl": "AFSLUITEN", "pl": "WYJŚCIE", "tr": "ÇIKIŞ", "sv": "AVSLUTA",
        "no": "AVSLUTT", "da": "AFSLUT", "ru": "ВЫХОД",
    },
    "quit_game_q": {
        "fr": "Fermer le jeu ?", "en": "Close the game ?", "es": "¿Cerrar el juego?",
        "de": "Spiel schließen?", "it": "Chiudere il gioco?", "pt": "Fechar o jogo?",
        "nl": "Spel afsluiten?", "pl": "Zamknąć grę?", "tr": "Oyun kapatılsın mı?",
        "sv": "Stäng spelet?", "no": "Lukke spillet?", "da": "Luk spillet?",
        "ru": "Закрыть игру?",
    },
    "yes_u": {
        "fr": "OUI", "en": "YES", "es": "SÍ", "de": "JA", "it": "SÌ", "pt": "SIM",
        "nl": "JA", "pl": "TAK", "tr": "EVET", "sv": "JA", "no": "JA", "da": "JA", "ru": "ДА",
    },
    "no_u": {
        "fr": "NON", "en": "NO", "es": "NO", "de": "NEIN", "it": "NO", "pt": "NÃO",
        "nl": "NEE", "pl": "NIE", "tr": "HAYIR", "sv": "NEJ", "no": "NEI", "da": "NEJ", "ru": "НЕТ",
    },
    # HUD
    "map_target": {
        "fr": "OBJECTIF · {n} ASTÉROÏDES", "en": "TARGET · {n} ASTEROIDS",
        "es": "OBJETIVO · {n} ASTEROIDES", "de": "ZIEL · {n} ASTEROIDEN",
        "it": "OBIETTIVO · {n} ASTEROIDI", "pt": "ALVO · {n} ASTEROIDES",
        "nl": "DOEL · {n} ASTEROÏDEN", "pl": "CEL · {n} ASTEROID",
        "tr": "HEDEF · {n} ASTEROİT", "sv": "MÅL · {n} ASTEROIDER",
        "no": "MÅL · {n} ASTEROIDER", "da": "MÅL · {n} ASTEROIDER", "ru": "ЦЕЛЬ · {n} АСТЕРОИДОВ",
    },
    "map_levels": {
        "fr": "NIVEAUX · {n}", "en": "LEVELS · {n}", "es": "NIVELES · {n}",
        "de": "LEVEL · {n}", "it": "LIVELLI · {n}", "pt": "NÍVEIS · {n}",
        "nl": "LEVELS · {n}", "pl": "POZIOMY · {n}", "tr": "BÖLÜMLER · {n}",
        "sv": "BANOR · {n}", "no": "BANER · {n}", "da": "BANER · {n}", "ru": "УРОВНИ · {n}",
    },
    "map_waves": {
        "fr": "VAGUES · {n}", "en": "WAVES · {n}", "es": "OLEADAS · {n}",
        "de": "WELLEN · {n}", "it": "ONDATE · {n}", "pt": "ONDAS · {n}",
        "nl": "GOLVEN · {n}", "pl": "FALE · {n}", "tr": "DALGALAR · {n}",
        "sv": "VÅGOR · {n}", "no": "BØLGER · {n}", "da": "BØLGER · {n}", "ru": "ВОЛНЫ · {n}",
    },
    "boss_alert": {
        "fr": "ALERTE BOSS", "en": "BOSS ALERT", "es": "ALERTA DE JEFE",
        "de": "BOSS-ALARM", "it": "ALLARME BOSS", "pt": "ALERTA DE CHEFE",
        "nl": "BAASALARM", "pl": "ALARM BOSSA", "tr": "BOSS ALARMI",
        "sv": "BOSSLARM", "no": "BOSSALARM", "da": "BOSSALARM",
        "ru": "ВНИМАНИЕ, БОСС!",
    },
    "boss_defeated": {
        "fr": "BOSS VAINCU", "en": "BOSS DEFEATED", "es": "JEFE DERROTADO",
        "de": "BOSS BESIEGT", "it": "BOSS SCONFITTO", "pt": "CHEFE DERROTADO",
        "nl": "BAAS VERSLAGEN", "pl": "BOSS POKONANY", "tr": "BOSS YENİLDİ",
        "sv": "BOSS BESEGRAD", "no": "BOSS BESEIRET", "da": "BOSS BESEJRET",
        "ru": "БОСС ПОВЕРЖЕН",
    },
    "mission_complete": {
        "fr": "MISSION RÉUSSIE", "en": "MISSION COMPLETE", "es": "MISIÓN CUMPLIDA",
        "de": "MISSION ERFÜLLT", "it": "MISSIONE COMPIUTA", "pt": "MISSÃO CUMPRIDA",
        "nl": "MISSIE VOLTOOID", "pl": "MISJA WYKONANA", "tr": "GÖREV TAMAM",
        "sv": "UPPDRAG KLART", "no": "OPPDRAG FULLFØRT", "da": "MISSION FULDFØRT",
        "ru": "МИССИЯ ВЫПОЛНЕНА",
    },
    "wave_complete": {
        "fr": "VAGUE REPOUSSÉE", "en": "WAVE CLEARED", "es": "OLEADA SUPERADA",
        "de": "WELLE ABGEWEHRT", "it": "ONDATA RESPINTA", "pt": "ONDA SUPERADA",
        "nl": "GOLF AFGESLAGEN", "pl": "FALA ODPARTA", "tr": "DALGA PÜSKÜRTÜLDÜ",
        "sv": "VÅG AVKLARAD", "no": "BØLGE SLÅTT TILBAKE", "da": "BØLGE AFVÆRGET",
        "ru": "ВОЛНА ОТБИТА",
    },
    "stage_complete": {
        "fr": "NIVEAU TERMINÉ", "en": "STAGE CLEAR", "es": "FASE SUPERADA",
        "de": "LEVEL GESCHAFFT", "it": "LIVELLO COMPLETATO", "pt": "FASE CONCLUÍDA",
        "nl": "LEVEL VOLTOOID", "pl": "ETAP UKOŃCZONY", "tr": "BÖLÜM TAMAMLANDI",
        "sv": "BANA AVKLARAD", "no": "BANE FULLFØRT", "da": "BANE KLARET",
        "ru": "ЭТАП ПРОЙДЕН",
    },
    "stage": {
        "fr": "STAGE", "en": "STAGE", "es": "FASE", "de": "STAGE", "it": "LIVELLO",
        "pt": "FASE", "nl": "STAGE", "pl": "ETAP", "tr": "AŞAMA", "sv": "BANA",
        "no": "BANE", "da": "BANE", "ru": "ЭТАП",
    },
    "lives_inf": {
        "fr": "VIES : ∞", "en": "LIVES : ∞", "es": "VIDAS : ∞", "de": "LEBEN : ∞",
        "it": "VITE : ∞", "pt": "VIDAS : ∞", "nl": "LEVENS : ∞", "pl": "ŻYCIA : ∞",
        "tr": "CAN : ∞", "sv": "LIV : ∞", "no": "LIV : ∞", "da": "LIV : ∞", "ru": "ЖИЗНИ : ∞",
    },
    "one_up": {
        "fr": "1UP !", "en": "1UP !", "es": "1UP !", "de": "1UP !", "it": "1UP !",
        "pt": "1UP !", "nl": "1UP !", "pl": "1UP !", "tr": "1UP !", "sv": "1UP !",
        "no": "1UP !", "da": "1UP !", "ru": "1UP !",
    },
    "press_any": {
        "fr": "Appuie sur une touche / un bouton  —  Retour",
        "en": "Press any key / button  —  Back",
        "es": "Pulsa una tecla / botón  —  Volver",
        "de": "Taste / Knopf drücken  —  Zurück",
        "it": "Premi un tasto / pulsante  —  Indietro",
        "pt": "Prima uma tecla / botão  —  Voltar",
        "nl": "Druk op een toets / knop  —  Terug",
        "pl": "Naciśnij klawisz / przycisk  —  Wstecz",
        "tr": "Bir tuşa / düğmeye bas  —  Geri",
        "sv": "Tryck på en tangent / knapp  —  Tillbaka",
        "no": "Trykk en tast / knapp  —  Tilbake",
        "da": "Tryk på en tast / knap  —  Tilbage",
        "ru": "Нажми клавишу / кнопку  —  Назад",
    },
    "new_record": {
        "fr": "NOUVEAU RECORD", "en": "NEW RECORD", "es": "NUEVO RÉCORD", "de": "NEUER REKORD",
        "it": "NUOVO RECORD", "pt": "NOVO RECORDE", "nl": "NIEUW RECORD", "pl": "NOWY REKORD",
        "tr": "YENİ REKOR", "sv": "NYTT REKORD", "no": "NY REKORD", "da": "NY REKORD",
        "ru": "НОВЫЙ РЕКОРД",
    },
    "score_label": {
        "fr": "Score", "en": "Score", "es": "Puntuación", "de": "Punktzahl", "it": "Punteggio",
        "pt": "Pontuação", "nl": "Score", "pl": "Wynik", "tr": "Skor", "sv": "Poäng",
        "no": "Poeng", "da": "Score", "ru": "Счёт",
    },
    "your_score": {
        "fr": "Ton score", "en": "Your score", "es": "Tu puntuación", "de": "Dein Score",
        "it": "Il tuo punteggio", "pt": "A tua pontuação", "nl": "Jouw score", "pl": "Twój wynik",
        "tr": "Skorun", "sv": "Din poäng", "no": "Din poengsum", "da": "Din score",
        "ru": "Твой счёт",
    },
    "your_scores": {
        "fr": "Vos scores", "en": "Your scores", "es": "Vuestras puntuaciones", "de": "Eure Scores",
        "it": "I vostri punteggi", "pt": "As vossas pontuações", "nl": "Jullie scores",
        "pl": "Wasze wyniki", "tr": "Skorlarınız", "sv": "Era poäng", "no": "Dine poengsummer",
        "da": "Jeres score", "ru": "Ваши очки",
    },
    "enter_initials_hint": {
        "fr": "Entre tes initiales", "en": "Enter your initials", "es": "Introduce tus iniciales",
        "de": "Initialen eingeben", "it": "Inserisci le iniziali", "pt": "Introduz as iniciais",
        "nl": "Voer je initialen in", "pl": "Wpisz inicjały", "tr": "Baş harflerini gir",
        "sv": "Ange dina initialer", "no": "Skriv inn initialer", "da": "Indtast initialer",
        "ru": "Введите инициалы",
    },

    "demo": {
        "fr": "DÉMO", "en": "DEMO", "es": "DEMO", "de": "DEMO", "it": "DEMO",
        "pt": "DEMO", "nl": "DEMO", "pl": "DEMO", "tr": "DEMO", "sv": "DEMO",
        "no": "DEMO", "da": "DEMO", "ru": "ДЕМО",
    },
    "cheat_active": {
        "fr": "Cheat actif", "en": "Cheat active", "es": "Truco activo", "de": "Cheat aktiv",
        "it": "Cheat attivo", "pt": "Cheat ativo", "nl": "Cheat actief", "pl": "Cheat aktywny",
        "tr": "Hile aktif", "sv": "Fusk aktivt", "no": "Juks aktiv", "da": "Snyd aktiv",
        "ru": "Чит активен",
    },
    "cheat_live": {
        "fr": "VIES INFINIES", "en": "INFINITE LIVES", "es": "VIDAS INFINITAS",
        "de": "UNENDLICHE LEBEN", "it": "VITE INFINITE", "pt": "VIDAS INFINITAS",
        "nl": "ONEINDIGE LEVENS", "pl": "NIESKOŃCZONE ŻYCIA", "tr": "SINIRSIZ CAN",
        "sv": "OÄNDLIGA LIV", "no": "UENDELIGE LIV", "da": "UENDELIGE LIV",
        "ru": "БЕСКОНЕЧНЫЕ ЖИЗНИ",
    },
    "cheat_phen": {
        "fr": "PHENIX MAX", "en": "PHENIX MAX", "es": "PHENIX MAX", "de": "PHENIX MAX",
        "it": "PHENIX MAX", "pt": "PHENIX MAX", "nl": "PHENIX MAX", "pl": "PHENIX MAX",
        "tr": "PHENIX MAX", "sv": "PHENIX MAX", "no": "PHENIX MAX", "da": "PHENIX MAX",
        "ru": "PHENIX MAX",
    },
    "cheat_stage": {
        "fr": "STAGE {n}", "en": "STAGE {n}", "es": "FASE {n}", "de": "STAGE {n}",
        "it": "LIVELLO {n}", "pt": "FASE {n}", "nl": "STAGE {n}", "pl": "ETAP {n}",
        "tr": "AŞAMA {n}", "sv": "BANA {n}", "no": "BANE {n}", "da": "BANE {n}",
        "ru": "ЭТАП {n}",
    },

}

# Help screen blocks (list of lines per lang would be huge — store as multiline keys)
# Help bar at the bottom of the menus (src/hint_bar.py) and the gamepad notice. Order of the languages:
# fr, en, es, de, it, pt, nl, pl, tr, sv, no, da, ru (the order of LANGS).
_MENU_HINTS = {
    "hint_key_enter": ("ENTRÉE", "ENTER", "ENTER", "ENTER", "INVIO", "ENTER", "ENTER", "ENTER", "ENTER",
                       "ENTER", "ENTER", "ENTER", "ENTER"),
    "hint_key_esc": ("ÉCHAP", "ESC", "ESC", "ESC", "ESC", "ESC", "ESC", "ESC", "ESC", "ESC", "ESC", "ESC", "ESC"),
    "hint_nav": ("Naviguer", "Navigate", "Navegar", "Navigieren", "Naviga", "Navegar", "Navigeren", "Nawigacja",
                 "Gezin", "Navigera", "Naviger", "Naviger", "Навигация"),
    "hint_choose": ("Choisir", "Choose", "Elegir", "Wählen", "Scegli", "Escolher", "Kiezen", "Wybierz", "Seç",
                    "Välj", "Velg", "Vælg", "Выбор"),
    "hint_change": ("Changer", "Change", "Cambiar", "Ändern", "Cambia", "Mudar", "Wijzigen", "Zmień", "Değiştir",
                    "Ändra", "Endre", "Skift", "Изменить"),
    "hint_set": ("Régler", "Adjust", "Ajustar", "Einstellen", "Regola", "Ajustar", "Instellen", "Ustaw", "Ayarla",
                 "Justera", "Juster", "Justér", "Настроить"),
    "hint_ok": ("Valider", "Confirm", "Confirmar", "Bestätigen", "Conferma", "Confirmar", "Bevestigen", "Zatwierdź",
                "Onayla", "Bekräfta", "Bekreft", "Bekræft", "ОК"),
    "hint_back": ("Retour", "Back", "Volver", "Zurück", "Indietro", "Voltar", "Terug", "Wróć", "Geri", "Tillbaka",
                  "Tilbake", "Tilbage", "Назад"),
    "hint_quit": ("Quitter", "Quit", "Salir", "Beenden", "Esci", "Sair", "Afsluiten", "Wyjdź", "Çık", "Avsluta",
                  "Avslutt", "Afslut", "Выход"),
    "hint_cancel": ("Annuler", "Cancel", "Cancelar", "Abbrechen", "Annulla", "Cancelar", "Annuleren", "Anuluj",
                    "İptal", "Avbryt", "Avbryt", "Annullér", "Отмена"),
    "hint_resume": ("Reprendre", "Resume", "Reanudar", "Weiter", "Riprendi", "Retomar", "Hervatten", "Wznów",
                    "Devam", "Fortsätt", "Fortsett", "Fortsæt", "Продолжить"),
    "hint_play": ("Lecture", "Play", "Reproducir", "Abspielen", "Riproduci", "Tocar", "Afspelen", "Odtwórz", "Çal",
                  "Spela", "Spill av", "Afspil", "Играть"),
    "hint_stop": ("Arrêter", "Stop", "Detener", "Stopp", "Ferma", "Parar", "Stoppen", "Zatrzymaj", "Durdur",
                  "Stoppa", "Stopp", "Stop", "Стоп"),
    "hint_launch": ("Lancer", "Launch", "Iniciar", "Starten", "Avvia", "Iniciar", "Starten", "Uruchom", "Başlat",
                    "Starta", "Start", "Start", "Запуск"),
    "hint_colour": ("Couleur", "Colour", "Color", "Farbe", "Colore", "Cor", "Kleur", "Kolor", "Renk", "Färg",
                    "Farge", "Farve", "Цвет"),
    "hint_letter": ("Lettre", "Letter", "Letra", "Buchstabe", "Lettera", "Letra", "Letter", "Litera", "Harf",
                    "Bokstav", "Bokstav", "Bogstav", "Буква"),
    "hint_position": ("Position", "Position", "Posición", "Position", "Posizione", "Posição", "Positie", "Pozycja",
                      "Konum", "Position", "Posisjon", "Position", "Позиция"),
    "hint_menu": ("Menu", "Menu", "Menú", "Menü", "Menu", "Menu", "Menu", "Menu", "Menü", "Meny", "Meny", "Menu",
                  "Меню"),
    "hint_any_key": ("Une touche : retour", "Any key: back", "Cualquier tecla: volver", "Beliebige Taste: zurück",
                     "Un tasto: indietro", "Qualquer tecla: voltar", "Willekeurige toets: terug",
                     "Dowolny klawisz: wróć", "Herhangi bir tuş: geri", "Valfri knapp: tillbaka",
                     "Hvilken som helst tast: tilbake", "Vilkårlig tast: tilbage", "Любая клавиша: назад"),
    "hint_scores": ("Scores", "Scores", "Récords", "Bestenliste", "Punteggi", "Recordes", "Scores", "Wyniki",
                    "Skorlar", "Topplista", "Poeng", "Point", "Рекорды"),
    "hint_feats": ("Hauts faits", "Achievements", "Logros", "Erfolge", "Obiettivi", "Conquistas", "Prestaties",
                   "Osiągnięcia", "Başarımlar", "Prestationer", "Prestasjoner", "Præstationer", "Достижения"),
    "hint_jukebox": ("Jukebox", "Jukebox", "Jukebox", "Jukebox", "Jukebox", "Jukebox", "Jukebox", "Szafa grająca",
                     "Müzik kutusu", "Jukebox", "Jukeboks", "Jukeboks", "Музыкальный автомат"),
    # the Adventure (same bar)
    "hint_tab": ("Onglet", "Tab", "Pestaña", "Reiter", "Scheda", "Separador", "Tabblad", "Karta", "Sekme", "Flik",
                 "Fane", "Fane", "Вкладка"),
    "hint_workshop": ("Atelier", "Workshop", "Taller", "Werkstatt", "Officina", "Oficina", "Werkplaats", "Warsztat",
                      "Atölye", "Verkstad", "Verksted", "Værksted", "Мастерская"),
    "hint_hull": ("Vaisseau", "Ship", "Nave", "Schiff", "Nave", "Nave", "Schip", "Statek", "Gemi", "Skepp", "Skip",
                  "Skib", "Корабль"),
    "hint_buy": ("Acheter", "Buy", "Comprar", "Kaufen", "Compra", "Comprar", "Kopen", "Kup", "Satın al", "Köp", "Kjøp",
                 "Køb", "Купить"),
    "hint_open": ("Ouvrir", "Open", "Abrir", "Öffnen", "Apri", "Abrir", "Openen", "Otwórz", "Aç", "Öppna", "Åpne",
                  "Åbn", "Открыть"),
    "hint_replay": ("Revoir", "Watch again", "Volver a ver", "Nochmal ansehen", "Rivedi", "Rever", "Opnieuw bekijken",
                    "Obejrzyj ponownie", "Tekrar izle", "Se igen", "Se igjen", "Se igen", "Пересмотреть"),
    "hint_delete": ("Supprimer", "Delete", "Borrar", "Löschen", "Elimina", "Apagar", "Verwijderen", "Usuń", "Sil",
                    "Radera", "Slett", "Slet", "Удалить"),
    "hint_paint": ("Peindre", "Paint", "Pintar", "Lackieren", "Vernicia", "Pintar", "Schilderen", "Pomaluj", "Boya",
                   "Måla", "Mal", "Mal", "Покрасить"),
    "hint_letters": ("Lettres", "Letters", "Letras", "Buchstaben", "Lettere", "Letras", "Letters", "Litery", "Harfler",
                     "Bokstäver", "Bokstaver", "Bogstaver", "Буквы"),
    "hint_type_name": ("Tape ton nom", "Type your name", "Escribe tu nombre", "Tippe deinen Namen", "Scrivi il tuo nome",
                       "Escreve o teu nome", "Typ je naam", "Wpisz imię", "Adını yaz", "Skriv ditt namn",
                       "Skriv navnet ditt", "Skriv dit navn", "Введи имя"),
    "hint_start": ("Commencer", "Start", "Empezar", "Starten", "Inizia", "Começar", "Beginnen", "Zacznij", "Başla",
                   "Börja", "Start", "Start", "Начать"),
    "hint_next": ("Suite", "Next", "Siguiente", "Weiter", "Avanti", "Seguinte", "Verder", "Dalej", "İleri", "Nästa",
                  "Neste", "Næste", "Далее"),
    "hint_takeoff": ("Décoller", "Take off", "Despegar", "Abheben", "Decolla", "Descolar", "Opstijgen", "Start",
                     "Kalkış", "Lyft", "Ta av", "Let", "Взлёт"),
    "hint_close": ("Fermer", "Close", "Cerrar", "Schließen", "Chiudi", "Fechar", "Sluiten", "Zamknij", "Kapat", "Stäng",
                   "Lukk", "Luk", "Закрыть"),
    "hint_play_addon": ("Jouer (Add-On)", "Play (Add-On)", "Jugar (Add-On)", "Spielen (Add-On)", "Gioca (Add-On)",
                        "Jogar (Add-On)", "Spelen (Add-On)", "Graj (Add-On)", "Oyna (Add-On)", "Spela (Add-On)",
                        "Spill (Add-On)", "Spil (Add-On)", "Играть (Add-On)"),
    "hint_speed": ("Vitesse", "Speed", "Velocidad", "Tempo", "Velocità", "Velocidade", "Snelheid", "Szybkość", "Hız",
                   "Hastighet", "Fart", "Fart", "Скорость"),
    "hint_skip": ("Passer", "Skip", "Saltar", "Überspringen", "Salta", "Saltar", "Overslaan", "Pomiń", "Geç", "Hoppa över",
                  "Hopp over", "Spring over", "Пропустить"),
    # main menu, EXTRAS, arcade game screen, option tabs (src/main_menu.py)
    "extras_title": ("EXTRAS", "EXTRAS", "EXTRAS", "EXTRAS", "EXTRA", "EXTRAS", "EXTRA'S", "DODATKI", "EKSTRALAR",
                     "EXTRA", "EKSTRA", "EKSTRA", "ДОПОЛНИТЕЛЬНО"),
    "extras_help": ("AIDE", "HELP", "AYUDA", "HILFE", "AIUTO", "AJUDA", "HULP", "POMOC", "YARDIM", "HJÄLP", "HJELP",
                    "HJÆLP", "ПОМОЩЬ"),
    "arcade_title": ("PARTIE ARCADE", "ARCADE GAME", "PARTIDA ARCADE", "ARCADE-SPIEL", "PARTITA ARCADE",
                     "PARTIDA ARCADE", "ARCADESPEL", "GRA ARCADE", "ARCADE OYUNU", "ARKADSPEL", "ARKADESPILL",
                     "ARKADESPIL", "АРКАДНАЯ ИГРА"),
    "arcade_ship": ("CHOISIR LE VAISSEAU", "CHOOSE YOUR SHIP", "ELEGIR NAVE", "SCHIFF WÄHLEN", "SCEGLI LA NAVE",
                    "ESCOLHER NAVE", "SCHIP KIEZEN", "WYBIERZ STATEK", "GEMİ SEÇ", "VÄLJ SKEPP", "VELG SKIP",
                    "VÆLG SKIB", "ВЫБРАТЬ КОРАБЛЬ"),
    "opt_tab_game": ("JEU", "GAME", "JUEGO", "SPIEL", "GIOCO", "JOGO", "SPEL", "GRA", "OYUN", "SPEL", "SPILL", "SPIL",
                     "ИГРА"),
    "opt_tab_audio": ("AUDIO", "AUDIO", "AUDIO", "AUDIO", "AUDIO", "ÁUDIO", "AUDIO", "DŹWIĘK", "SES", "LJUD", "LYD",
                      "LYD", "ЗВУК"),
    "opt_tab_display": ("AFFICHAGE", "DISPLAY", "PANTALLA", "ANZEIGE", "SCHERMO", "ECRÃ", "BEELD", "OBRAZ", "EKRAN",
                        "BILD", "SKJERM", "SKÆRM", "ЭКРАН"),
    "opt_tab_advanced": ("AVANCÉ", "ADVANCED", "AVANZADO", "ERWEITERT", "AVANZATE", "AVANÇADO", "GEAVANCEERD",
                         "ZAAWANSOWANE", "GELİŞMİŞ", "AVANCERAT", "AVANSERT", "AVANCERET", "РАСШИРЕННЫЕ"),
    "bezel_fullscreen_only": ("plein écran seulement", "fullscreen only", "solo pantalla completa", "nur Vollbild",
                              "solo schermo intero", "só ecrã inteiro", "alleen volledig scherm", "tylko pełny ekran",
                              "yalnızca tam ekran", "endast helskärm", "kun fullskjerm", "kun fuld skærm",
                              "только полный экран"),
    "hint_page": ("Page", "Page", "Página", "Seite", "Pagina", "Página", "Pagina", "Strona", "Sayfa", "Sida", "Side",
                  "Side", "Страница"),
    "pad_notice_found": ("Manette détectée", "Gamepad detected", "Mando detectado", "Gamepad erkannt",
                         "Controller rilevato", "Comando detetado", "Controller gedetecteerd", "Wykryto pad",
                         "Oyun kolu algılandı", "Handkontroll hittad", "Kontroller oppdaget", "Controller fundet",
                         "Геймпад обнаружен"),
    "pad_notice_on": ("Manette connectée", "Gamepad connected", "Mando conectado", "Gamepad verbunden",
                      "Controller collegato", "Comando ligado", "Controller verbonden", "Pad podłączony",
                      "Oyun kolu bağlandı", "Handkontroll ansluten", "Kontroller tilkoblet", "Controller tilsluttet",
                      "Геймпад подключён"),
    "pad_notice_off": ("Manette débranchée", "Gamepad unplugged", "Mando desconectado", "Gamepad getrennt",
                       "Controller scollegato", "Comando desligado", "Controller losgekoppeld", "Pad odłączony",
                       "Oyun kolu çıkarıldı", "Handkontroll urkopplad", "Kontroller frakoblet", "Controller frakoblet",
                       "Геймпад отключён"),
}
for _k, _texts in _MENU_HINTS.items():
    T[_k] = dict(zip(LANG_CODES, _texts))
T["hint_scores_jukebox"] = {c: T["hint_scores"][c] + " / " + T["hint_jukebox"][c] for c in LANG_CODES}

# The achievements grid and its detail panel (src/achievements_screen.py). Same order of the languages.
_ACH_GRID_TEXTS = {
    "ach_how": ("COMMENT L'OBTENIR", "HOW TO GET IT", "CÓMO CONSEGUIRLO", "SO ERHÄLTST DU ES", "COME OTTENERLO",
                "COMO OBTER", "HOE KRIJG JE HET", "JAK ZDOBYĆ", "NASIL KAZANILIR", "SÅ FÅR DU DEN", "SLIK FÅR DU DEN",
                "SÅDAN FÅR DU DEN", "КАК ПОЛУЧИТЬ"),
    "ach_steps": ("PALIERS", "TIERS", "NIVELES", "STUFEN", "LIVELLI", "NÍVEIS", "NIVEAUS", "POZIOMY", "KADEMELER",
                  "NIVÅER", "NIVÅER", "NIVEAUER", "УРОВНИ"),
    "ach_step_first": ("1er", "1st", "1.º", "1.", "1°", "1.º", "1e", "1.", "1.", "1:a", "1.", "1.", "1-й"),
    "ach_done": ("Débloqué", "Unlocked", "Desbloqueado", "Freigeschaltet", "Sbloccato", "Desbloqueada",
                 "Vrijgespeeld", "Odblokowane", "Açıldı", "Upplåst", "Låst opp", "Låst op", "Открыто"),
    "ach_secret": ("Haut fait secret", "Secret achievement", "Logro secreto", "Geheimer Erfolg", "Obiettivo segreto",
                   "Conquista secreta", "Geheime prestatie", "Sekretne osiągnięcie", "Gizli başarım",
                   "Hemlig prestation", "Hemmelig prestasjon", "Hemmelig præstation", "Секретное достижение"),
    "ach_secret_status": ("Pas encore découvert", "Not found yet", "Aún sin descubrir", "Noch nicht entdeckt",
                          "Non ancora scoperto", "Ainda por descobrir", "Nog niet ontdekt", "Jeszcze nieodkryte",
                          "Henüz keşfedilmedi", "Inte upptäckt än", "Ikke oppdaget ennå", "Ikke opdaget endnu",
                          "Ещё не открыто"),
    "ach_secret_d": (
        "C'est un secret. Continue à jouer : il se dévoilera le jour où tu le débloqueras.",
        "It's a secret. Keep playing: it will reveal itself the day you unlock it.",
        "Es un secreto. Sigue jugando: se revelará el día que lo desbloquees.",
        "Das ist ein Geheimnis. Spiel weiter: Es zeigt sich an dem Tag, an dem du es freischaltest.",
        "È un segreto. Continua a giocare: si svelerà il giorno in cui lo sbloccherai.",
        "É um segredo. Continua a jogar: será revelada no dia em que a desbloqueares.",
        "Het is een geheim. Blijf spelen: het onthult zich op de dag dat je het vrijspeelt.",
        "To sekret. Graj dalej: odsłoni się w dniu, w którym je odblokujesz.",
        "Bu bir sır. Oynamaya devam et: kilidini açtığın gün ortaya çıkacak.",
        "Det är en hemlighet. Fortsätt spela: den avslöjas den dag du låser upp den.",
        "Det er en hemmelighet. Fortsett å spille: den avslører seg den dagen du låser den opp.",
        "Det er en hemmelighed. Bliv ved med at spille: den afslører sig den dag, du låser den op.",
        "Это секрет. Продолжай играть: оно откроется в тот день, когда ты его получишь."),
    "ach_progress_unlock": (
        "Tu en es à {n} sur {goal} pour le débloquer.", "You are at {n} of {goal} to unlock it.",
        "Llevas {n} de {goal} para desbloquearlo.", "Du hast {n} von {goal}, um ihn freizuschalten.",
        "Sei a {n} su {goal} per sbloccarlo.", "Vais em {n} de {goal} para a desbloquear.",
        "Je staat op {n} van {goal} om hem vrij te spelen.", "Masz {n} z {goal}, by je odblokować.",
        "Kilidi açmak için {n} / {goal}.", "Du har {n} av {goal} för att låsa upp den.",
        "Du har {n} av {goal} for å låse den opp.", "Du har {n} af {goal} for at låse den op.",
        "У тебя {n} из {goal} до открытия."),
    "ach_progress_next": (
        "Tu en es à {n}. Prochain palier : {tier}, encore {left}.", "You are at {n}. Next tier: {tier}, {left} to go.",
        "Llevas {n}. Siguiente nivel: {tier}, faltan {left}.", "Du hast {n}. Nächste Stufe: {tier}, noch {left}.",
        "Sei a {n}. Prossimo livello: {tier}, ne mancano {left}.", "Vais em {n}. Próximo nível: {tier}, faltam {left}.",
        "Je staat op {n}. Volgend niveau: {tier}, nog {left}.", "Masz {n}. Następny poziom: {tier}, zostało {left}.",
        "Şu an {n}. Sonraki kademe: {tier}, {left} kaldı.", "Du har {n}. Nästa nivå: {tier}, {left} kvar.",
        "Du har {n}. Neste nivå: {tier}, {left} igjen.", "Du har {n}. Næste niveau: {tier}, {left} tilbage.",
        "У тебя {n}. Следующий уровень: {tier}, осталось {left}."),
    "ach_progress_done": (
        "Tu en es à {n}. Tous les paliers sont atteints !", "You are at {n}. Every tier reached!",
        "Llevas {n}. ¡Todos los niveles alcanzados!", "Du hast {n}. Alle Stufen erreicht!",
        "Sei a {n}. Tutti i livelli raggiunti!", "Vais em {n}. Todos os níveis alcançados!",
        "Je staat op {n}. Alle niveaus gehaald!", "Masz {n}. Wszystkie poziomy zdobyte!",
        "Şu an {n}. Tüm kademelere ulaşıldı!", "Du har {n}. Alla nivåer nådda!", "Du har {n}. Alle nivåer nådd!",
        "Du har {n}. Alle niveauer nået!", "У тебя {n}. Все уровни пройдены!"),
    "ach_secrets_left": ("Secrets à trouver : {n}", "Secrets to find: {n}", "Secretos por descubrir: {n}",
                         "Geheimnisse zu finden: {n}", "Segreti da trovare: {n}", "Segredos por descobrir: {n}",
                         "Geheimen te vinden: {n}", "Sekrety do odkrycia: {n}", "Bulunacak sırlar: {n}",
                         "Hemligheter kvar: {n}", "Hemmeligheter igjen: {n}", "Hemmeligheder tilbage: {n}",
                         "Секретов осталось: {n}"),
}
for _k, _texts in _ACH_GRID_TEXTS.items():
    T[_k] = dict(zip(LANG_CODES, _texts))

# Descriptions of the arcade game screen and of EXTRAS: French and English here, the other languages in
# assets/lang/<code>.json (see _load_lang_files)
_MENU_DESCRIPTIONS = {
    "mode_solo_d": ("Un seul pilote.", "One pilot."),
    "mode_hotseat_d": ("Deux joueurs à tour de rôle : chacun joue sa partie, le meilleur score gagne.",
                       "Two players take turns: each one plays a game, the best score wins."),
    "mode_coop_d": ("Deux vaisseaux à l'écran en même temps, les vies sont partagées.",
                    "Two ships on screen at the same time, sharing their lives."),
    "diff_novice_d": ("5 vies, ennemis plus lents, la jauge du Phenix ne descend jamais à zéro. Pas de high score.",
                      "5 lives, slower enemies, the Phenix gauge never drops to zero. No high score."),
    "diff_normal_d": ("3 vies, la vitesse de l'arcade.", "3 lives, the arcade speed."),
    "diff_veteran_d": ("3 vies, ennemis plus rapides, +10 points par ennemi et le Commandant à 1000.",
                       "3 lives, faster enemies, +10 points per enemy and the Commander at 1000."),
    "extras_highscores_d": ("Les 15 meilleurs scores, avec le vaisseau et le mode de chaque partie.",
                            "The 15 best scores, with the ship and the mode of each game."),
    "extras_achievements_d": ("Les hauts faits débloqués, et ceux qu'il te reste à découvrir.",
                              "The achievements unlocked, and those still to find."),
    "extras_jukebox_d": ("Réécouter les musiques du jeu et revoir la vidéo d'introduction.",
                         "Listen to the game's music again and watch the intro video."),
    "extras_credits_d": ("Ceux qui ont fait le jeu, sur un générique qui défile.",
                         "The people who made the game, on rolling credits."),
    "extras_help_d": ("Le scénario, les commandes, les ennemis, le Phenix et le Shield.",
                      "The story, the controls, the enemies, the Phenix and the Shield."),
    "extras_addon_d": ("Les jeux d'arcade d'origine, lancés avec MAME.", "The original arcade games, run with MAME."),
}
for _k, (_fr, _en) in _MENU_DESCRIPTIONS.items():
    T[_k] = {_code: _en for _code in LANG_CODES}
    T[_k]["fr"] = _fr


HELP = {
    "scenario_h": {
        "fr": "SCÉNARIO", "en": "STORY", "es": "HISTORIA", "de": "SZENARIO", "it": "STORIA",
        "pt": "HISTÓRIA", "nl": "VERHAAL", "pl": "FABUŁA", "tr": "HİKAYE", "sv": "BERÄTTELSE",
        "no": "HISTORIE", "da": "HISTORIE", "ru": "СЮЖЕТ",
    },
    "scenario": {
        "fr": [
            "Dans les confins de l'espace, des essaims",
            "d'Avioïdes hostiles et des Gargouilles",
            "menacent la dernière flotte libre.",
            "Seul un chasseur d'élite peut percer",
            "la soucoupe-mère et briser le cycle.",
        ],
        "en": [
            "In the depths of space, swarms",
            "of hostile Avioids and Gargoyles",
            "threaten the last free fleet.",
            "Only an elite fighter can pierce",
            "the mothership and break the cycle.",
        ],
        "es": [
            "En los confines del espacio, enjambres",
            "de Avioides hostiles y Gárgolas",
            "amenazan la última flota libre.",
            "Solo un caza de élite puede perforar",
            "la nave madre y romper el ciclo.",
        ],
        "de": [
            "In den Tiefen des Alls bedrohen",
            "feindliche Avioiden-Schwärme und Gargoyles",
            "die letzte freie Flotte.",
            "Nur ein Elitejäger kann das",
            "Mutterschiff durchbrechen und den Zyklus beenden.",
        ],
        "it": [
            "Ai confini dello spazio, sciami",
            "di Avioidi ostili e Gargoyle",
            "minacciano l'ultima flotta libera.",
            "Solo un caccia d'elite può perforare",
            "l'astronave madre e spezzare il ciclo.",
        ],
        "pt": [
            "Nos confins do espaço, enxames",
            "de Avioides hostis e Gárgulas",
            "ameaçam a última frota livre.",
            "Só um caçador de elite pode perfurar",
            "a nave-mãe e quebrar o ciclo.",
        ],
        "nl": [
            "In de diepten van de ruimte bedreigen",
            "vijandige Avioïde-zwermen en waterspuwers",
            "de laatste vrije vloot.",
            "Alleen een elitejager kan het",
            "moederschip doorbreken en de cyclus stoppen.",
        ],
        "pl": [
            "Na krańcach kosmosu roje wrogich",
            "Awioidów i Gargulców",
            "zagrażają ostatniej wolnej flocie.",
            "Tylko elitarny myśliwiec przebije",
            "statek-matkę i przerwie cykl.",
        ],
        "tr": [
            "Uzayın derinliklerinde düşman",
            "Avioid sürüleri ve Gargoyleler",
            "son özgür filoyu tehdit ediyor.",
            "Yalnızca seçkin bir avcı uçağı",
            "ana gemiyi delip döngüyü kırabilir.",
        ],
        "sv": [
            "I rymdens djup hotar fientliga",
            "Avioidsvärmar och Gargoyler",
            "den sista fria flottan.",
            "Bara ett elitjaktplan kan genomborra",
            "moderskeppet och bryta cykeln.",
        ],
        "no": [
            "I rommets dyp truer fiendtlige",
            "Avioide-svermer og Gargoyler",
            "den siste frie flåten.",
            "Bare en elitejager kan bore gjennom",
            "moderskipet og bryte syklusen.",
        ],
        "da": [
            "I rummets dyb truer fjendtlige",
            "Avioide-sværme og Gargoyler",
            "den sidste frie flåde.",
            "Kun en elitejæger kan gennembryde",
            "moderskibet og bryde cyklen.",
        ],
        "ru": [
            "В глубинах космоса враждебные",
            "стаи Авиоидов и Горгульи",
            "угрожают последнему свободному флоту.",
            "Лишь элитный истребитель пробьёт",
            "материнский корабль и прервёт цикл.",
        ],
    },
    "howto_h": {
        "fr": "COMMENT JOUER", "en": "HOW TO PLAY", "es": "CÓMO JUGAR", "de": "SPIELANLEITUNG",
        "it": "COME GIOCARE", "pt": "COMO JOGAR", "nl": "HOE TE SPELEN", "pl": "JAK GRAĆ",
        "tr": "NASIL OYNANIR", "sv": "HUR MAN SPELAR", "no": "SLIK SPILLER DU", "da": "SÅDAN SPILLER DU",
        "ru": "КАК ИГРАТЬ",
    },
    "howto": {
        "fr": [
            "Déplace-toi  —  un seul tir à la fois",
            "Détruis les formations, avance stage",
            "Commandant : perce le blindage, vise le cœur",
            "Attention aux bords et aux piques !",
        ],
        "en": [
            "Move  —  only one shot on screen",
            "Clear formations, advance stages",
            "Commander: break the armor, hit the core",
            "Watch the edges and dive attacks!",
        ],
        "es": [
            "Muévete  —  un solo disparo a la vez",
            "Destruye formaciones, avanza fases",
            "Comandante: rompe el blindaje, apunta al núcleo",
            "¡Cuidado con los bordes y los picados!",
        ],
        "de": [
            "Bewegen  —  nur ein Schuss gleichzeitig",
            "Formationen zerstören, Stages meistern",
            "Kommandant: Panzerung durchbrechen, Kern treffen",
            "Achtung vor den Rändern und Sturzflügen!",
        ],
        "it": [
            "Muoviti  —  un solo colpo alla volta",
            "Distruggi le formazioni, sali di livello",
            "Comandante: sfonda la corazza, colpisci il nucleo",
            "Attento ai bordi e agli attacchi in picchiata!",
        ],
        "pt": [
            "Move-te  —  um só tiro de cada vez",
            "Destrói formações, avança fases",
            "Comandante: perfura a blindagem, acerta no núcleo",
            "Atenção às bordas e aos voos picados!",
        ],
        "nl": [
            "Beweeg  —  maar één schot tegelijk",
            "Vernietig formaties, ga verder",
            "Commandant: breek het pantser, raak de kern",
            "Let op randen en duikvluchten!",
        ],
        "pl": [
            "Ruszaj się  —  tylko jeden strzał naraz",
            "Niszcz formacje, przechodź etapy",
            "Dowódca: przebij pancerz, traf w rdzeń",
            "Uważaj na krawędzie i ataki nurkujące!",
        ],
        "tr": [
            "Hareket et  —  aynı anda tek atış",
            "Formasyonları yok et, aşamaları geç",
            "Komutan: zırhı del, çekirdeğe vur",
            "Kenarlara ve dalış saldırılarına dikkat!",
        ],
        "sv": [
            "Rör dig  —  bara ett skott i taget",
            "Förstör formationer, gå vidare",
            "Befälhavare: bryt pansaret, sikta på kärnan",
            "Se upp för kanter och dykattacker!",
        ],
        "no": [
            "Beveg deg  —  bare ett skudd om gangen",
            "Ødelegg formasjoner, gå videre",
            "Kommandør: bryt panseret, sikt på kjernen",
            "Pass på kanter og dykkangrep!",
        ],
        "da": [
            "Bevæg dig  —  kun et skud ad gangen",
            "Ødelæg formationer, kom videre",
            "Kommandør: bryd panseret, sigt mod kernen",
            "Pas på kanter og dyk-angreb!",
        ],
        "ru": [
            "Двигайся  —  только один выстрел за раз",
            "Уничтожай строй, проходи этапы",
            "Командир: пробей броню, бей в ядро",
            "Осторожно с краями и пикированием!",
        ],
    },
    "controls_h": {
        "fr": "CONTRÔLES", "en": "CONTROLS", "es": "CONTROLES", "de": "STEUERUNG", "it": "COMANDI",
        "pt": "CONTROLOS", "nl": "BEDIENING", "pl": "STEROWANIE", "tr": "KONTROLLER",
        "sv": "KONTROLLER", "no": "KONTROLLER", "da": "STYRING", "ru": "УПРАВЛЕНИЕ",
    },
    "controls": {
        "fr": ["Clavier : {kb_move} + {kb_fire}", "Manette : stick + {pad_fire}  |  {pad_pause} = Pause"],
        "en": ["Keyboard : {kb_move} + {kb_fire}", "Gamepad : stick + {pad_fire}  |  {pad_pause} = Pause"],
        "es": ["Teclado : {kb_move} + {kb_fire}", "Mando : stick + {pad_fire}  |  {pad_pause} = Pausa"],
        "de": ["Tastatur : {kb_move} + {kb_fire}", "Gamepad : Stick + {pad_fire}  |  {pad_pause} = Pause"],
        "it": ["Tastiera : {kb_move} + {kb_fire}", "Controller : stick + {pad_fire}  |  {pad_pause} = Pausa"],
        "pt": ["Teclado : {kb_move} + {kb_fire}", "Comando : stick + {pad_fire}  |  {pad_pause} = Pausa"],
        "nl": ["Toetsenbord : {kb_move} + {kb_fire}", "Controller : stick + {pad_fire}  |  {pad_pause} = Pauze"],
        "pl": ["Klawiatura : {kb_move} + {kb_fire}", "Pad : stick + {pad_fire}  |  {pad_pause} = Pauza"],
        "tr": ["Klavye : {kb_move} + {kb_fire}", "Kol : stick + {pad_fire}  |  {pad_pause} = Duraklat"],
        "sv": ["Tangentbord : {kb_move} + {kb_fire}", "Handkontroll : spak + {pad_fire}  |  {pad_pause} = Paus"],
        "no": ["Tastatur : {kb_move} + {kb_fire}", "Kontroller : spak + {pad_fire}  |  {pad_pause} = Pause"],
        "da": ["Tastatur : {kb_move} + {kb_fire}", "Controller : stick + {pad_fire}  |  {pad_pause} = Pause"],
        "ru": ["Клавиатура : {kb_move} + {kb_fire}", "Геймпад : стик + {pad_fire}  |  {pad_pause} = Пауза"],
    },
    "story_first_help": {
        "fr": ["Clavier : {kb_move} + {kb_fire}  |  Échap = Pause", "Manette : stick + {pad_fire}  |  {pad_pause} = Pause"],
        "en": ["Keyboard : {kb_move} + {kb_fire}  |  Esc = Pause", "Gamepad : stick + {pad_fire}  |  {pad_pause} = Pause"],
        "es": ["Teclado : {kb_move} + {kb_fire}  |  Esc = Pausa", "Mando : stick + {pad_fire}  |  {pad_pause} = Pausa"],
        "de": ["Tastatur : {kb_move} + {kb_fire}  |  Esc = Pause", "Gamepad : Stick + {pad_fire}  |  {pad_pause} = Pause"],
        "it": ["Tastiera : {kb_move} + {kb_fire}  |  Esc = Pausa", "Controller : stick + {pad_fire}  |  {pad_pause} = Pausa"],
        "pt": ["Teclado : {kb_move} + {kb_fire}  |  Esc = Pausa", "Comando : stick + {pad_fire}  |  {pad_pause} = Pausa"],
        "nl": ["Toetsenbord : {kb_move} + {kb_fire}  |  Esc = Pauze", "Controller : stick + {pad_fire}  |  {pad_pause} = Pauze"],
        "pl": ["Klawiatura : {kb_move} + {kb_fire}  |  Esc = Pauza", "Pad : stick + {pad_fire}  |  {pad_pause} = Pauza"],
        "tr": ["Klavye : {kb_move} + {kb_fire}  |  Esc = Duraklat", "Kol : stick + {pad_fire}  |  {pad_pause} = Duraklat"],
        "sv": ["Tangentbord : {kb_move} + {kb_fire}  |  Esc = Paus", "Handkontroll : spak + {pad_fire}  |  {pad_pause} = Paus"],
        "no": ["Tastatur : {kb_move} + {kb_fire}  |  Esc = Pause", "Kontroller : spak + {pad_fire}  |  {pad_pause} = Pause"],
        "da": ["Tastatur : {kb_move} + {kb_fire}  |  Esc = Pause", "Controller : stick + {pad_fire}  |  {pad_pause} = Pause"],
        "ru": ["Клавиатура : {kb_move} + {kb_fire}  |  Esc = Пауза", "Геймпад : стик + {pad_fire}  |  {pad_pause} = Пауза"],
    },
    "points_h": {
        "fr": "POINTS", "en": "POINTS", "es": "PUNTOS", "de": "PUNKTE", "it": "PUNTI",
        "pt": "PONTOS", "nl": "PUNTEN", "pl": "PUNKTY", "tr": "PUANLAR", "sv": "POÄNG",
        "no": "POENG", "da": "POINT", "ru": "ОЧКИ",
    },
    "enemy_s1": {
        "fr": "Avioïde éclaireur stage 1", "en": "Scout Avioid stage 1", "es": "Avioide explorador fase 1", "de": "Späher-Avioid Stage 1",
        "it": "Avioide esploratore livello 1", "pt": "Avioide batedor fase 1", "nl": "Avioïde-verkenner stage 1", "pl": "Awioid zwiadowca etap 1",
        "tr": "Keşif Avioid aşama 1", "sv": "Spaningsavioid bana 1", "no": "Speider-avioide bane 1", "da": "Spejder-avioide bane 1",
        "ru": "Авиоид-разведчик этап 1",
    },
    "enemy_s2": {
        "fr": "Avioïde kaki stage 2", "en": "Khaki Avioid stage 2", "es": "Avioide caqui fase 2", "de": "Khaki-Avioid Stage 2",
        "it": "Avioide kaki livello 2", "pt": "Avioide caqui fase 2", "nl": "Kaki Avioïde stage 2", "pl": "Awioid khaki etap 2",
        "tr": "Haki Avioid aşama 2", "sv": "Kakiavioid bana 2", "no": "Khaki-avioide bane 2", "da": "Kaki-avioide bane 2",
        "ru": "Авиоид хаки этап 2",
    },
    "enemy_s3": {
        "fr": "Gargouille stage 3", "en": "Gargoyle stage 3", "es": "Gárgola fase 3", "de": "Gargoyle Stage 3",
        "it": "Gargoyle livello 3", "pt": "Gárgula fase 3", "nl": "Waterspuwer stage 3", "pl": "Gargulec etap 3",
        "tr": "Gargoyle aşama 3", "sv": "Gargoyle bana 3", "no": "Gargoyle bane 3", "da": "Gargoyle bane 3",
        "ru": "Горгулья этап 3",
    },
    "enemy_s4": {
        "fr": "Gargouille sombre stage 4", "en": "Dark Gargoyle stage 4", "es": "Gárgola oscura fase 4", "de": "Dunkler Gargoyle Stage 4",
        "it": "Gargoyle scuro livello 4", "pt": "Gárgula escura fase 4", "nl": "Donkere waterspuwer stage 4", "pl": "Ciemny gargulec etap 4",
        "tr": "Koyu Gargoyle aşama 4", "sv": "Mörk gargoyle bana 4", "no": "Mørk gargoyle bane 4", "da": "Mørk gargoyle bane 4",
        "ru": "Тёмная горгулья этап 4",
    },
    "enemy_boss": {
        "fr": "Commandant avioïde stage 5", "en": "Avioid commander stage 5", "es": "Comandante avioide fase 5", "de": "Avioiden-Kommandant Stage 5",
        "it": "Comandante avioide livello 5", "pt": "Comandante avioide fase 5", "nl": "Avioïde-commandant stage 5", "pl": "Dowódca awioidów etap 5",
        "tr": "Avioid komutanı aşama 5", "sv": "Avioidbefälhavare bana 5", "no": "Avioide-kommandør bane 5", "da": "Avioide-kommandør bane 5",
        "ru": "Командир авиоидов этап 5",
    },
    "pts": {
        "fr": "pts", "en": "pts", "es": "pts", "de": "Pkt", "it": "pti", "pt": "pts",
        "nl": "pnt", "pl": "pkt", "tr": "pn", "sv": "p", "no": "p", "da": "p", "ru": "очк.",
    },
    "vet_note": {
        "fr": ["Vétéran : ennemis +10", "Vétéran : Commandant avioïde 1000"],
        "en": ["Veteran : enemies +10", "Veteran : Avioid commander 1000"],
        "es": ["Veterano : enemigos +10", "Veterano : Comandante avioide 1000"],
        "de": ["Veteran : Gegner +10", "Veteran : Avioiden-Kommandant 1000"],
        "it": ["Veterano : nemici +10", "Veterano : Comandante avioide 1000"],
        "pt": ["Veterano : inimigos +10", "Veterano : Comandante avioide 1000"],
        "nl": ["Veteraan : vijanden +10", "Veteraan : Avioïde-commandant 1000"],
        "pl": ["Weteran : wrogowie +10", "Weteran : Dowódca awioidów 1000"],
        "tr": ["Veteran : düşmanlar +10", "Veteran : Avioid komutanı 1000"],
        "sv": ["Veteran : fiender +10", "Veteran : Avioidbefälhavare 1000"],
        "no": ["Veteran : fiender +10", "Veteran : Avioide-kommandør 1000"],
        "da": ["Veteran : fjender +10", "Veteran : Avioide-kommandør 1000"],
        "ru": ["Ветеран : враги +10", "Ветеран : Командир авиоидов 1000"],
    },
    "bonus_lives": {
        "fr": "Vies bonus à 1337 et 8086 pts",
        "en": "Bonus lives at 1337 and 8086 pts",
        "es": "Vidas extra a 1337 y 8086 pts",
        "de": "Bonusleben bei 1337 und 8086 Pkt",
        "it": "Vite bonus a 1337 e 8086 pti",
        "pt": "Vidas extra a 1337 e 8086 pts",
        "nl": "Bonuslevens bij 1337 en 8086 pnt",
        "pl": "Dodatkowe życia przy 1337 i 8086 pkt",
        "tr": "1337 ve 8086 puanda bonus can",
        "sv": "Bonusliv vid 1337 och 8086 p",
        "no": "Bonusliv ved 1337 og 8086 p",
        "da": "Bonusliv ved 1337 og 8086 p",
        "ru": "Бонусные жизни на 1337 и 8086 очк.",
    },
    "phenix_h": {
        "fr": "MODE PHENIX", "en": "PHENIX MODE", "es": "MODO PHENIX", "de": "PHENIX-MODUS",
        "it": "MODALITÀ PHENIX", "pt": "MODO PHENIX", "nl": "PHENIX-MODUS", "pl": "TRYB PHENIX",
        "tr": "PHENIX MODU", "sv": "PHENIX-LÄGE", "no": "PHENIX-MODUS", "da": "PHENIX-TILSTAND",
        "ru": "РЕЖИМ PHENIX",
    },
    "phenix": {
        "fr": [
            "Chaque touche au corps : +1 à la jauge.",
            "Chaque tir raté : -1 (ailes / briques = neutre).",
            "À partir de 3 : {kb_phenix} ou bouton {pad_phenix} active le mode.",
            "Tu deviens oiseau de feu : invulnérable, plus rapide,",
            "double tir de flammes. La jauge descend comme un timer.",
            "Rappuie sur {pad_phenix} / {kb_phenix} pour couper et garder la jauge.",
            "Court délai avant de pouvoir réactiver.",
        ],
        "en": [
            "Each body hit: +1 to the gauge.",
            "Each miss: -1 (wings / bricks are neutral).",
            "From 3: {kb_phenix} or button {pad_phenix} activates the form.",
            "You become a firebird: invulnerable, faster,",
            "dual flame shots. The gauge drains as the timer.",
            "Press {pad_phenix} / {kb_phenix} again to cancel and keep the gauge.",
            "Short cooldown before you can activate again.",
        ],
        "es": [
            "Cada impacto al cuerpo: +1 en la barra.",
            "Cada fallo: -1 (alas / ladrillos = neutro).",
            "Desde 3: {kb_phenix} o el botón {pad_phenix} activa el modo.",
            "Te conviertes en pájaro de fuego: invulnerable, más rápido,",
            "doble disparo de llamas. La barra baja como temporizador.",
            "Pulsa {pad_phenix} / {kb_phenix} de nuevo para cancelar y guardar la barra.",
            "Breve espera antes de poder reactivar.",
        ],
        "de": [
            "Jeder Treffer am Körper: +1 auf die Leiste.",
            "Jeder Fehlschuss: -1 (Flügel / Steine = neutral).",
            "Ab 3: {kb_phenix} oder Taste {pad_phenix} aktiviert den Modus.",
            "Du wirst zum Feuervogel: unverwundbar, schneller,",
            "doppelter Flammenschuss. Die Leiste sinkt wie ein Timer.",
            "Erneut {pad_phenix} / {kb_phenix}: abbrechen und Leiste behalten.",
            "Kurze Pause vor erneuter Aktivierung.",
        ],
        "it": [
            "Ogni colpo al corpo: +1 alla barra.",
            "Ogni colpo mancato: -1 (ali / mattoni = neutro).",
            "Da 3: {kb_phenix} o pulsante {pad_phenix} attiva la forma.",
            "Diventi un uccello di fuoco: invulnerabile, più veloce,",
            "doppio tiro di fiamme. La barra scende come timer.",
            "{pad_phenix} / {kb_phenix} di nuovo per interrompere e tenere la barra.",
            "Breve attesa prima di poter riattivare.",
        ],
        "pt": [
            "Cada acerto no corpo: +1 na barra.",
            "Cada erro: -1 (asas / tijolos = neutro).",
            "A partir de 3: {kb_phenix} ou botão {pad_phenix} ativa o modo.",
            "Tornas-te uma ave de fogo: invulnerável, mais rápido,",
            "tiro duplo de chamas. A barra desce como temporizador.",
            "{pad_phenix} / {kb_phenix} de novo para cortar e guardar a barra.",
            "Pequena pausa antes de reativar.",
        ],
        "nl": [
            "Elke treffer op het lichaam: +1 op de meter.",
            "Elke misser: -1 (vleugels / stenen = neutraal).",
            "Vanaf 3: {kb_phenix} of knop {pad_phenix} activeert de vorm.",
            "Je wordt een vuurvogel: onkwetsbaar, sneller,",
            "dubbel vlamschot. De meter daalt als timer.",
            "{pad_phenix} / {kb_phenix} opnieuw om te stoppen en de meter te houden.",
            "Korte pauze voor een nieuwe activatie.",
        ],
        "pl": [
            "Trafienie w ciało: +1 do paska.",
            "Pudło: -1 (skrzydła / cegły = neutralne).",
            "Od 3: {kb_phenix} lub przycisk {pad_phenix} włącza tryb.",
            "Stajesz się ognistym ptakiem: nietykalny, szybszy,",
            "podwójny strzał płomieniami. Pasek spada jak licznik.",
            "{pad_phenix} / {kb_phenix} ponownie przerywa i zachowuje pasek.",
            "Krótka przerwa przed kolejną aktywacją.",
        ],
        "tr": [
            "Her gövde isabeti: göstergeye +1.",
            "Her ıska: -1 (kanat / tuğla = nötr).",
            "3'ten itibaren: {kb_phenix} veya {pad_phenix} düğmesi modu açar.",
            "Ateş kuşu olursun: yenilmez, daha hızlı,",
            "çift alev atışı. Gösterge süre gibi iner.",
            "Tekrar {pad_phenix} / {kb_phenix}: kes ve göstergeyi koru.",
            "Yeniden açmadan önce kısa bekleme.",
        ],
        "sv": [
            "Träff på kroppen: +1 på mätaren.",
            "Miss: -1 (vingar / tegel = neutralt).",
            "Från 3: {kb_phenix} eller knapp {pad_phenix} aktiverar läget.",
            "Du blir en eldfågel: osårbar, snabbare,",
            "dubbla flamskott. Mätaren sjunker som timer.",
            "{pad_phenix} / {kb_phenix} igen avbryter och behåller mätaren.",
            "Kort väntan innan ny aktivering.",
        ],
        "no": [
            "Treff på kroppen: +1 på måleren.",
            "Bom: -1 (vinger / murstein = nøytralt).",
            "Fra 3: {kb_phenix} eller knapp {pad_phenix} aktiverer modusen.",
            "Du blir en ildfugl: usårbar, raskere,",
            "dobbelt flammeskudd. Måleren synker som en timer.",
            "{pad_phenix} / {kb_phenix} igjen avbryter og beholder måleren.",
            "Kort pause før ny aktivering.",
        ],
        "da": [
            "Træffer på kroppen: +1 på måleren.",
            "Misser: -1 (vinger / mursten = neutralt).",
            "Fra 3: {kb_phenix} eller knap {pad_phenix} aktiverer formen.",
            "Du bliver en ildfugl: usårlig, hurtigere,",
            "dobbelt flammeskud. Måleren falder som en timer.",
            "{pad_phenix} / {kb_phenix} igen afbryder og beholder måleren.",
            "Kort pause før ny aktivering.",
        ],
        "ru": [
            "Попадание в тело: +1 к шкале.",
            "Промах: -1 (крылья / блоки нейтральны).",
            "С 3: {kb_phenix} или кнопка {pad_phenix} включает форму.",
            "Ты становишься огненной птицей: неуязвим, быстрее,",
            "двойной огненный выстрел. Шкала падает как таймер.",
            "{pad_phenix} / {kb_phenix} снова — выключить и сохранить шкалу.",
            "Короткая пауза перед повторным включением.",
        ],
    },
    "shield_h": {
        "fr": "VAISSEAU SHIELD", "en": "SHIELD SHIP", "es": "NAVE SHIELD", "de": "SHIELD-SCHIFF",
        "it": "NAVICELLA SHIELD", "pt": "NAVE SHIELD", "nl": "SHIELD-SCHIP", "pl": "STATEK SHIELD",
        "tr": "SHIELD GEMİSİ", "sv": "SHIELD-SKEPP", "no": "SHIELD-SKIP", "da": "SHIELD-SKIB",
        "ru": "КОРАБЛЬ SHIELD",
    },
    "shield": {
        "fr": [
            "Pas de mode Phenix : un bouclier à la place.",
            "Jauge pleine = prêt. {pad_phenix} / {kb_phenix} = 2 s d'invulnérabilité.",
            "Le vaisseau est figé, les réacteurs s'éteignent.",
            "La jauge descend pendant le bouclier,",
            "puis remonte pendant 5 s de recharge.",
        ],
        "en": [
            "No Phenix form: a shield bubble instead.",
            "Full gauge = ready. {pad_phenix} / {kb_phenix} = 2 s of invulnerability.",
            "The ship is locked in place, engines off.",
            "The bar drains while the shield is up,",
            "then refills over a 5 s cooldown.",
        ],
        "es": [
            "Sin modo Phenix: un escudo en su lugar.",
            "Barra llena = listo. {pad_phenix} / {kb_phenix} = 2 s de invulnerabilidad.",
            "La nave queda inmóvil, motores apagados.",
            "La barra baja mientras dura el escudo,",
            "y luego sube durante 5 s de recarga.",
        ],
        "de": [
            "Kein Phenix-Modus: stattdessen ein Schutzschild.",
            "Volle Leiste = bereit. {pad_phenix} / {kb_phenix} = 2 s unverwundbar.",
            "Schiff steht still, Triebwerke aus.",
            "Die Leiste sinkt während des Schilds,",
            "dann füllt sie sich in 5 s wieder auf.",
        ],
        "it": [
            "Niente modalità Phenix: uno scudo al suo posto.",
            "Barra piena = pronto. {pad_phenix} / {kb_phenix} = 2 s di invulnerabilità.",
            "La nave resta ferma, motori spenti.",
            "La barra scende con lo scudo attivo,",
            "poi si ricarica in 5 s.",
        ],
        "pt": [
            "Sem modo Phenix: um escudo em vez disso.",
            "Barra cheia = pronto. {pad_phenix} / {kb_phenix} = 2 s de invulnerabilidade.",
            "A nave fica parada, motores desligados.",
            "A barra desce enquanto o escudo dura,",
            "depois sobe em 5 s de recarga.",
        ],
        "nl": [
            "Geen Phenix-modus: een schild in de plaats.",
            "Volle meter = klaar. {pad_phenix} / {kb_phenix} = 2 s onkwetsbaar.",
            "Schip staat stil, motoren uit.",
            "De meter daalt tijdens het schild,",
            "en laadt daarna 5 s op.",
        ],
        "pl": [
            "Bez trybu Phenix: zamiast niego tarcza.",
            "Pełny pasek = gotowy. {pad_phenix} / {kb_phenix} = 2 s nietykalności.",
            "Statek stoi, silniki wyłączone.",
            "Pasek spada, gdy tarcza działa,",
            "potem odnawia się przez 5 s.",
        ],
        "tr": [
            "Phenix modu yok: onun yerine bir kalkan.",
            "Dolu gösterge = hazır. {pad_phenix} / {kb_phenix} = 2 sn dokunulmazlık.",
            "Gemi kilitlenir, motorlar kapanır.",
            "Kalkan açıkken gösterge iner,",
            "sonra 5 sn içinde yeniden dolar.",
        ],
        "sv": [
            "Inget Phenix-läge: en sköld i stället.",
            "Full mätare = redo. {pad_phenix} / {kb_phenix} = 2 s osårbar.",
            "Skeppet står still, motorer av.",
            "Mätaren sjunker under skölden,",
            "och fylls sedan på under 5 s.",
        ],
        "no": [
            "Ingen Phenix-modus: et skjold i stedet.",
            "Full måler = klar. {pad_phenix} / {kb_phenix} = 2 s usårbar.",
            "Skipet står stille, motorer av.",
            "Måleren synker mens skjoldet er oppe,",
            "og fylles så opp på 5 s.",
        ],
        "da": [
            "Ingen Phenix-tilstand: et skjold i stedet.",
            "Fuld måler = klar. {pad_phenix} / {kb_phenix} = 2 s usårlig.",
            "Skibet står stille, motorer slukket.",
            "Måleren falder, mens skjoldet er oppe,",
            "og fyldes så op på 5 s.",
        ],
        "ru": [
            "Нет режима Phenix: вместо него щит.",
            "Полная шкала = готов. {pad_phenix} / {kb_phenix} = 2 с неуязвимости.",
            "Корабль стоит, двигатели выкл.",
            "Шкала падает, пока щит активен,",
            "затем 5 с перезарядки.",
        ],
    },
    "help_page": {
        "fr": "Page", "en": "Page", "es": "Página", "de": "Seite",
        "it": "Pagina", "pt": "Página", "nl": "Pagina", "pl": "Strona",
        "tr": "Sayfa", "sv": "Sida", "no": "Side", "da": "Side",
        "ru": "Стр.",
    },

}

CREDITS = {
    "dev_h": {
        "fr": "DÉVELOPPEMENT", "en": "DEVELOPMENT", "es": "DESARROLLO", "de": "ENTWICKLUNG",
        "it": "SVILUPPO", "pt": "DESENVOLVIMENTO", "nl": "ONTWIKKELING", "pl": "ROZWÓJ",
        "tr": "GELİŞTİRME", "sv": "UTVECKLING", "no": "UTVIKLING", "da": "UDVIKLING",
        "ru": "РАЗРАБОТКА",
    },
    "assist_h": {
        "fr": "ASSISTANCE TECHNIQUE & DESIGN", "en": "TECHNICAL ASSISTANCE & DESIGN",
        "es": "ASISTENCIA TÉCNICA Y DISEÑO", "de": "TECHNISCHE HILFE & DESIGN",
        "it": "ASSISTENZA TECNICA E DESIGN", "pt": "ASSISTÊNCIA TÉCNICA E DESIGN",
        "nl": "TECHNISCHE HULP & DESIGN", "pl": "WSPARCIE TECHNICZNE I DESIGN",
        "tr": "TEKNİK DESTEK VE TASARIM", "sv": "TEKNISK HJÄLP & DESIGN",
        "no": "TEKNISK HJELP & DESIGN", "da": "TEKNISK HJÆLP & DESIGN",
        "ru": "ТЕХПОДДЕРЖКА И ДИЗАЙН",
    },
    "original_h": {
        "fr": "INSPIRATION", "en": "INSPIRATION", "es": "INSPIRACIÓN", "de": "INSPIRATION",
        "it": "ISPIRAZIONE", "pt": "INSPIRAÇÃO", "nl": "INSPIRATIE", "pl": "INSPIRACJA",
        "tr": "İLHAM", "sv": "INSPIRATION", "no": "INSPIRASJON", "da": "INSPIRATION",
        "ru": "ВДОХНОВЕНИЕ",
    },
    "original_thanks_1": {
        "fr": "Merci les gars, j'ai dépensé mon argent de poche",
        "en": "Thanks guys — I spent my pocket money",
        "es": "Gracias, chicos: gasté mi paga",
        "de": "Danke Jungs, ich habe mein Taschengeld",
        "it": "Grazie ragazzi, ho speso la paghetta",
        "pt": "Obrigado, pessoal: gastei a mesada",
        "nl": "Bedankt jongens, ik gaf mijn zakgeld uit",
        "pl": "Dzięki, chłopaki: wydałem kieszonkowe",
        "tr": "Sağ olun dostlar, harçlığımı",
        "sv": "Tack grabbar, jag lade fikapengarna",
        "no": "Takk gutter, jeg brukte lommepengene",
        "da": "Tak drenge, jeg brugte lommepengene",
        "ru": "Спасибо, парни: свои карманные деньги",
    },
    "original_thanks_2": {
        "fr": "au café du coin dans votre jeu, il y a plus de 40 ans…",
        "en": "on your game at the local cafe more than 40 years ago...",
        "es": "en vuestro juego en el café del barrio hace más de 40 años...",
        "de": "im Café um die Ecke für euer Spiel ausgegeben, vor über 40 Jahren...",
        "it": "al bar sotto casa sul vostro gioco, più di 40 anni fa...",
        "pt": "no café da esquina no vosso jogo, há mais de 40 anos...",
        "nl": "aan jullie spel in het café om de hoek, meer dan 40 jaar geleden...",
        "pl": "na waszą grę w kawiarni na rogu, ponad 40 lat temu…",
        "tr": "40 yılı aşkın önce mahalle kafesinde oyununuza harcadım…",
        "sv": "på ert spel på kaféet för mer än 40 år sedan…",
        "no": "på spillet deres på kafeen for over 40 år siden...",
        "da": "på jeres spil på caféen for over 40 år siden...",
        "ru": "я тратил на вашу игру в кафе, больше 40 лет назад…",
    },
    "beta_h": {
        "fr": "BÊTA-TESTEURS", "en": "BETA TESTERS", "es": "BETA TESTERS",
        "de": "BETA-TESTER", "it": "BETA TESTER", "pt": "BETA TESTERS",
        "nl": "BETA-TESTERS", "pl": "BETA TESTERZY", "tr": "BETA TESTÇİLERİ",
        "sv": "BETA-TESTARE", "no": "BETA-TESTERE", "da": "BETA-TESTERE",
        "ru": "БЕТА-ТЕСТЕРЫ",
    },
    "beta_names": {
        "fr": "Cécile, Wallems, Luca et Sacha",
        "en": "Cécile, Wallems, Luca and Sacha",
        "es": "Cécile, Wallems, Luca y Sacha",
        "de": "Cécile, Wallems, Luca und Sacha",
        "it": "Cécile, Wallems, Luca e Sacha",
        "pt": "Cécile, Wallems, Luca e Sacha",
        "nl": "Cécile, Wallems, Luca en Sacha",
        "pl": "Cécile, Wallems, Luca i Sacha",
        "tr": "Cécile, Wallems, Luca ve Sacha",
        "sv": "Cécile, Wallems, Luca och Sacha",
        "no": "Cécile, Wallems, Luca og Sacha",
        "da": "Cécile, Wallems, Luca og Sacha",
        "ru": "Cécile, Wallems, Luca и Sacha",
    },
    "music_h": {
        "fr": "MUSIQUE", "en": "MUSIC", "es": "MÚSICA", "de": "MUSIK", "it": "MUSICA",
        "pt": "MÚSICA", "nl": "MUZIEK", "pl": "MUZYKA", "tr": "MÜZİK", "sv": "MUSIK",
        "no": "MUSIKK", "da": "MUSIK", "ru": "МУЗЫКА",
    },
    "music_suno": {
        "fr": "Créées avec Suno", "en": "Created with Suno", "es": "Creadas con Suno",
        "de": "Erstellt mit Suno", "it": "Create con Suno", "pt": "Criadas com Suno",
        "nl": "Gemaakt met Suno", "pl": "Stworzone z Suno", "tr": "Suno ile oluşturuldu",
        "sv": "Skapade med Suno", "no": "Laget med Suno", "da": "Lavet med Suno",
        "ru": "Создано с помощью Suno",
    },
    "voice_h": {
        "fr": "VOIX", "en": "VOICE", "es": "VOZ", "de": "STIMME", "it": "VOCE", "pt": "VOZ", "nl": "STEM",
        "pl": "GŁOS", "tr": "SES", "sv": "RÖST", "no": "STEMME", "da": "STEMME", "ru": "ГОЛОС",
    },
    "voice_1": {
        "fr": "Voix de l'introduction : ElevenLabs (elevenlabs.io)",
        "en": "Introduction voice: ElevenLabs (elevenlabs.io)",
        "es": "Voz de la introducción: ElevenLabs (elevenlabs.io)",
        "de": "Stimme der Einleitung: ElevenLabs (elevenlabs.io)",
        "it": "Voce dell'introduzione: ElevenLabs (elevenlabs.io)",
        "pt": "Voz da introdução: ElevenLabs (elevenlabs.io)",
        "nl": "Stem van de introductie: ElevenLabs (elevenlabs.io)",
        "pl": "Głos wprowadzenia: ElevenLabs (elevenlabs.io)",
        "tr": "Giriş sesi: ElevenLabs (elevenlabs.io)",
        "sv": "Introduktionens röst: ElevenLabs (elevenlabs.io)",
        "no": "Introduksjonens stemme: ElevenLabs (elevenlabs.io)",
        "da": "Introduktionens stemme: ElevenLabs (elevenlabs.io)",
        "ru": "Голос вступления: ElevenLabs (elevenlabs.io)",
    },
    "tech_h": {
        "fr": "TECHNOLOGIE", "en": "TECHNOLOGY", "es": "TECNOLOGÍA", "de": "TECHNOLOGIE",
        "it": "TECNOLOGIA", "pt": "TECNOLOGIA", "nl": "TECHNOLOGIE", "pl": "TECHNOLOGIA",
        "tr": "TEKNOLOJİ", "sv": "TEKNIK", "no": "TEKNOLOGI", "da": "TEKNOLOGI",
        "ru": "ТЕХНОЛОГИИ",
    },
    "tech_1": {
        "fr": "Python 3  ·  Pygame 2", "en": "Python 3  ·  Pygame 2", "es": "Python 3  ·  Pygame 2",
        "de": "Python 3  ·  Pygame 2", "it": "Python 3  ·  Pygame 2", "pt": "Python 3  ·  Pygame 2",
        "nl": "Python 3  ·  Pygame 2", "pl": "Python 3  ·  Pygame 2", "tr": "Python 3  ·  Pygame 2",
        "sv": "Python 3  ·  Pygame 2", "no": "Python 3  ·  Pygame 2", "da": "Python 3  ·  Pygame 2",
        "ru": "Python 3  ·  Pygame 2",
    },
    "tech_2": {
        "fr": "Pygame SCALED (GPU)  ·  delta-time",
        "en": "Pygame SCALED (GPU)  ·  delta-time",
        "es": "Pygame SCALED (GPU)  ·  delta-time",
        "de": "Pygame SCALED (GPU)  ·  Delta-Time",
        "it": "Pygame SCALED (GPU)  ·  delta-time",
        "pt": "Pygame SCALED (GPU)  ·  delta-time",
        "nl": "Pygame SCALED (GPU)  ·  delta-time",
        "pl": "Pygame SCALED (GPU)  ·  delta-time",
        "tr": "Pygame SCALED (GPU)  ·  delta-time",
        "sv": "Pygame SCALED (GPU)  ·  delta-time",
        "no": "Pygame SCALED (GPU)  ·  delta-time",
        "da": "Pygame SCALED (GPU)  ·  delta-time",
        "ru": "Pygame SCALED (GPU)  ·  delta-time",
    },
    "tech_3": {
        "fr": "Audio SDL_mixer  ·  WAV + MP3",
        "en": "Audio SDL_mixer  ·  WAV + MP3",
        "es": "Audio SDL_mixer  ·  WAV + MP3",
        "de": "Audio SDL_mixer  ·  WAV + MP3",
        "it": "Audio SDL_mixer  ·  WAV + MP3",
        "pt": "Áudio SDL_mixer  ·  WAV + MP3",
        "nl": "Audio SDL_mixer  ·  WAV + MP3",
        "pl": "Audio SDL_mixer  ·  WAV + MP3",
        "tr": "Audio SDL_mixer  ·  WAV + MP3",
        "sv": "Audio SDL_mixer  ·  WAV + MP3",
        "no": "Audio SDL_mixer  ·  WAV + MP3",
        "da": "Audio SDL_mixer  ·  WAV + MP3",
        "ru": "Аудио SDL_mixer  ·  WAV + MP3",
    },
    "tech_4": {
        "fr": "Entrées clavier & manette (hot-plug)",
        "en": "Keyboard & gamepad input (hot-plug)",
        "es": "Entrada teclado y mando (hot-plug)",
        "de": "Tastatur- & Gamepad-Eingabe (Hot-Plug)",
        "it": "Input tastiera e controller (hot-plug)",
        "pt": "Entrada teclado e comando (hot-plug)",
        "nl": "Toetsenbord- & controllerinvoer (hot-plug)",
        "pl": "Klawiatura i pad (hot-plug)",
        "tr": "Klavye ve kol girişi (hot-plug)",
        "sv": "Tangentbord & handkontroll (hot-plug)",
        "no": "Tastatur og kontroller (hot-plug)",
        "da": "Tastatur og controller (hot-plug)",
        "ru": "Клавиатура и геймпад (hot-plug)",
    },
    "tech_5": {
        "fr": "Sprites générés / assets pixel art",
        "en": "Generated sprites / pixel art assets",
        "es": "Sprites generados / assets pixel art",
        "de": "Generierte Sprites / Pixel-Art-Assets",
        "it": "Sprite generati / asset pixel art",
        "pt": "Sprites gerados / assets pixel art",
        "nl": "Gegenereerde sprites / pixel art assets",
        "pl": "Wygenerowane sprite'y / assety pixel art",
        "tr": "Üretilmiş sprite / pixel art varlıklar",
        "sv": "Genererade sprites / pixel art-tillgångar",
        "no": "Genererte sprites / pixel art-ressurser",
        "da": "Genererede sprites / pixel art-assets",
        "ru": "Сгенерированные спрайты / pixel art",
    },
    "thanks_h": {
        "fr": "REMERCIEMENTS", "en": "THANKS", "es": "AGRADECIMIENTOS", "de": "DANKSAGUNG",
        "it": "RINGRAZIAMENTI", "pt": "AGRADECIMENTOS", "nl": "DANKWOORD", "pl": "PODZIĘKOWANIA",
        "tr": "TEŞEKKÜRLER", "sv": "TACK", "no": "TAKK", "da": "TAK", "ru": "БЛАГОДАРНОСТИ",
    },
    "thanks_1": {
        "fr": "À tous les joueurs qui montent",
        "en": "To every player who climbs",
        "es": "A todos los jugadores que siguen subiendo",
        "de": "An alle Spieler, die weiter aufsteigen",
        "it": "A tutti i giocatori che salgono ancora",
        "pt": "A todos os jogadores que sobem",
        "nl": "Aan alle spelers die blijven klimmen",
        "pl": "Wszystkim graczom, którzy wspinają się",
        "tr": "Bir aşama daha tırmanan",
        "sv": "Till alla spelare som klättrar vidare",
        "no": "Til alle spillere som klatrer videre",
        "da": "Til alle spillere, der klatrer",
        "ru": "Всем игрокам, что проходят",
    },
    "thanks_2": {
        "fr": "encore un stage de plus",
        "en": "one more stage",
        "es": "una fase más",
        "de": "noch eine Stage weiter",
        "it": "ancora un livello",
        "pt": "mais uma fase",
        "nl": "nog een stage verder",
        "pl": "o jeszcze jeden etap",
        "tr": "tüm oyunculara",
        "sv": "en bana till",
        "no": "en bane til",
        "da": "en bane mere",
        "ru": "ещё один этап",
    },
    "license_h": {
        "fr": "LICENCE", "en": "LICENSE", "es": "LICENCIA", "de": "LIZENZ", "it": "LICENZA",
        "pt": "LICENÇA", "nl": "LICENTIE", "pl": "LICENCJA", "tr": "LİSANS", "sv": "LICENS",
        "no": "LISENS", "da": "LICENS", "ru": "ЛИЦЕНЗИЯ",
    },
    "license_b": {
        "fr": "Free to play  ·  Open source",
        "en": "Free to play  ·  Open source",
        "es": "Gratis  ·  Código abierto",
        "de": "Kostenlos  ·  Open Source",
        "it": "Gratuito  ·  Open source",
        "pt": "Grátis  ·  Código aberto",
        "nl": "Gratis te spelen  ·  Open source",
        "pl": "Darmowa  ·  Open source",
        "tr": "Ücretsiz  ·  Açık kaynak",
        "sv": "Gratis  ·  Öppen källkod",
        "no": "Gratis  ·  Åpen kildekode",
        "da": "Gratis  ·  Open source",
        "ru": "Бесплатно  ·  Открытый код",
    },
    "tagline": {
        "fr": "No quarter given. No continue forever.",
        "en": "No quarter given. No continue forever.",
        "es": "Sin cuartel. Sin continues eternos.",
        "de": "Keine Gnade. Kein endloses Continue.",
        "it": "Nessuna pietà. Nessun continue eterno.",
        "pt": "Sem misericórdia. Sem continues eternos.",
        "nl": "Geen genade. Geen eindeloze continues.",
        "pl": "Bez litości. Bez wiecznych continue.",
        "tr": "Merhamet yok. Sonsuz continue yok.",
        "sv": "Ingen nåd. Inga ändlösa continues.",
        "no": "Ingen nåde. Ingen evige continues.",
        "da": "Ingen nåde. Ingen uendelige continues.",
        "ru": "Без пощады. Без вечных continue.",
    },
}

def t_credits(key):
    entry = CREDITS.get(key)
    if not entry:
        return key
    return entry.get(_lang) or entry.get("en") or key

def get_credits_lines():
    """Build credits scroll lines for current language."""
    return [
        ("title", "PHENIX REBIRTH"),
        ("blank", ""),
        ("blank", ""),
        ("sub", t("subtitle")),
        ("blank", ""),
        ("blank", ""),
        ("blank", ""),
        ("header", t_credits("dev_h")),
        ("body", "Franck Fornasari (Kraran)"),
        ("blank", ""),
        ("blank", ""),
        ("header", t_credits("beta_h")),
        ("body", t_credits("beta_names")),
        ("blank", ""),
        ("blank", ""),
        ("header", t_credits("assist_h")),
        ("body", "Grok  —  xAI"),
        ("body", "Claude  —  Anthropic"),
        ("blank", ""),
        ("blank", ""),
        ("header", t_credits("original_h")),
        ("body", "Phoenix (1980 - Taito)"),
        ("body", "Amstar Electronics / Centuri / Taito"),
        ("body", "Pleiades (1981 - Tehkan)"),
        ("blank", ""),
        ("body", t_credits("original_thanks_1")),
        ("body", t_credits("original_thanks_2")),
        ("blank", ""),
        ("blank", ""),
        ("header", t_credits("music_h")),
        ("body", "Phenix - Eternal Dawn I (Opening)"),
        ("body", "Phenix - Eternal Dawn II (Game Over)"),
        ("body", "Phenix - Last Coin (Credits)"),
        ("body", "Phoenix - Nostalgie interdite (Start)"),
        ("body", "Phoenix - Nostalgie pour Elise (Final)"),
        ("body", "Eternal Dawn (Lyra Voss)"),
        ("body", "What We Lost (Lyra Voss)"),
        ("body", "Oldest Fear (Lyra Voss)"),
        ("body", "When We Looked Up (Lyra Voss)"),
        ("body", "No Mercy Left (Lyra Voss)"),
        ("body", t_credits("music_suno")),
        ("blank", ""),
        ("blank", ""),
        ("header", t_credits("voice_h")),
        ("body", t_credits("voice_1")),
        ("blank", ""),
        ("blank", ""),
        ("header", t_credits("tech_h")),
        ("body", t_credits("tech_1")),
        ("body", t_credits("tech_2")),
        ("body", t_credits("tech_3")),
        ("body", t_credits("tech_4")),
        ("body", t_credits("tech_5")),
        ("blank", ""),
        ("blank", ""),
        ("header", t_credits("thanks_h")),
        ("body", t_credits("thanks_1")),
        ("body", t_credits("thanks_2")),
        ("blank", ""),
        ("blank", ""),
        ("header", t_credits("license_h")),
        ("body", t_credits("license_b")),
        ("body", "github.com/Kraran/PhenixRebirth"),
        ("body", "kraran.itch.io/phenix-rebirth"),
        ("blank", ""),
        ("blank", ""),
        ("sub", t_credits("tagline")),
        ("blank", ""),
        ("blank", ""),
        ("blank", ""),
        ("body", t("press_any")),
        ("blank", ""),
        ("blank", ""),
    ]

# The Adventure: French and English here, the other languages in assets/lang/<code>.json (see _load_lang_files).
# A new key shows the English text in a language until its file has it.
_ADVENTURE_TEXTS = {
    "story_gate_title": ("CHOISIS UNE SAUVEGARDE", "SELECT A SAVE"),
    "story_slot_empty": ("VIDE - NOUVELLE AVENTURE", "EMPTY - NEW ADVENTURE"),
    "story_hull_empty": ("VIDE", "EMPTY"),
    "story_slot_damaged": ("SAUVEGARDE ILLISIBLE", "UNREADABLE SAVE"),
    "story_slot_act": ("ACTE {n}", "ACT {n}"),
    "story_slot_delete": ("SUPPRIMER", "DELETE"),
    "story_slot_fallen": ("TOMBÉ AU COMBAT", "FALLEN IN BATTLE"),
    "story_slot_fallen_msg": ("Cette aventure est terminée. Supprime-la pour libérer la place.",
                              "This adventure is over. Delete it to free the slot."),
    "story_slot_damaged_msg": ("Fichier abîmé : supprime-le pour recommencer.",
                               "Damaged file: delete it to start over."),
    "story_name_title": ("NOM DU PILOTE", "PILOT NAME"),
    "story_name_empty": ("Entre au moins une lettre.", "Enter at least one letter."),
    "story_mode_title": ("CHOIX DU MODE", "CHOOSE A MODE"),
    "story_mode_novice": ("NOVICE", "NOVICE"),
    "story_mode_novice_d": ("3 vies au départ (une 4e à l'atelier). Échec : sans gain, et 2% de tes points perdus.",
                            "3 lives to start (a 4th in the workshop). Failure: no gain and 2% of your points lost."),
    "story_mode_normal": ("NORMAL", "NORMAL"),
    "story_mode_veteran": ("VÉTÉRAN", "VETERAN"),
    "story_mode_normal_d": ("Échec : retour à l'atelier, sans gain et 5% de tes points perdus.",
                            "Failure: back to the workshop, no gain and 5% of your points lost."),
    "story_mode_veteran_d": ("Ancrage quantique inachevé : si tu tombes, c'est définitif.",
                             "Quantum anchor unfinished: if you fall, it is for good."),
    "story_intro_hint": ("A/Entrée  suite   Haut / Bas  vitesse   B/Échap  passer",
                         "A/Enter  next   Up / Down  speed   B/Esc  skip"),
    "story_intro_last": ("A/Entrée  commencer   Haut / Bas  vitesse   B/Échap  passer",
                         "A/Enter  start   Up / Down  speed   B/Esc  skip"),
    "story_log_intro": ("Revoir l'introduction", "Watch the introduction again"),
    "story_log_goal": ("OBJECTIF : {name}", "GOAL: {name}"),
    "story_log_head_scenes": ("SCÈNES À REVOIR", "SCENES TO WATCH AGAIN"),
    "story_log_head_log": ("JOURNAL DE BORD", "LOGBOOK"),
    "story_log_scene": ("Revoir : {title}", "Watch again: {title}"),
    "story_scene_last": ("A/Entrée  décoller   Haut / Bas  vitesse   B/Échap  passer",
                         "A/Enter  take off   Up / Down  speed   B/Esc  skip"),
    "story_scene_end": ("A/Entrée  fermer   Haut / Bas  vitesse   B/Échap  passer",
                        "A/Enter  close   Up / Down  speed   B/Esc  skip"),
    "story_scene_dome_1_t": ("Dôme I : l'épave du Shield", "Dome I: the Shield wreck"),
    "story_scene_sortie_t": ("Bestiaire I : les oiseaux bleus", "Bestiary I: the blue birds"),
    # the mission map: the sections, the suggested mission, what opens a locked one
    "story_grp_story": ("HISTOIRE", "STORY"),
    "story_grp_hunt": ("CHASSES · REJOUABLES", "HUNTS · REPLAYABLE"),
    "story_grp_extra": ("BONUS ET OPTIONS", "BONUS AND OPTIONAL"),
    "story_grp_final": ("BONUS DE FIN", "END BONUS"),
    "story_next": ("SUIVANTE", "NEXT"),
    "story_unlock_after": ("S'ouvre après : {name}", "Opens after: {name}"),
    "story_scene_best2_t": ("Bestiaire II : les oiseaux kaki", "Bestiary II: the khaki birds"),
    "story_scene_best3_t": ("Bestiaire III : les gargouilles", "Bestiary III: the gargoyles"),
    "story_scene_best4_t": ("Bestiaire IV : les gargouilles sombres", "Bestiary IV: the dark gargoyles"),
    "story_scene_bestboss_t": ("Bestiaire V : le commandant avioïde", "Bestiary V: the Avioid commander"),
    "story_scene_paint_1_t": ("Peinture I : l'atelier de Wallems", "Paint I: Wallems' workshop"),
    "story_scene_bar_t": ("Bar de la station Phobos", "Phobos station bar"),
    "story_scene_door": ("A/Entrée  jouer (Add-On)   Haut / Bas  vitesse   B/Échap  passer",
                         "A/Enter  play (Add-On)   Up / Down  speed   B/Esc  skip"),
    "story_mode_hint": ("Gauche / Droite  choisir   A/Entrée  commencer   B/Échap  retour",
                        "Left / Right  choose   A/Enter  start   B/Esc  back"),
    "story_pilot": ("PILOTE", "PILOT"),
    "story_shop_speed60": ("Vitesse 60%", "Speed 60%"),
    # Loot items of the Adventure (single use, one per Act): name, effect, description
    "item_singularity_name": ("Singularity Core", "Singularity Core"),
    "item_singularity_effect": ("Cadence de tir ×2", "Fire rate ×2"),
    "item_singularity_desc": ("Libère la puissance destructrice des armes du vaisseau.",
                              "Unleashes the destructive power of the ship's weapons."),
    "item_genesis_name": ("Noyau Genesis", "Genesis Core"),
    "item_genesis_effect": ("Vie supplémentaire", "Extra life"),
    "item_genesis_desc": ("Permet au vaisseau de renaître une fois après sa destruction.",
                          "Lets the ship be reborn once after it is destroyed."),
    "item_hyperion_name": ("Réacteur Hyperion", "Hyperion Reactor"),
    "item_hyperion_effect": ("Vitesse +40 %", "Speed +40 %"),
    "item_hyperion_desc": ("Déchaîne une poussée énergétique qui propulse le vaisseau à une vitesse extrême.",
                           "Unleashes a burst of energy that drives the ship to extreme speed."),
    "item_tesla_name": ("Tesla Seal", "Tesla Seal"),
    "item_tesla_effect": ("Immunité électrique", "Electric immunity"),
    "item_tesla_desc": ("Protège intégralement le vaisseau contre les décharges électriques.",
                        "Fully protects the ship against electric discharges."),
    # the two-dimensional impulse reactors: one per hull, never used up (BONUS missions)
    "item_reactor_shield_name": ("Réacteur 2D (Shield)", "2D Reactor (Shield)"),
    "item_reactor_shield_effect": ("Vol haut / bas", "Up / down flight"),
    "item_reactor_shield_desc": ("Réacteur à impulsion bidimensionnelle, pour le Shield uniquement : il vole aussi "
                                 "vers le haut et vers le bas, dans le tiers inférieur de l'écran. Définitif.",
                                 "Two-dimensional impulse reactor, for the Shield only: it also flies up and down "
                                 "in the lower third of the screen. Permanent."),
    "item_reactor_phenix_name": ("Réacteur 2D (Phenix)", "2D Reactor (Phenix)"),
    "item_reactor_phenix_effect": ("Vol haut / bas", "Up / down flight"),
    "item_reactor_phenix_desc": ("Réacteur à impulsion bidimensionnelle, pour le Phenix uniquement : il vole aussi "
                                 "vers le haut et vers le bas, dans le tiers inférieur de l'écran. Définitif.",
                                 "Two-dimensional impulse reactor, for the Phenix only: it also flies up and down "
                                 "in the lower third of the screen. Permanent."),
    "story_reactor_lost": ("Réacteur perdu : attrape-le ET finis la mission.",
                           "Reactor lost: catch it AND finish the mission."),
    "story_item_single": ("USAGE UNIQUE", "SINGLE USE"),
    "story_item_permanent": ("PERMANENT", "PERMANENT"),
    "story_item_installed": ("INSTALLÉ", "INSTALLED"),
    "story_item_caught": ("OBJET RÉCUPÉRÉ : {name}", "ITEM CAUGHT: {name}"),
    "story_item_found": ("Nouvel objet au hangar : {name}", "New item in the hangar: {name}"),
    "story_log_best3": ("Bestiaire — gargouilles archivées. Atelier des murs ouvert.",
                        "Bestiary — gargoyles filed. Walls workshop open."),
    "story_log_gate": ("Acte 1 terminé. Le Phenix t'attend dans l'acte suivant.",
                       "Act 1 complete. The Phenix waits in the next act."),
    "story_fail_pen": ("Échec · -{pts} PTS", "Failed · -{pts} PTS"),
    "story_fail_none": ("Échec · aucune perte", "Failed · nothing lost"),
    "story_fell_msg": ("{name} est tombé au combat.", "{name} fell in battle."),
    "story_delete_title": ("SUPPRIMER CETTE AVENTURE ?", "DELETE THIS ADVENTURE?"),
    "story_delete_warn": ("Cette action est définitive.", "This cannot be undone."),
    "story_leave_title": ("QUITTER L'AVENTURE ?", "LEAVE THE ADVENTURE?"),
    "story_leave_ask": ("Retourner au jeu normal ?", "Go back to the normal game?"),
    "story_leave_warn": ("Les sauvegardes de l'aventure sont conservées.", "Your adventure saves are kept."),
    "story_yes": ("OUI", "YES"),
    "story_no": ("NON", "NO"),
}
# Intro of the Adventure and its scenes, in French (the English and the other languages: assets/lang/<code>.json).
# "\n" ends a line, an empty line is a pause; {name} is the pilot's name.
_INTRO_FR = {
    "story_intro_1": (
        "Tout a commencé le 1er juin 2169 par le silence.\n"
        "\n"
        "À 11 h 42, les communications avec la station scientifique avancée TR-01 Huygens, "
        "sur Triton, en orbite de Neptune, ont brutalement cessé.\n"
        "\n"
        "Pas de signal de détresse.\n"
        "Pas d'alerte.\n"
        "\n"
        "La transmission a été coupée en pleine conversation sur la qualité des rations alimentaires…"
    ),
    "story_intro_2": (
        "On ne le savait pas encore, mais c'était la première rencontre de l'humanité "
        "avec une espèce intelligente extraterrestre.\n"
        "\n"
        "91 personnes vivaient sur la station Huygens. 91 hommes et femmes, "
        "morts dans la destruction soudaine de leur habitat…\n"
        "\n"
        "Dans les mois qui ont suivi, toutes les bases humaines des systèmes extérieurs "
        "ont été détruites par ceux que nous allions appeler les Avioïdes. "
        "Des centaines de milliers de morts en quelques semaines. "
        "L'EDF (Earth Defense Force) a été balayée.\n"
        "\n"
        "Pas de langage.\n"
        "Pas de communication.\n"
        "Aucune revendication.\n"
        "\n"
        "Uniquement des attaques, et la destruction méthodique et systématique "
        "de tout ce qui est humain."
    ),
    "story_intro_3": (
        "Sans Mars, les Avioïdes nous auraient balayés et l'humanité n'existerait plus.\n"
        "\n"
        "Mars, avec l'aide de Grok 294.5, la super-intelligence qui dirige la planète, "
        "avait construit un nouveau type de vaisseau de combat : les chasseurs EDF42-Shield, "
        "que tout le monde appelle simplement Shield.\n"
        "\n"
        "Grâce à eux, et à une poignée de pilotes prêts à mourir, "
        "les Avioïdes ont été contenus… un moment.\n"
        "\n"
        "Mais petit à petit, les Shields ont tous été détruits, "
        "les uns après les autres, par des hordes infinies d'ennemis."
    ),
    "story_intro_4": (
        "Aujourd'hui, deux ans après la destruction de la station Huygens, "
        "le dernier Shield a été détruit et je suis le seul pilote de Shield encore en vie.\n"
        "\n"
        "Je me rends sur Phobos, dans une station de recherche où, paraît-il, "
        "il reste un prototype de Shield. C'est celui qui sert au professeur Kamarasov "
        "pour ses recherches sur l'intrication quantique macroscopique.\n"
        "\n"
        "Kamarasov et Grok 294.5 ont équipé l'EDF-Shield-NX01 de leur dispositif fabuleux : "
        "l'ancrage quantique. Quand le Shield-NX01 est détruit, son double quantique "
        "réapparaît à la base, avec son pilote ! Chaque mission rend la suite moins périlleuse.\n"
        "\n"
        "L'espoir renaît. À bord de ce prototype à peine capable de voler, "
        "je peux renverser le cours de l'histoire, moi, {name}, j'en suis maintenant certain."
    ),
    "story_intro_4v": (
        "Aujourd'hui, deux ans après la destruction de la station Huygens, "
        "le dernier Shield a été détruit et je suis le seul pilote de Shield encore en vie.\n"
        "\n"
        "Je me rends sur Phobos, dans une station de recherche où il reste un prototype de Shield, "
        "l'EDF-Shield-NX01. Le professeur Kamarasov y travaillait sur l'intrication quantique "
        "macroscopique, avec Grok 294.5.\n"
        "\n"
        "Mais un drone espion avioïde s'était glissé dans la station. "
        "Le professeur Kamarasov a été tué avant d'avoir pu finaliser son invention.\n"
        "\n"
        "L'ancrage quantique n'a jamais été terminé. Si le NX01 est détruit, "
        "il ne reviendra pas. Et son pilote non plus.\n"
        "\n"
        "Il y a peu d'espoir. Mais à bord de ce prototype à peine capable de voler, "
        "je peux encore renverser le cours de l'histoire, moi, {name}, j'en suis maintenant certain."
    ),
}
_INTRO_FR["story_scene_dome_1"] = (
    'De rares survivants, échappés des colonies ravagées des lunes de Jupiter, affirment avoir aperçu la carcasse d’un EDF42-Shield dérivant en orbite haute autour de la géante gazeuse. Leurs récits concordent sur l’essentiel : la coque est éventrée de part en part, les propulseurs sont morts, et la dérive lente de l’épave dessine déjà une ellipse instable qui finira par la précipiter dans les bandes de nuages. Pourtant, le générateur de bouclier pourrait encore être récupérable — à condition que le cœur n’ait pas cédé sous le feu des Avioïdes.\n\n'
    'Il nous faut tenter de le ramener. Un bouclier encore fonctionnel, même endommagé, changerait le rapport de force sur tout le secteur. Les survivants parlent d’un clignotement intermittent dans la baie technique, d’une lueur froide qui s’allume encore par à-coups, comme si le système refusait de mourir. Personne n’a pu s’approcher assez près pour le confirmer. Les balises de détresse se sont tues depuis des semaines, et les dernières transmissions n’étaient plus que du bruit.\n\n'
    'Le problème, c’est qu’entre nous et l’épave s’étend tout un secteur sous contrôle avioïde. Leurs patrouilles quadrillent les corridors d’approche, leurs nids orbitaux surveillent les points de Lagrange, et la moindre signature de propulsion au-delà de la ligne de débris attire déjà une réponse. Atteindre la carcasse exigera une trajectoire précisément calculée, puis une extraction sous silence radio. Si le générateur tient, nous repartirons avec lui. S’il a cédé, nous n’aurons fait que confirmer la malédiction qui pèse sur la race humaine.'
)
_INTRO_FR["story_scene_sortie"] = (
    'Mars brûle de son éternel rouge ; en orbite de Mars, sur Phobos, somnole le NX01. Depuis la baie de Phobos, les capteurs relèvent des signatures minuscules, nombreuses, qui tournent au-dessus des cratères en se jouant des blocs d’astéroïdes. Ce sont des Avioïdes. Des oiseaux bleus, disent les rares survivants, à cause de la teinte de leur peau écailleuse, un bleu d’ardoise, un bleu de nuit, et de ces lueurs rouges qui couvent dans leurs yeux et dans leur poitrine.\n\n'
    'Personne ne sait ce qu’ils cherchent. Ils ne communiquent pas, ils n’exigent rien. Ils patrouillent, ils plongent, ils déchirent. Avec leurs ailes de cuir tendu, leurs serres incandescentes et leurs armes à plasma, ils ont mis en pièces plus de Shields que je n’ai d’heures de vol. Ce sont les éclaireurs de la horde, les plus rapides, les plus nombreux, et c’est toujours par eux que tout commence.\n\n'
    'Alors tant pis si le NX01 tient à peine en l’air. Il faut bien commencer par quelque part. Je vais sortir, les affronter un par un, et regarder de près ce qu’ils sont, car on ne bat que ce qu’on connaît bien. Si l’ancrage quantique fait ce que Kamarasov a promis, je reviendrai avec de quoi remplir le premier jeu de données. Sinon… eh bien, je n’aurai plus à m’en soucier.'
)
_INTRO_FR["story_scene_best2"] = (
    'Les Bleus ne sont pas les seuls. Sur les relevés de la première sortie, d’autres signatures reviennent, plus denses, plus vives, loin de Mars, au-dessus d’une lune de Jupiter que la géante écrase de sa masse rayée. Ce sont encore des Avioïdes. Des oiseaux kaki, disent les rares survivants, à cause du vert militaire de leur peau, un vert de blindage, un vert de mousse sombre, et de ces braises orange qui brillent dans leurs yeux et au creux de leur poitrine.\n\n'
    'Là où les Bleus plongent en ligne, les Kakis arrivent en grappes et changent de cap sans prévenir. Leurs ailes de cuir battent plus vite, leurs serres claquent plus tôt, et leurs tirs de plasma se rapprochent. Ils se perdent dans la poussière des stations détruites. On ne les voit pas venir, ou alors trop tard.\n\n'
    'Cette fois, je ne sors pas pour regarder. Je sors pour apprendre à les battre. Ce qu’il y a derrière ces yeux orange, je le saurai en les voyant tomber, un par un, et chaque page ajoutée au Bestiaire rendra la suite moins périlleuse.'
)
_INTRO_FR["story_scene_best3"] = (
    'Les Kakis ne sont pas les seuls à rôder. Plus loin, dans les anneaux de Saturne, les capteurs relèvent une signature que je ne reconnais pas. Plus massive, plus lente, et d’une froideur étrange. Ce ne sont plus des oiseaux. Les rares survivants parlent de gargouilles, à cause de leur carcasse de métal sombre, hérissée de plaques, et de ces yeux rouges qui s’allument sans un bruit, au fond d’un masque de pierre et d’acier.\n\n'
    'Les Bleus plongent en ligne, les Kakis arrivent en grappes. Les gargouilles, elles, ne forment rien. Elles dérivent seules entre les blocs de glace, patientes, puis fondent sur la première lueur de moteur qu’elles croisent. Leurs ailes encaissent les tirs comme un blindage, et si l’on tarde à les abattre, elles repoussent. Ce que le feu a arraché, la machine le reconstruit.\n\n'
    'Alors il faudra frapper vite, et frapper juste. Je sais ce que je risque, à tourner dans leurs anneaux avec un vaisseau qui tient à peine en l’air. Mais chaque gargouille tombée remplira une page de plus du Bestiaire, et m’apprendra comment venir à bout des suivantes. Si l’ancrage quantique fait ce que Kamarasov a promis, je reviendrai avec de quoi les faire plier. Sinon…'
)
_INTRO_FR["story_scene_best4"] = (
    'Les gargouilles ne sont pas les dernières. Bien au-delà de Saturne, là où le Soleil n’est plus qu’une étoile parmi d’autres, devant la pâle géante de glace d’Uranus, les relevés signalent des échos plus nombreux, plus vifs, presque invisibles. Ce sont encore des gargouilles, mais d’un violet si profond qu’il en paraît noir, un violet qui boit la lumière et ne laisse rien voir de leur carcasse. Seuls leurs yeux rouges les trahissent, deux braises fixes qui s’approchent bien plus vite qu’elles ne le devraient.\n\n'
    'Les survivants n’aiment pas en parler. Ceux qui l’ont fait disent qu’elles chassent en meute, qu’elles frappent avant même qu’on les ait vues, et que leurs ailes, quand elles se déploient, avalent jusqu’à la dernière lueur de la géante de glace. Certains jurent qu’elles repoussent plus vite que la gargouille. D’autres ne jurent plus de rien.\n\n'
    'Je ne sais pas si le NX01 est fait pour ça. Mais le Bestiaire n’aura de valeur que s’il est complet, et il ne le sera pas tant que cette page restera blanche. Alors j’y vais, avec la peur au ventre et le doigt sur la détente. Si l’ancrage quantique tient sa promesse, je reviendrai avec ce qu’il manque. Sinon, au moins, je n’aurai pas eu à le raconter.'
)
_INTRO_FR["story_scene_bestboss"] = (
    'Il reste une page du Bestiaire que je n’ai pas osé ouvrir. Tout au bout de l’espace connu, en orbite de Neptune, au-dessus de tempêtes bleues qui s’enroulent sur elles-mêmes depuis des millions d’années, les relevés ne signalent plus des meutes mais un seul écho, immense et immobile. Une soucoupe noire, craquelée comme une vieille cuirasse, ceinte de feux rouges qui pulsent lentement. Au sommet de son dôme, derrière une baie obscure, on devine une créature tentaculaire que personne n’a pu approcher sans y laisser la vie.\n\n'
    'C’est lui qui commande : le cerveau télépathique, le centre de l’intelligence collective des Avioïdes. Les Bleus et les Kakis surgissent sans cesse autour de la soucoupe et plongent sur quiconque s’en approche. Terré en son cœur, derrière le blindage, il n’apparaît que lorsque la voie est dégagée, et il suffit alors d’un seul tir. Un seul. Encore faut-il l’atteindre. Nous en avons déjà abattu un. Un autre a pris sa place, plus coriace, puis un autre après lui.\n\n'
    'Je ne sais pas si l’on peut vraiment vaincre une chose pareille. Mais chaque fois qu’il tombera, je pourrai écrire une ligne de plus, et chaque ligne rendra la suivante moins incertaine. Alors j’y vais. Si l’ancrage quantique tient bon, je lui dirai ce que je pense de son élevage. Sinon, ce sera au prochain pilote de remplir la dernière page.'
)
def _veteran_text(key, old, new):
    """The Veteran version of a scene of the first Acts: the same text, but where the quantum anchor was to bring the pilot back
    (Kamarasov is dead in that mode, the anchor was never finished) the pilot knows nothing will."""
    assert old in _INTRO_FR[key], key
    return _INTRO_FR[key].replace(old, new)


_INTRO_FR["story_scene_sortie_v"] = _veteran_text(
    "story_scene_sortie",
    "Si l’ancrage quantique fait ce que Kamarasov a promis, je reviendrai avec de quoi remplir le premier jeu de données.",
    "Il n’y a pas d’ancrage pour me ramener : Kamarasov est mort avant de l’achever. Si je reviens, ce sera avec de quoi remplir le premier jeu de données.")
_INTRO_FR["story_scene_best3_v"] = _veteran_text(
    "story_scene_best3",
    "Si l’ancrage quantique fait ce que Kamarasov a promis, je reviendrai avec de quoi les faire plier.",
    "Il n’y a pas d’ancrage pour me ramener. Si je reviens, ce sera avec de quoi les faire plier.")
_INTRO_FR["story_scene_best4_v"] = _veteran_text(
    "story_scene_best4",
    "Si l’ancrage quantique tient sa promesse, je reviendrai avec ce qu’il manque.",
    "Sans ancrage, rien ne me ramènera si je tombe. Si je reviens, ce sera avec ce qu’il manque.")
_INTRO_FR["story_scene_bestboss_v"] = _veteran_text(
    "story_scene_bestboss",
    "Si l’ancrage quantique tient bon, je lui dirai ce que je pense de son élevage.",
    "Sans ancrage, personne ne me ramènera si je tombe. Si je reviens, je lui dirai ce que je pense de son élevage.")
_INTRO_FR["story_scene_paint_1"] = (
    'L’atelier clandestin du vieux Wallems, creusé dans le flanc de l’astéroïde 434-Hungaria, tourne encore. Malgré l’invasion. Malgré les patrouilles. On y voit toujours des coques posées sur tréteaux, des bidons ouverts, des masques penchés sur le métal…\n\n'
    'Je ne suis pas assez fou pour tenter de franchir les hordes d’Avioïdes qui quadrillent le secteur, rang après rang, rien que pour faire repeindre mon vaisseau. Non. Je ne le suis pas.\n\n'
    'Et pourtant la rumeur tient. Wallems prend encore les commandes, choisit ses teintes uniques à l’œil, et livre des coques magnifiques, le tout avec en fond sonore des trompettes flamboyantes…\n'
    'Non, je n’irai pas, ce serait du délire…'
)
_INTRO_FR["story_scene_bar"] = (
    'La porte du sas siffle en s’ouvrant, libérant une bouffée d’air recyclé qui sent le café et le métal rouillé. '
    'Je pose le pied sur le plancher grinçant du Dernier Rempart, le bar de la station Phobos.\n\n'
    'Autour de moi, c’est un chaos rouillé de néons roses et bleus qui clignotent sur des bornes d’arcade vintage. '
    'Des écrans cathodiques connectés à de vieilles consoles de jeux crachotent des scores en pixels verts, '
    'alors qu’une vieille chanson synthwave grésille dans les haut-parleurs.\n\n'
    'Je m’avance entre les tables. Personne ne me regarde. Ici, à la frontière de la ceinture d’astéroïdes, '
    'tout le monde a une histoire, et personne ne pose de questions.\n\n'
    'C’est l’endroit parfait pour oublier que l’humanité est menacée de disparition.\n\n'
    'Je m’approche d’une borne d’arcade du jeu *Phoenix* de Taito, dans le coin le plus sombre. '
    'Un frisson me parcourt la nuque. Sur l’écran noir, une ligne de texte clignote lentement :\n\n'
    'FREE PLAY. APPUYEZ SUR SELECT(5) POUR METTRE UN CRÉDIT PUIS SUR START(1) POUR JOUER.\n\n'
    'Je suis les consignes.\n\n'
    'Et la partie commence…'
)
for _k, _v in _INTRO_FR.items():
    _ADVENTURE_TEXTS[_k] = (_v, _v)

# --- Bestiary (French and English; the other languages in assets/lang/<code>.json) ---
_ADVENTURE_TEXTS.update({
    "story_best": ("BESTIAIRE", "BESTIARY"),
    "story_tab_best": ("BESTIAIRE", "BESTIARY"),
    "story_hint_best": ("Haut / Bas  choisir   Gauche / Droite  écran   B/Échap  retour",
                        "Up / Down  choose   Left / Right  pane   B/Esc  back"),
    # a lost mission: the quantum anchor brings the ship back to the base (src/anchor_fx.py)
    "story_anchor_title": ("ANCRAGE QUANTIQUE", "QUANTUM ANCHOR"),
    "story_anchor_sub": ("Retour à la base…", "Back to base…"),
    # Extras tab of the Adventure: Options / Achievements / Jukebox / Credits, the screens of the main menu
    "story_extras": ("EXTRAS", "EXTRAS"),
    "story_hint_extras": ("Haut / Bas  choisir   A/Entrée  ouvrir   Gauche / Droite  écran   B/Échap  retour",
                          "Up / Down  choose   A/Enter  open   Left / Right  pane   B/Esc  back"),
    "story_door_options": ("Affichage, son, musique, langue et commandes. Les réglages valent pour tout le jeu.",
                           "Display, sound, music, language and controls. The settings are for the whole game."),
    "story_door_jukebox": ("Réécouter les musiques du jeu et revoir la vidéo d'introduction.",
                           "Listen to the music of the game again and watch the introduction video."),
    "story_door_achievements": ("Tous les hauts faits du jeu, sur deux pages : l'Arcade et l'Aventure.",
                                "All the achievements of the game, on two pages: the Arcade and the Adventure."),
    "story_door_addon_t": ("BAR DE LA STATION PHOBOS", "PHOBOS STATION BAR"),
    "story_door_addon": ("Le Dernier Rempart et ses bornes d’arcade : le menu Add-On, pour choisir un jeu et lancer la partie.",
                         "The Last Bulwark and its arcade cabinets: the Add-On menu, to pick a game and start playing."),
    "story_door_credits": ("Les crédits du jeu, qui défilent à l'écran.", "The credits of the game, scrolling up the screen."),
    "story_best_empty": ("Aucun ennemi détruit pour l'instant.", "No enemy destroyed yet."),
    "story_best_count": ("Ennemis détruits : {n}", "Enemies destroyed: {n}"),
    "story_best_bonus": ("Bonus de maîtrise : +{pts} PTS par ennemi", "Mastery bonus: +{pts} PTS per enemy"),
    "story_cheat_on": ("Code UNLK : toutes les missions sont ouvertes. Plus aucune sauvegarde.",
                       "UNLK code: every mission is open. Nothing is saved any more."),
    "story_cheat_banner": ("TRICHE - PAS DE SAUVEGARDE", "CHEAT - NOT SAVED"),
    "story_cheat_nix": ("Code NIX2 : missions du Phenix validées, Phenix débloqué. Plus aucune sauvegarde.",
                        "Code NIX2: Phenix missions won, Phenix unlocked. Nothing is saved any more."),
    "story_cheat_act2": ("Code 2222 : tu es à l'acte 2. Plus aucune sauvegarde.",
                         "Code 2222: you are in Act 2. Nothing is saved any more."),
    "story_ship_label": ("VAISSEAU : {name}", "SHIP: {name}"),
    "story_m_dome1": ("Dôme I : l'épave du Shield", "Dome I: the Shield wreck"),
    "story_m_dome1_b": ("Trois vagues de Bleus, de plus en plus rapides. Une seule fois.",
                        "Three waves of Blues, each one faster. Once only."),
    "story_log_dome1": ("Dôme I — les Bleus sont vaincus.", "Dome I — the Blues are beaten."),
    "story_m_dome2": ("Dôme II : les Kakis", "Dome II: the Khakis"),
    "story_m_dome2_b": ("Trois vagues de Kakis, de plus en plus rapides. Une seule fois.",
                        "Three waves of Khakis, each one faster. Once only."),
    "story_log_dome2": ("Dôme II — les Kakis sont vaincus.", "Dome II — the Khakis are beaten."),
    "story_m_dome3": ("Dôme III : les Gargouilles", "Dome III: the Gargoyles"),
    "story_m_dome3_b": ("Trois vagues de Gargouilles, de plus en plus rapides. Une seule fois.",
                        "Three waves of Gargoyles, each one faster. Once only."),
    "story_log_dome3": ("Dôme III — les Gargouilles sont vaincues.", "Dome III — the Gargoyles are beaten."),
    "story_m_dome4": ("Dôme IV : les Gargouilles sombres", "Dome IV: the Dark Gargoyles"),
    "story_m_dome4_b": ("Trois vagues de Gargouilles sombres, de plus en plus rapides. Une seule fois.",
                        "Three waves of Dark Gargoyles, each one faster. Once only."),
    "story_log_dome4": ("Dôme IV — les Gargouilles sombres sont vaincues.", "Dome IV — the Dark Gargoyles are beaten."),
    "story_m_dome5": ("Dôme V : la nuée", "Dome V: the swarm"),
    "story_m_dome5_b": ("Les quatre ennemis ensemble, renouvelés sans cesse. Une seule fois.",
                        "All four enemies at once, replaced non-stop. Once only."),
    "story_log_dome5": ("Dôme V — la nuée est anéantie. Le dôme est en ligne.",
                        "Dome V — the swarm is wiped out. The dome is online."),
    "story_m_gate2": ("Passage à l'acte 2", "Gateway to Act 2"),
    "story_m_gate2_b": ("Un run complet, niveaux 11 à 15. Abats le boss. Une seule fois.",
                        "A full run, levels 11 to 15. Bring down the boss. Once only."),
    "story_log_gate2": ("Le boss est tombé. L'acte 2 commence.", "The boss is down. Act 2 begins."),
    "story_act_start": ("Acte {n} : le boss est tombé !", "Act {n}: the boss is down!"),
    "story_shop_dome_on": ("Dôme du Shield", "Shield dome"),
    "story_level": ("NIVEAU {n}", "LEVEL {n}"),
    "story_log_level": ("Niveau de la mission : {n}", "Mission level: {n}"),
    "story_wave_n": ("VAGUE {n}/{m}", "WAVE {n}/{m}"),
    "story_swarm_left": ("RESTE : {n}", "LEFT: {n}"),
    "story_best_bonus_boss": ("Bonus de maîtrise : +{pts} PTS par boss", "Mastery bonus: +{pts} PTS per boss"),
    "story_replay": ("REJOUABLE", "REPLAYABLE"),
    "story_log_kills": ("Ennemis détruits au total : {n}", "Enemies destroyed in total: {n}"),
    "story_log_kill_1": ("Ennemis détruits au total : {n}", "Enemies destroyed in total: {n}"),
    "story_b_bird1": ("AVIOÏDE ÉCLAIREUR", "SCOUT AVIOID"),
    "story_b_bird1_t": (
        "Le plus répandu des Avioïdes. Il vole en formation serrée et plonge sur le vaisseau "
        "le plus proche, sans jamais battre en retraite. Fragile, mais jamais seul.",
        "The most common Avioid. It flies in tight formation and dives at the nearest ship, "
        "never retreating. Fragile, but never alone."),
    "story_b_bird2": ("AVIOÏDE KAKI", "KHAKI AVIOID"),
    "story_b_bird2_t": (
        "Plus rapide et plus nombreux que l'éclaireur. Sa peau métallique kaki se confond avec la "
        "poussière des stations détruites.",
        "Faster and more numerous than the scout. Its khaki metallic skin blends with the dust "
        "of destroyed stations."),
    "story_b_garg3": ("GARGOUILLE", "GARGOYLE"),
    "story_b_garg3_t": (
        "Grand prédateur mécanique qui rôde sans formation. Ses ailes encaissent les tirs, "
        "mais elles repoussent si l'on tarde à l'abattre.",
        "A large mechanical predator that roams with no formation. Its wings soak up shots, "
        "but grow back if you wait too long to bring it down."),
    "story_b_garg4": ("GARGOUILLE SOMBRE", "DARK GARGOYLE"),
    "story_b_garg4_t": (
        "Plus rapide et plus nombreuse que la gargouille. Les pilotes qui l'ont croisée "
        "n'en parlent presque jamais.",
        "Faster and more numerous than the gargoyle. The pilots who met one hardly ever "
        "talk about it."),
    "story_b_boss": ("COMMANDANT AVIOÏDE", "AVIOID COMMANDER"),
    "story_b_boss_t": (
        "La forme de vie qui commande la soucoupe. Terrée en son cœur, derrière le blindage, elle ne se "
        "montre que lorsque la voie est dégagée. Un seul tir l'abat.",
        "The life form that commands the saucer. Hidden at its heart behind the armor, it only shows "
        "itself when the way is clear. A single shot brings it down."),
    # --- Act 2: the Phenix series (draft texts, to be reviewed)
    "story_ch2": ("ACTE 2 — LE RÉVEIL DU PHENIX", "ACT 2 — THE PHENIX AWAKENS"),
    # Act 2: the Bestiary mission of the commander (draft texts, to be reviewed)
    "story_m_bestboss": ("Bestiaire V : le commandant avioïde", "Bestiary V: the Avioid commander"),
    "story_m_bestboss_b": ("La soucoupe et son commandant (niveau 5). Rejouable, un niveau de plus à chaque victoire.",
                           "The saucer and its commander (level 5). Replayable, one level harder after each win."),
    "story_log_bestboss": ("Bestiaire — le commandant avioïde est traqué.", "Bestiary — the Avioid commander is hunted."),
    "story_m_ph1": ("Phenix I : le signal", "Phenix I: the signal"),
    "story_m_ph1_b": ("Bleus et Kakis, niveaux 16 et 17. Un signal vient de la zone interdite. Une seule fois.",
                      "Blues and Khakis, levels 16 and 17. A signal comes from the forbidden zone. Once only."),
    "story_log_ph1": ("Phenix I — le signal est localisé.", "Phenix I — the signal is located."),
    "story_m_ph2": ("Phenix II : le brouillage", "Phenix II: the jamming"),
    "story_m_ph2_b": ("La nuée au niveau 16 : les quatre ennemis ensemble. Une seule fois.",
                      "The swarm at level 16: all four enemies together. Once only."),
    "story_log_ph2": ("Phenix II — le brouillage est percé.", "Phenix II — the jamming is broken."),
    "story_m_ph3": ("Phenix III : le relais", "Phenix III: the relay"),
    "story_m_ph3_b": ("Gargouilles et Gargouilles sombres, niveaux 18 et 19. Une seule fois.",
                      "Gargoyles and Dark Gargoyles, levels 18 and 19. Once only."),
    "story_log_ph3": ("Phenix III — le relais est détruit.", "Phenix III — the relay is destroyed."),
    "story_m_ph4": ("Phenix IV : l'approche", "Phenix IV: the approach"),
    "story_m_ph4_b": ("Quatre vagues sans répit, niveaux 16 à 19. Une seule fois.",
                      "Four waves with no rest, levels 16 to 19. Once only."),
    "story_log_ph4": ("Phenix IV — la voie est ouverte.", "Phenix IV — the way is open."),
    "story_m_ph5": ("Phenix V : le réveil", "Phenix V: the awakening"),
    "story_m_ph5_b": ("Un run complet, niveaux 16 à 20. Abats le boss : le Phenix t'attend. Une seule fois.",
                      "A full run, levels 16 to 20. Bring down the boss: the Phenix is waiting. Once only."),
    "story_log_ph5": ("Phenix V — le boss est tombé. Le Phenix est à toi.",
                      "Phenix V — the boss is down. The Phenix is yours."),
    "story_phenix_gift": ("Le Phenix rejoint le hangar !", "The Phenix joins the hangar!"),
    # --- BONUS: the two-dimensional impulse reactor (waves in the way of Galaga)
    "story_m_bonus2d": ("BONUS : le réacteur à impulsion bidimensionnelle (Shield)",
                        "BONUS: the two-dimensional impulse reactor (Shield)"),
    "story_m_bonus2d_hud": ("BONUS : réacteur 2D (Shield)", "BONUS: 2D reactor (Shield)"),
    "story_m_bonus2d_b": ("Quatre vagues d'avioïdes de niveau 2. Le réacteur tombe une fois : attrape-le ET finis la mission. "
                          "Sinon, elle revient.",
                          "Four waves of level 2 avioids. The reactor falls once: catch it AND finish the mission. "
                          "Otherwise it comes back."),
    "story_m_bonus2dp": ("BONUS : le réacteur à impulsion bidimensionnelle (Phenix)",
                         "BONUS: the two-dimensional impulse reactor (Phenix)"),
    "story_m_bonus2dp_hud": ("BONUS : réacteur 2D (Phenix)", "BONUS: 2D reactor (Phenix)"),
    "story_m_bonus2dp_b": ("Les mêmes vagues, mais les avioïdes tirent bien plus. Le réacteur tombe une fois : attrape-le ET "
                           "finis la mission. Sinon, elle revient.",
                           "The same waves, but the avioids shoot a lot more. The reactor falls once: catch it AND finish "
                           "the mission. Otherwise it comes back."),
    "story_log_bonus2d": ("BONUS — vagues d'avioïdes de niveau 2 repoussées (Shield).",
                          "BONUS — the level 2 avioid waves are beaten (Shield)."),
    "story_log_bonus2dp": ("BONUS — vagues d'avioïdes de niveau 2 repoussées (Phenix).",
                           "BONUS — the level 2 avioid waves are beaten (Phenix)."),
    "story_log_reactor_shield": ("BONUS — le réacteur à impulsion bidimensionnelle du Shield est récupéré.",
                                 "BONUS — the Shield's two-dimensional impulse reactor is recovered."),
    "story_log_reactor_phenix": ("BONUS — le réacteur à impulsion bidimensionnelle du Phenix est récupéré.",
                                 "BONUS — the Phenix's two-dimensional impulse reactor is recovered."),
    "story_bonus_open": ("Nouvelle mission BONUS sur la carte !", "A new BONUS mission is on the map!"),
    "story_galaga_hud": ("VAGUE {n}/{m}   RESTE : {left}", "WAVE {n}/{m}   LEFT: {left}"),
    "story_shop_phenix80": ("Jauge du Phenix : 80 %", "Phenix gauge: 80%"),
    "story_stat_phenix": ("PHENIX", "PHENIX"),
    # --- Act 2: the paint series and the paint shop (draft texts, to be reviewed)
    "story_m_pt1": ("Peinture I : l'échantillon", "Paint I: the sample"),
    "story_m_pt1_b": ("Optionnelle (1/3). Une grille d'ennemis descend vers toi, façon Space Invaders. "
                      "Les trois missions ouvrent l'atelier de peinture.",
                      "Optional (1/3). A grid of enemies marches down on you, Space Invaders style. "
                      "All three missions open the paint shop."),
    "story_log_pt1": ("Peinture I — l'échantillon est récupéré.", "Paint I — the sample is recovered."),
    "story_m_pt2": ("Peinture II : le mélange", "Paint II: the mix"),
    "story_m_pt2_b": ("Optionnelle (2/3). Même invasion, en plus rapide. La soucoupe vaut 500 à 1000 PTS : "
                      "vise bien au centre.",
                      "Optional (2/3). The same invasion, faster. The saucer is worth 500 to 1000 PTS: "
                      "aim for the middle."),
    "story_log_pt2": ("Peinture II — le mélange est prêt.", "Paint II — the mix is ready."),
    "story_m_pt3": ("Peinture III : la cuve", "Paint III: the vat"),
    "story_m_pt3_b": ("Optionnelle (3/3). L'invasion la plus rapide de la série. "
                      "La série peut être refaite en entier, en plus dur.",
                      "Optional (3/3). The fastest invasion of the series. "
                      "The whole series can be flown again, harder."),
    "story_log_pt3": ("Peinture III — l'atelier de peinture est ouvert.", "Paint III — the paint shop is open."),
    "story_shop_paint": ("Atelier de peinture", "Paint shop"),
    "story_paint_ready": ("1 CHANGEMENT  -  {pts} PTS", "1 CHANGE  -  {pts} PTS"),
    "story_paint_poor": ("Il faut {pts} PTS pour peindre le {ship}.", "Painting the {ship} costs {pts} PTS."),
    "story_paint_locked": ("Termine les trois missions de peinture pour changer de couleur.",
                           "Finish the three paint missions to change colour."),
    "story_paint_done": ("Le Shield change de couleur !", "The Shield has a new colour!"),
    "story_paint_title": ("ATELIER DE PEINTURE — UN SEUL CHANGEMENT — {pts} PTS",
                          "PAINT SHOP — ONE CHANGE ONLY — {pts} PTS"),
    "story_paint_red": ("ROUGE", "RED"),
    "story_paint_green": ("VERT", "GREEN"),
    "story_paint_violet": ("VIOLET", "VIOLET"),
    "story_paint_worn": ("actuelle", "current"),
    "story_paint_done_series": ("La peinture est prête : va au hangar.", "The paint is ready: go to the hangar."),
})

for _k, (_fr, _en) in _ADVENTURE_TEXTS.items():
    T[_k] = {_code: _en for _code in LANG_CODES}
    T[_k]["fr"] = _fr


# The achievements of the Adventure page (achievements.CATALOG_ADV, src/story_feats.py). Same order of the languages.
_ACH_ADV_TEXTS = {
    "ach_page_arcade": ("ARCADE", "ARCADE", "ARCADE", "ARCADE", "ARCADE", "ARCADE", "ARCADE", "ARCADE", "ARCADE",
                        "ARKAD", "ARKADE", "ARKADE", "АРКАДА"),
    "ach_adv_pilot": ("Matricule", "Service Number", "Matrícula", "Dienstnummer", "Matricola", "Matrícula",
                      "Stamnummer", "Numer służbowy", "Sicil numarası", "Tjänstenummer", "Tjenestenummer",
                      "Tjenestenummer", "Личный номер"),
    "ach_adv_pilot_d": ("Créer un pilote dans l'Aventure.", "Create a pilot in the Adventure.",
                        "Crea un piloto en la Aventura.", "Lege im Abenteuer einen Piloten an.",
                        "Crea un pilota nell'Avventura.", "Cria um piloto na Aventura.",
                        "Maak een piloot aan in het Avontuur.", "Utwórz pilota w Przygodzie.",
                        "Macerada bir pilot oluştur.", "Skapa en pilot i Äventyret.", "Opprett en pilot i Eventyret.",
                        "Opret en pilot i Eventyret.", "Создай пилота в Приключении."),
    "ach_adv_sortie": ("Première sortie", "First Sortie", "Primera salida", "Erster Einsatz", "Prima sortita",
                       "Primeira saída", "Eerste vlucht", "Pierwszy wylot", "İlk uçuş", "Första uppdraget",
                       "Første tokt", "Første togt", "Первый вылет"),
    "ach_adv_kaki": ("Peau kaki", "Khaki Skin", "Piel caqui", "Khaki-Haut", "Pelle kaki",
                     "Pele caqui", "Kaki huid", "Skóra khaki", "Haki deri", "Kakihud",
                     "Khakihud", "Kakihud", "Кожа хаки"),
    "ach_adv_garg": ("Gargouilles", "Gargoyles", "Gárgolas", "Gargoyles", "Gargoyle", "Gárgulas", "Waterspuwers",
                     "Gargulce", "Gargoyleler", "Gargoyler", "Gargoyler", "Gargoyler", "Горгульи"),
    "ach_adv_shadow": ("Ombres", "Shadows", "Sombras", "Schatten", "Ombre", "Sombras", "Schaduwen", "Cienie",
                       "Gölgeler", "Skuggor", "Skygger", "Skygger", "Тени"),
    "ach_adv_domes": ("Sous la bulle", "Under the Dome", "Bajo la burbuja", "Unter der Kuppel", "Sotto la cupola",
                      "Sob a cúpula", "Onder de koepel", "Pod kopułą", "Kubbenin altında", "Under kupolen",
                      "Under kuppelen", "Under kuplen", "Под куполом"),
    "ach_adv_domes_d": ("Gagner les missions Dôme.", "Win the Dome missions.", "Gana las misiones Domo.",
                        "Gewinne die Dom-Missionen.", "Vinci le missioni Domo.", "Vence as missões Domo.",
                        "Win de Koepel-missies.", "Wygraj misje Kopuła.", "Kubbe görevlerini kazan.",
                        "Vinn Dom-uppdragen.", "Vinn Dome-oppdragene.", "Vind Dome-missionerne.",
                        "Выиграй миссии «Купол»."),
    "ach_adv_reactor": ("Impulsion 2D", "2D Impulse", "Impulso 2D", "2D-Impuls", "Impulso 2D", "Impulso 2D",
                        "2D-impuls", "Impuls 2D", "2B itki", "2D-impuls", "2D-impuls", "2D-impuls", "Импульс 2D"),
    "ach_adv_reactor_d": ("Rapporter un réacteur à impulsion bidimensionnelle.",
                          "Bring back a two-dimensional impulse reactor.",
                          "Trae un reactor de impulso bidimensional.",
                          "Bring einen zweidimensionalen Impulsreaktor zurück.",
                          "Riporta un reattore a impulso bidimensionale.",
                          "Traz um reator de impulso bidimensional.",
                          "Breng een tweedimensionale impulsreactor terug.",
                          "Przywieź dwuwymiarowy reaktor impulsowy.", "İki boyutlu bir itki reaktörü getir.",
                          "Hämta hem en tvådimensionell impulsreaktor.", "Hent hjem en todimensjonal impulsreaktor.",
                          "Hent en todimensionel impulsreaktor hjem.", "Доставь двумерный импульсный реактор."),
    "ach_adv_act2": ("Acte II", "Act II", "Acto II", "Akt II", "Atto II", "Ato II", "Akte II", "Akt II",
                     "II. Perde", "Akt II", "Akt II", "Akt II", "Акт II"),
    "ach_adv_act2_d": ("Passer à l'acte 2 de l'Aventure.", "Reach Act 2 of the Adventure.",
                       "Llega al acto 2 de la Aventura.", "Erreiche Akt 2 des Abenteuers.",
                       "Arriva all'atto 2 dell'Avventura.", "Chega ao ato 2 da Aventura.",
                       "Bereik akte 2 van het Avontuur.", "Dotrzyj do aktu 2 Przygody.",
                       "Macerada 2. perdeye geç.", "Nå akt 2 i Äventyret.", "Nå akt 2 i Eventyret.",
                       "Nå akt 2 i Eventyret.", "Дойди до 2-го акта Приключения."),
    "ach_adv_commander": ("Le commandant", "The Commander", "El comandante", "Der Kommandant", "Il comandante",
                          "O comandante", "De commandant", "Dowódca", "Komutan", "Befälhavaren", "Kommandøren",
                          "Kommandøren", "Командир"),
    "ach_adv_phenix": ("Le réveil", "The Awakening", "El despertar", "Das Erwachen", "Il risveglio", "O despertar",
                       "Het ontwaken", "Przebudzenie", "Uyanış", "Uppvaknandet", "Oppvåkningen", "Opvågnen",
                       "Пробуждение"),
    "ach_adv_phenix_d": ("Gagner les missions Phenix.", "Win the Phenix missions.", "Gana las misiones Phenix.",
                         "Gewinne die Phenix-Missionen.", "Vinci le missioni Phenix.", "Vence as missões Phenix.",
                         "Win de Phenix-missies.", "Wygraj misje Phenix.", "Phenix görevlerini kazan.",
                         "Vinn Phenix-uppdragen.", "Vinn Phenix-oppdragene.", "Vind Phenix-missionerne.",
                         "Выиграй миссии «Phenix»."),
    "ach_adv_paint": ("La cuve", "The Vat", "La cuba", "Der Bottich", "La vasca", "A cuba", "Het vat", "Kadź",
                      "Kazan", "Karet", "Karet", "Karret", "Чан"),
    "ach_adv_paint_d": ("Finir la série Peinture. Chaque série finie compte.",
                        "Finish the Paint series. Every series finished counts.",
                        "Termina la serie Pintura. Cada serie terminada cuenta.",
                        "Beende die Lack-Serie. Jede beendete Serie zählt.",
                        "Finisci la serie Vernice. Ogni serie finita conta.",
                        "Termina a série Pintura. Cada série terminada conta.",
                        "Voltooi de Verf-reeks. Elke voltooide reeks telt.",
                        "Ukończ serię Lakier. Każda ukończona seria się liczy.",
                        "Boya serisini bitir. Biten her seri sayılır.",
                        "Slutför Lack-serien. Varje avslutad serie räknas.",
                        "Fullfør Lakk-serien. Hver fullførte serie teller.",
                        "Gennemfør Lak-serien. Hver gennemført serie tæller.",
                        "Пройди серию «Покраска». Каждая пройденная серия на счету."),
    "ach_adv_colour": ("Carrosserie", "Bodywork", "Carrocería", "Karosserie", "Carrozzeria", "Carroçaria",
                       "Carrosserie", "Karoseria", "Kaporta", "Kaross", "Karosseri", "Karosseri", "Кузов"),
    "ach_adv_colour_d": ("Repeindre le Shield.", "Repaint the Shield.", "Pinta de nuevo el Shield.",
                         "Lackiere den Shield neu.", "Rivernicia lo Shield.", "Pinta de novo o Shield.",
                         "Spuit de Shield opnieuw.", "Przemaluj Shielda.", "Shield'ı yeniden boya.",
                         "Lacka om Shield.", "Lakker Shield på nytt.", "Lakér Shield om.", "Перекрась Shield."),
    "ach_adv_mechanic": ("Mécano", "Mechanic", "Mecánico", "Mechaniker", "Meccanico", "Mecânico", "Monteur",
                         "Mechanik", "Tamirci", "Mekaniker", "Mekaniker", "Mekaniker", "Механик"),
    "ach_adv_mechanic_d": ("Acheter des améliorations à l'atelier.", "Buy upgrades at the workshop.",
                           "Compra mejoras en el taller.", "Kaufe Verbesserungen in der Werkstatt.",
                           "Compra potenziamenti in officina.", "Compra melhorias na oficina.",
                           "Koop verbeteringen in de werkplaats.", "Kupuj ulepszenia w warsztacie.",
                           "Atölyeden geliştirme satın al.", "Köp förbättringar i verkstaden.",
                           "Kjøp forbedringer i verkstedet.", "Køb forbedringer i værkstedet.",
                           "Покупай улучшения в мастерской."),
    "ach_adv_saver": ("Économe", "Thrifty", "Ahorrador", "Sparsam", "Risparmiatore", "Poupado", "Zuinig",
                      "Oszczędny", "Tutumlu", "Sparsam", "Sparsom", "Sparsommelig", "Бережливый"),
    "ach_adv_saver_d": ("Avoir des crédits en réserve au hangar.", "Have credits saved up in the hangar.",
                        "Ten créditos ahorrados en el hangar.", "Habe Credits im Hangar angespart.",
                        "Avere crediti da parte nell'hangar.", "Ter créditos guardados no hangar.",
                        "Heb credits gespaard in de hangar.", "Miej zaoszczędzone kredyty w hangarze.",
                        "Hangarda kredi biriktir.", "Ha krediter sparade i hangaren.",
                        "Ha kreditter spart i hangaren.", "Hav kreditter sparet op i hangaren.",
                        "Накопи кредиты в ангаре."),
    "ach_adv_flawless": ("Sans une égratignure", "Not a Scratch", "Sin un rasguño", "Ohne einen Kratzer",
                         "Senza un graffio", "Sem um arranhão", "Zonder een schram", "Bez zadrapania",
                         "Tek çizik yok", "Inte en skråma", "Ikke en skramme", "Ikke en skramme",
                         "Без единой царапины"),
    "ach_adv_flawless_d": ("Gagner des missions sans perdre de vie.", "Win missions without losing a life.",
                           "Gana misiones sin perder una vida.", "Gewinne Missionen, ohne ein Leben zu verlieren.",
                           "Vinci missioni senza perdere una vita.", "Vence missões sem perder uma vida.",
                           "Win missies zonder een leven te verliezen.", "Wygrywaj misje bez utraty życia.",
                           "Can kaybetmeden görev kazan.", "Vinn uppdrag utan att förlora ett liv.",
                           "Vinn oppdrag uten å miste et liv.", "Vind missioner uden at miste et liv.",
                           "Выигрывай миссии, не теряя жизней."),
    "ach_adv_veteran": ("Vétéran de l'espace", "Space Veteran", "Veterano del espacio", "Weltraumveteran",
                        "Veterano dello spazio", "Veterano do espaço", "Ruimteveteraan", "Weteran kosmosu",
                        "Uzay gazisi", "Rymdveteran", "Romveteran", "Rumveteran", "Космический ветеран"),
    "ach_adv_veteran_d": ("Passer à l'acte 2 en mode Vétéran.", "Reach Act 2 in Veteran mode.",
                          "Llega al acto 2 en modo Veterano.", "Erreiche Akt 2 im Veteranenmodus.",
                          "Arriva all'atto 2 in modalità Veterano.", "Chega ao ato 2 no modo Veterano.",
                          "Bereik akte 2 in de modus Veteraan.", "Dotrzyj do aktu 2 w trybie Weteran.",
                          "Veteran modunda 2. perdeye geç.", "Nå akt 2 i Veteranläge.", "Nå akt 2 i Veteranmodus.",
                          "Nå akt 2 i Veterantilstand.", "Дойди до 2-го акта в режиме «Ветеран»."),
    "ach_adv_bestiary": ("Encyclopédiste", "Encyclopedist", "Enciclopedista", "Enzyklopädist", "Enciclopedista",
                         "Enciclopedista", "Encyclopedist", "Encyklopedysta", "Ansiklopedist", "Encyklopedist",
                         "Ensyklopedist", "Encyklopædist", "Энциклопедист"),
    "ach_adv_bestiary_d": ("Découvrir les fiches du bestiaire.", "Discover the Bestiary entries.",
                           "Descubre las fichas del bestiario.", "Entdecke die Einträge des Bestiariums.",
                           "Scopri le schede del bestiario.", "Descobre as fichas do bestiário.",
                           "Ontdek de kaarten van het bestiarium.", "Odkryj wpisy bestiariusza.",
                           "Bestiyer kayıtlarını keşfet.", "Upptäck bestiariets poster.",
                           "Oppdag bestiariets oppføringer.", "Opdag bestiariets opslag.", "Открой записи бестиария."),
    "ach_adv_hunter": ("Chasseur primé", "Prize Hunter", "Cazador premiado", "Preisgekrönter Jäger",
                       "Cacciatore premiato", "Caçador premiado", "Bekroonde jager", "Nagrodzony łowca",
                       "Ödüllü avcı", "Prisbelönt jägare", "Prisbelønt jeger", "Prisbelønnet jæger",
                       "Призовой охотник"),
    "ach_adv_hunter_d": ("Amener des fiches du bestiaire à leur dernier palier.",
                         "Bring Bestiary entries to their last tier.",
                         "Lleva fichas del bestiario a su último nivel.",
                         "Bringe Einträge des Bestiariums auf ihre letzte Stufe.",
                         "Porta schede del bestiario al loro ultimo livello.",
                         "Leva fichas do bestiário ao último nível.",
                         "Breng kaarten van het bestiarium naar hun laatste niveau.",
                         "Doprowadź wpisy bestiariusza do ostatniego poziomu.",
                         "Bestiyer kayıtlarını son kademelerine çıkar.", "Ta bestiariets poster till sista nivån.",
                         "Før bestiariets oppføringer til siste nivå.", "Før bestiariets opslag til sidste niveau.",
                         "Доведи записи бестиария до последнего уровня."),
    "ach_adv_cinema": ("Cinéphile", "Film Buff", "Cinéfilo", "Cineast", "Cinefilo", "Cinéfilo", "Filmliefhebber",
                       "Kinoman", "Sinemasever", "Filmälskare", "Filmelsker", "Filmelsker", "Киноман"),
    "ach_adv_cinema_d": ("Voir les scènes des missions.", "Watch the scenes of the missions.",
                         "Mira las escenas de las misiones.", "Sieh dir die Szenen der Missionen an.",
                         "Guarda le scene delle missioni.", "Vê as cenas das missões.",
                         "Bekijk de scènes van de missies.", "Obejrzyj sceny misji.", "Görev sahnelerini izle.",
                         "Se uppdragens scener.", "Se oppdragenes scener.", "Se missionernes scener.",
                         "Посмотри сцены миссий."),
    "ach_adv_bar": ("Bar Phobos", "Phobos Bar", "Bar Fobos", "Phobos-Bar", "Bar Phobos", "Bar Fobos", "Phobos-bar",
                    "Bar Fobos", "Fobos Barı", "Fobosbaren", "Fobos-baren", "Fobos-baren", "Бар «Фобос»"),
    "ach_adv_bar_d": ("Pousser la porte du bar de la station Phobos.", "Push open the door of the Phobos station bar.",
                      "Empuja la puerta del bar de la estación Fobos.", "Öffne die Tür der Bar der Station Phobos.",
                      "Spingi la porta del bar della stazione Phobos.", "Empurra a porta do bar da estação Fobos.",
                      "Duw de deur open van de bar van station Phobos.", "Pchnij drzwi baru stacji Fobos.",
                      "Fobos istasyonunun barının kapısını it.", "Knuffa upp dörren till baren på Fobosstationen.",
                      "Skyv opp døren til baren på Fobos-stasjonen.", "Skub døren op til baren på Fobos-stationen.",
                      "Открой дверь бара станции Фобос."),
    # Act 3
    "ach_adv_raid": ("Le grand raid", "The Great Raid", "La gran incursión", "Der große Angriff", "La grande incursione",
                     "O grande ataque", "De grote aanval", "Wielki rajd", "Büyük akın", "Den stora räden",
                     "Det store raidet", "Det store angreb", "Большой рейд"),
    "ach_adv_raid_d": ("Gagner le grand raid qui clôt l'acte 2.", "Win the great raid that ends Act 2.",
                       "Gana la gran incursión que cierra el acto 2.", "Gewinne den großen Angriff am Ende von Akt 2.",
                       "Vinci la grande incursione che chiude l'atto 2.", "Vence o grande ataque que fecha o ato 2.",
                       "Win de grote aanval die akte 2 afsluit.", "Wygraj wielki rajd kończący akt 2.",
                       "2. perdeyi kapatan büyük akını kazan.", "Vinn den stora räden som avslutar akt 2.",
                       "Vinn det store raidet som avslutter akt 2.", "Vind det store angreb, der afslutter akt 2.",
                       "Выиграй большой рейд, завершающий 2-й акт."),
    "ach_adv_anchor": ("Le choix", "The Choice", "La elección", "Die Wahl", "La scelta", "A escolha", "De keuze",
                       "Wybór", "Seçim", "Valet", "Valget", "Valget", "Выбор"),
    "ach_adv_anchor_d": ("Choisir le vaisseau qui garde l'ancrage quantique.",
                         "Choose the ship that keeps the quantum anchor.",
                         "Elige la nave que conserva el anclaje cuántico.",
                         "Wähle das Schiff, das den Quantenanker behält.",
                         "Scegli la nave che tiene l'ancoraggio quantistico.",
                         "Escolhe a nave que fica com a âncora quântica.",
                         "Kies het schip dat het kwantumanker houdt.",
                         "Wybierz statek, który zachowa kotwicę kwantową.",
                         "Kuantum çapasını tutacak gemiyi seç.", "Välj skeppet som behåller kvantankaret.",
                         "Velg skipet som beholder kvanteankeret.", "Vælg skibet, der beholder kvanteankeret.",
                         "Выбери корабль, который сохранит квантовый якорь."),
    "ach_adv_full": ("Cent pour cent", "One Hundred Per Cent", "Cien por cien", "Hundert Prozent", "Cento per cento",
                     "Cem por cento", "Honderd procent", "Sto procent", "Yüzde yüz", "Hundra procent", "Hundre prosent",
                     "Hundrede procent", "Сто процентов"),
    "ach_adv_full_d": ("Amener le vaisseau de l'acte 3 à 100 % à l'atelier.",
                       "Bring the Act 3 ship to 100 % at the workshop.",
                       "Lleva la nave del acto 3 al 100 % en el taller.",
                       "Bringe das Schiff von Akt 3 in der Werkstatt auf 100 %.",
                       "Porta la nave dell'atto 3 al 100 % in officina.",
                       "Leva a nave do ato 3 a 100 % na oficina.",
                       "Breng het schip van akte 3 in de werkplaats naar 100 %.",
                       "Doprowadź statek aktu 3 do 100 % w warsztacie.",
                       "3. perdenin gemisini atölyede %100'e çıkar.", "Ta akt 3:s skepp till 100 % i verkstaden.",
                       "Før skipet i akt 3 til 100 % i verkstedet.", "Bring skibet i akt 3 op på 100 % i værkstedet.",
                       "Доведи корабль 3-го акта до 100 % в мастерской."),
    "ach_adv_wreck": ("Ferrailleur", "Scavenger", "Chatarrero", "Schrottsammler", "Rottamaio", "Sucateiro",
                      "Schroothandelaar", "Złomiarz", "Hurdacı", "Skrotsamlare", "Skraphandler", "Skraphandler",
                      "Старьёвщик"),
    "ach_adv_wreck_d": ("Récupérer les pièces de l'épave du vaisseau perdu.",
                        "Salvage the parts of the lost ship's wreck.",
                        "Recupera las piezas del pecio de la nave perdida.",
                        "Berge die Teile vom Wrack des verlorenen Schiffs.",
                        "Recupera i pezzi del relitto della nave perduta.",
                        "Recupera as peças dos destroços da nave perdida.",
                        "Berg de onderdelen van het wrak van het verloren schip.",
                        "Odzyskaj części z wraku utraconego statku.",
                        "Kaybedilen geminin enkazından parçaları kurtar.",
                        "Bärga delarna från det förlorade skeppets vrak.",
                        "Berg delene fra vraket av det tapte skipet.", "Bjærg delene fra vraget af det tabte skib.",
                        "Собери детали с обломков потерянного корабля."),
    "ach_adv_convoy": ("Le convoi", "The Convoy", "El convoy", "Der Konvoi", "Il convoglio", "O comboio",
                       "Het konvooi", "Konwój", "Konvoy", "Konvojen", "Konvoien", "Konvojen", "Конвой"),
    "ach_adv_convoy_d": ("Attraper le Singularity Core du convoi et finir la mission.",
                         "Catch the convoy's Singularity Core and finish the mission.",
                         "Atrapa el Singularity Core del convoy y termina la misión.",
                         "Fang den Singularity Core des Konvois und beende die Mission.",
                         "Prendi il Singularity Core del convoglio e finisci la missione.",
                         "Apanha o Singularity Core do comboio e termina a missão.",
                         "Vang de Singularity Core van het konvooi en maak de missie af.",
                         "Złap Singularity Core z konwoju i ukończ misję.",
                         "Konvoyun Singularity Core'unu yakala ve görevi bitir.",
                         "Fånga konvojens Singularity Core och slutför uppdraget.",
                         "Fang konvoiens Singularity Core og fullfør oppdraget.",
                         "Fang konvojens Singularity Core og fuldfør missionen.",
                         "Поймай Singularity Core конвоя и заверши миссию."),
    "ach_adv_riposte": ("La Riposte", "The Counterstrike", "El contraataque", "Der Gegenschlag", "Il contrattacco",
                        "O contra-ataque", "De tegenaanval", "Kontratak", "Karşı saldırı", "Motanfallet",
                        "Motangrepet", "Modangrebet", "Ответный удар"),
    "ach_adv_riposte_d": ("Gagner les missions de la Riposte, de Jupiter à Triton.",
                          "Win the Counterstrike missions, from Jupiter to Triton.",
                          "Gana las misiones del contraataque, de Júpiter a Tritón.",
                          "Gewinne die Missionen des Gegenschlags, von Jupiter bis Triton.",
                          "Vinci le missioni del contrattacco, da Giove a Tritone.",
                          "Vence as missões do contra-ataque, de Júpiter a Tritão.",
                          "Win de missies van de tegenaanval, van Jupiter tot Triton.",
                          "Wygraj misje kontrataku, od Jowisza do Trytona.",
                          "Jüpiter'den Triton'a karşı saldırı görevlerini kazan.",
                          "Vinn motanfallets uppdrag, från Jupiter till Triton.",
                          "Vinn motangrepets oppdrag, fra Jupiter til Triton.",
                          "Vind modangrebets missioner, fra Jupiter til Triton.",
                          "Выиграй миссии ответного удара, от Юпитера до Тритона."),
    "ach_adv_triton": ("Le nid de Triton", "The Nest of Triton", "El nido de Tritón", "Das Nest von Triton",
                       "Il nido di Tritone", "O ninho de Tritão", "Het nest van Triton", "Gniazdo na Trytonie",
                       "Triton'un yuvası", "Boet på Triton", "Redet på Triton", "Reden på Triton", "Гнездо на Тритоне"),
    "ach_adv_triton_d": ("Détruire le nid de Triton et finir l'Aventure.",
                         "Destroy the nest on Triton and finish the Adventure.",
                         "Destruye el nido de Tritón y termina la Aventura.",
                         "Zerstöre das Nest auf Triton und beende das Abenteuer.",
                         "Distruggi il nido su Tritone e finisci l'Avventura.",
                         "Destrói o ninho em Tritão e termina a Aventura.",
                         "Vernietig het nest op Triton en voltooi het Avontuur.",
                         "Zniszcz gniazdo na Trytonie i ukończ Przygodę.",
                         "Triton'daki yuvayı yok et ve Macerayı bitir.",
                         "Förstör boet på Triton och slutför Äventyret.",
                         "Ødelegg redet på Triton og fullfør Eventyret.",
                         "Ødelæg reden på Triton og fuldfør Eventyret.",
                         "Уничтожь гнездо на Тритоне и пройди Приключение."),
    "ach_adv_win_shield": ("Fidèle au NX01", "Loyal to the NX01", "Fiel al NX01", "Dem NX01 treu", "Fedele al NX01",
                           "Fiel ao NX01", "Trouw aan de NX01", "Wierny NX01", "NX01'e sadık", "Trogen NX01",
                           "Tro mot NX01", "Tro mod NX01", "Верен NX01"),
    "ach_adv_win_shield_d": ("Finir l'Aventure avec le Shield.", "Finish the Adventure with the Shield.",
                             "Termina la Aventura con el Shield.", "Beende das Abenteuer mit dem Shield.",
                             "Finisci l'Avventura con lo Shield.", "Termina a Aventura com o Shield.",
                             "Voltooi het Avontuur met de Shield.", "Ukończ Przygodę Shieldem.",
                             "Macerayı Shield ile bitir.", "Slutför Äventyret med Shield.",
                             "Fullfør Eventyret med Shield.", "Fuldfør Eventyret med Shield.",
                             "Пройди Приключение на Shield."),
    "ach_adv_win_phenix": ("Cœur de flamme", "Heart of Flame", "Corazón de fuego", "Flammenherz", "Cuore di fiamma",
                           "Coração de chama", "Hart van vuur", "Serce płomienia", "Alev yüreği", "Eldhjärta",
                           "Flammehjerte", "Flammehjerte", "Пламенное сердце"),
    "ach_adv_win_phenix_d": ("Finir l'Aventure avec le Phenix.", "Finish the Adventure with the Phenix.",
                             "Termina la Aventura con el Phenix.", "Beende das Abenteuer mit dem Phenix.",
                             "Finisci l'Avventura con il Phenix.", "Termina a Aventura com o Phenix.",
                             "Voltooi het Avontuur met de Phenix.", "Ukończ Przygodę Phenixem.",
                             "Macerayı Phenix ile bitir.", "Slutför Äventyret med Phenix.",
                             "Fullfør Eventyret med Phenix.", "Fuldfør Eventyret med Phenix.",
                             "Пройди Приключение на Phenix."),
    "ach_adv_legend": ("Légende", "Legend", "Leyenda", "Legende", "Leggenda", "Lenda", "Legende", "Legenda", "Efsane",
                       "Legend", "Legende", "Legende", "Легенда"),
    "ach_adv_legend_d": ("Finir l'Aventure en mode Vétéran.", "Finish the Adventure in Veteran mode.",
                         "Termina la Aventura en modo Veterano.", "Beende das Abenteuer im Veteranenmodus.",
                         "Finisci l'Avventura in modalità Veterano.", "Termina a Aventura no modo Veterano.",
                         "Voltooi het Avontuur in de modus Veteraan.", "Ukończ Przygodę w trybie Weteran.",
                         "Macerayı Veteran modunda bitir.", "Slutför Äventyret i Veteranläge.",
                         "Fullfør Eventyret i Veteranmodus.", "Fuldfør Eventyret i Veterantilstand.",
                         "Пройди Приключение в режиме «Ветеран»."),
    "ach_adv_untouchable": ("Intouchable", "Untouchable", "Intocable", "Unantastbar", "Intoccabile", "Intocável",
                            "Onaantastbaar", "Nietykalny", "Dokunulmaz", "Oberörbar", "Urørlig", "Urørlig",
                            "Неприкасаемый"),
    "ach_adv_untouchable_d": ("Détruire le nid de Triton sans perdre de vie.",
                              "Destroy the nest on Triton without losing a life.",
                              "Destruye el nido de Tritón sin perder una vida.",
                              "Zerstöre das Nest auf Triton, ohne ein Leben zu verlieren.",
                              "Distruggi il nido su Tritone senza perdere una vita.",
                              "Destrói o ninho em Tritão sem perder uma vida.",
                              "Vernietig het nest op Triton zonder een leven te verliezen.",
                              "Zniszcz gniazdo na Trytonie bez utraty życia.",
                              "Can kaybetmeden Triton'daki yuvayı yok et.",
                              "Förstör boet på Triton utan att förlora ett liv.",
                              "Ødelegg redet på Triton uten å miste et liv.",
                              "Ødelæg reden på Triton uden at miste et liv.",
                              "Уничтожь гнездо на Тритоне, не потеряв ни одной жизни."),
    "ach_adv_gilded": ("Plaqué or", "Gold Plated", "Bañado en oro", "Vergoldet", "Placcato oro", "Banhado a ouro",
                       "Verguld", "Pozłacany", "Altın kaplama", "Förgylld", "Forgylt", "Forgyldt", "Позолота"),
    "ach_adv_gilded_d": ("Repeindre le Phenix en or.", "Paint the Phenix gold.", "Pinta el Phenix de oro.",
                         "Lackiere den Phenix golden.", "Vernicia il Phenix d'oro.", "Pinta o Phenix de dourado.",
                         "Spuit de Phenix goud.", "Pomaluj Phenixa na złoto.", "Phenix'i altın rengine boya.",
                         "Lacka Phenix i guld.", "Lakker Phenix i gull.", "Lakér Phenix i guld.",
                         "Перекрась Phenix в золото."),
}
# "Win <mission>. Every victory counts." for the missions that can be flown again; the name of the mission is the
# one of the map (story_m_*), so these are made once the language files are read (see _build_adv_feats).
_ACH_ADV_WIN = ("Gagner « {m} ». Chaque victoire compte.", "Win “{m}”. Every victory counts.",
                "Gana «{m}». Cada victoria cuenta.", "Gewinne „{m}“. Jeder Sieg zählt.",
                "Vinci «{m}». Ogni vittoria conta.", "Vence «{m}». Cada vitória conta.",
                "Win ‘{m}’. Elke overwinning telt.", "Wygraj „{m}”. Każde zwycięstwo się liczy.",
                "“{m}” görevini kazan. Her zafer sayılır.", "Vinn ”{m}”. Varje seger räknas.",
                "Vinn «{m}». Hver seier teller.", "Vind »{m}«. Hver sejr tæller.",
                "Выиграй «{m}». Каждая победа на счету.")
_ACH_ADV_MISSIONS = {"ach_adv_sortie_d": "story_m_sortie", "ach_adv_kaki_d": "story_m_best2",
                     "ach_adv_garg_d": "story_m_best3", "ach_adv_shadow_d": "story_m_best4",
                     "ach_adv_commander_d": "story_m_bestboss"}
for _k, _texts in _ACH_ADV_TEXTS.items():
    T[_k] = dict(zip(LANG_CODES, _texts))
T["ach_page_adventure"] = dict(T["story"])           # AVENTURE, ADVENTURE...


# ----------------------------------------------------------------------------------------------------------------------
# Act 3 (the end of Act 2, the attack on Phobos, the choice of the hull, the repair series, the BONUS missions, the final
# series, the end). French and English only for now: the other languages show the English text until the French one is
# validated and translated (assets/lang/<code>.json).
_ACT3_TEXTS = {
    # --- the last mission of Act 2
    "story_m_gate3": ("Passage à l'acte 3 : le grand raid", "Gateway to Act 3: the great raid"),
    "story_m_gate3_b": ("Un run complet, niveaux 21 à 25, jusqu'au commandant. Une seule fois.",
                        "A full run, levels 21 to 25, up to the commander. Once only."),
    "story_log_gate3": ("Le raid est gagné. Mais Phobos est attaquée…",
                        "The raid is won. But Phobos is under attack…"),
    "story_cheat_act3": ("Code 3333 : l'acte 2 est gagné. Plus aucune sauvegarde.",
                         "Code 3333: Act 2 is won. Nothing is saved any more."),
    # --- the choice
    "story_choice_title": ("L'ANCRAGE QUANTIQUE", "THE QUANTUM ANCHOR"),
    "story_choice_q": ("Quel vaisseau emporte l'ancrage quantique ?", "Which ship takes the quantum anchor?"),
    "story_choice_q_v": ("Quel vaisseau pilotes-tu ? Grok enverra l'autre attirer leur feu.",
                         "Which ship do you fly? Grok will send the other one to draw their fire."),
    "story_choice_shield_d": ("Le NX01, le prototype des débuts. Son dôme arrête les tirs ; à 100 %, les murs "
                              "électriques ne lui font plus rien.",
                              "The NX01, the prototype of the early days. Its dome stops the shots; at 100 %, the "
                              "electric walls can no longer hurt it."),
    "story_choice_phoenix_d": ("Le dernier venu au hangar. Sa forme Phenix balaie tout ; à 100 %, elle dure aussi "
                               "longtemps qu'à l'arcade.",
                               "The latest arrival in the hangar. Its Phenix form sweeps everything away; at 100 %, it "
                               "lasts as long as in the arcade."),
    "story_choice_note": ("L'autre vaisseau sera détruit. L'acte 3 se jouera avec ce seul vaisseau.",
                          "The other ship will be destroyed. Act 3 is flown with this ship only."),
    "story_choice_ask": ("Garder le {ship} ?", "Keep the {ship}?"),
    "story_choice_warn": ("Le {ship} sera perdu. Ce choix est définitif.",
                          "The {ship} will be lost. This choice is final."),
    "story_act3_start": ("L'acte 3 commence.", "Act 3 begins."),
    "story_ch3": ("ACTE 3 — LA RIPOSTE", "ACT 3 — THE COUNTERSTRIKE"),
    "story_hull_lost": ("DÉTRUIT", "DESTROYED"),
    "story_log_lost_phoenix": ("Phobos tient. Le Phenix est tombé pour elle.",
                               "Phobos holds. The Phenix fell for her."),
    "story_log_lost_shield": ("Phobos tient. Le NX01 est tombé pour elle.",
                              "Phobos holds. The NX01 fell for her."),
    # --- the workshop of Act 3, the paint of the Phenix
    "story_shop_phenix100": ("Jauge du Phenix 100 %", "Phenix gauge 100 %"),
    "story_paint_title_phenix": ("ATELIER DE PEINTURE : la couleur du Phenix ({pts} PTS)",
                                 "PAINT SHOP: the colour of the Phenix ({pts} PTS)"),
    "story_paint_argent": ("ARGENT", "SILVER"),
    "story_paint_blue": ("BLEU", "BLUE"),
    "story_paint_gold": ("OR", "GOLD"),
    # --- the repair series (Shield)
    "story_m_ups1": ("Remise en état I : les propulseurs", "Repairs I: the thrusters"),
    "story_m_ups1_b": ("Bleus puis Kakis, niveaux 16 et 17. Ouvre la vitesse 100 % à l'atelier.",
                       "Blues then Khakis, levels 16 and 17. Opens speed 100 % in the workshop."),
    "story_log_ups1": ("Des propulseurs complets, arrachés à un dépôt d'Europe.",
                       "Complete thrusters, torn from a depot on Europa."),
    "story_m_ups2": ("Remise en état II : la coque", "Repairs II: the hull"),
    "story_m_ups2_b": ("Gargouilles puis Gargouilles sombres, niveaux 18 et 19. Ouvre la 3e vie à l'atelier.",
                       "Gargoyles then Dark gargoyles, levels 18 and 19. Opens the 3rd life in the workshop."),
    "story_log_ups2": ("Des plaques de coque renforcée, prises sur une épave de Ganymède.",
                       "Reinforced hull plates, taken from a wreck off Ganymede."),
    "story_m_ups3": ("Remise en état III : le blindage Tesla", "Repairs III: the Tesla shielding"),
    "story_m_ups3_b": ("La nuée, niveau 16. Ouvre l'immunité aux murs électriques à l'atelier.",
                       "The swarm, level 16. Opens the immunity to the electric walls in the workshop."),
    "story_log_ups3": ("Le blindage Tesla est à bord : les murs ne mordront plus.",
                       "The Tesla shielding is on board: the walls will bite no more."),
    "story_m_ups4": ("Remise en état IV : le dôme", "Repairs IV: the dome"),
    "story_m_ups4_b": ("Un run complet, niveaux 16 à 20. Ouvre le dôme de 2 s à l'atelier, et la Riposte.",
                       "A full run, levels 16 to 20. Opens the 2 s dome in the workshop, and the Counterstrike."),
    "story_log_ups4": ("Le générateur du dôme tient deux secondes. Le NX01 est prêt.",
                       "The dome generator holds for two seconds. The NX01 is ready."),
    # --- the repair series (Phenix)
    "story_m_upp1": ("Remise en état I : les propulseurs", "Repairs I: the thrusters"),
    "story_m_upp1_b": ("Bleus puis Kakis, niveaux 16 et 17. Ouvre la vitesse 100 % à l'atelier.",
                       "Blues then Khakis, levels 16 and 17. Opens speed 100 % in the workshop."),
    "story_log_upp1": ("Des propulseurs complets, arrachés à un dépôt d'Europe.",
                       "Complete thrusters, torn from a depot on Europa."),
    "story_m_upp2": ("Remise en état II : la coque", "Repairs II: the hull"),
    "story_m_upp2_b": ("Gargouilles puis Gargouilles sombres, niveaux 18 et 19. Ouvre la 3e vie à l'atelier.",
                       "Gargoyles then Dark gargoyles, levels 18 and 19. Opens the 3rd life in the workshop."),
    "story_log_upp2": ("Des plaques de coque renforcée, prises sur une épave de Ganymède.",
                       "Reinforced hull plates, taken from a wreck off Ganymede."),
    "story_m_upp3": ("Remise en état III : la jauge", "Repairs III: the gauge"),
    "story_m_upp3_b": ("Un run complet, niveaux 16 à 20. Ouvre la jauge du Phenix 100 % à l'atelier, et la "
                       "Riposte.",
                       "A full run, levels 16 to 20. Opens the Phenix gauge 100 % in the workshop, and the "
                       "Counterstrike."),
    "story_log_upp3": ("Le cœur de flamme est réglé : la forme Phenix tiendra jusqu'au bout.",
                       "The flame core is tuned: the Phenix form will hold to the end."),
    # --- the BONUS missions
    "story_m_wreckp": ("BONUS : l'épave du Phenix", "BONUS: the wreck of the Phenix"),
    "story_m_wreckp_hud": ("BONUS : l'épave du Phenix", "BONUS: the Phenix wreck"),
    "story_m_wreckp_b": ("La nuée, niveau 16, autour de l'épave. Les pièces sauvées valent 5000 PTS. Une seule fois.",
                         "The swarm, level 16, around the wreck. The parts saved are worth 5000 PTS. Once only."),
    "story_log_wreckp": ("Les pièces du Phenix sont rentrées à Phobos. Wallems les a payées 5000 PTS.",
                         "The parts of the Phenix are back on Phobos. Wallems paid 5000 PTS for them."),
    "story_m_wrecks": ("BONUS : l'épave du NX01", "BONUS: the wreck of the NX01"),
    "story_m_wrecks_hud": ("BONUS : l'épave du NX01", "BONUS: the NX01 wreck"),
    "story_m_wrecks_b": ("La nuée, niveau 16, autour de l'épave. Les pièces sauvées valent 5000 PTS. Une seule fois.",
                         "The swarm, level 16, around the wreck. The parts saved are worth 5000 PTS. Once only."),
    "story_log_wrecks": ("Les pièces du NX01 sont rentrées à Phobos. Wallems les a payées 5000 PTS.",
                         "The parts of the NX01 are back on Phobos. Wallems paid 5000 PTS for them."),
    "story_reward": ("Mission réussie : les pièces sauvées valent {pts} PTS !",
                     "Mission won: the parts saved are worth {pts} PTS!"),
    "story_m_bsing": ("BONUS : le convoi de la Singularité", "BONUS: the Singularity convoy"),
    "story_m_bsing_hud": ("BONUS : le convoi", "BONUS: the convoy"),
    "story_m_bsing_b": ("Vagues en chaînes, niveau 21. Un Singularity Core tombe une fois : attrape-le et finis la "
                        "mission.",
                        "Chained waves, level 21. A Singularity Core falls once: catch it and finish the mission."),
    "story_log_bsing": ("Le convoi est tombé, et son Singularity Core avec lui.",
                        "The convoy is down, and its Singularity Core with it."),
    # --- the final series
    "story_m_fin1": ("Riposte I : Jupiter", "Counterstrike I: Jupiter"),
    "story_m_fin1_b": ("Bleus puis Kakis, niveaux 21 et 22.", "Blues then Khakis, levels 21 and 22."),
    "story_log_fin1": ("Jupiter est passée. La route est ouverte.", "Jupiter is behind. The way is open."),
    "story_m_fin2": ("Riposte II : Saturne", "Counterstrike II: Saturn"),
    "story_m_fin2_b": ("La grande nuée des anneaux, niveau 21.", "The great swarm of the rings, level 21."),
    "story_log_fin2": ("Les anneaux de Saturne sont vides.", "The rings of Saturn are empty."),
    "story_m_fin3": ("Riposte III : Uranus", "Counterstrike III: Uranus"),
    "story_m_fin3_b": ("Vagues en chaînes, niveau 21. Elles tirent beaucoup.",
                       "Chained waves, level 21. They shoot a lot."),
    "story_log_fin3": ("Les chaînes d'Uranus sont brisées.", "The chains of Uranus are broken."),
    "story_m_fin4": ("Riposte IV : Neptune", "Counterstrike IV: Neptune"),
    "story_m_fin4_b": ("Niveaux 23 à 25 d'affilée, jusqu'au commandant.",
                       "Levels 23 to 25 in a row, up to the commander."),
    "story_log_fin4": ("Neptune est passée. Triton est en vue.", "Neptune is behind. Triton is in sight."),
    "story_m_fin5": ("Riposte V : Triton", "Counterstrike V: Triton"),
    "story_m_fin5_b": ("Un run complet, niveaux 26 à 30. Le nid. Tout se joue ici.",
                       "A full run, levels 26 to 30. The nest. Everything is decided here."),
    "story_log_fin5": ("Le nid de Triton est détruit. C'est fini.", "The nest on Triton is destroyed. It is over."),

    # --- the scenes (the pictures will come later; "\n\n" is a pause, as in the other scenes)
    "story_scene_attack_t": ("L'attaque de Phobos", "The attack on Phobos"),
    "story_scene_attack_1": (
        "Le commandant venait à peine de tomber quand les capteurs se sont mis à hurler. Derrière moi, au-dessus de "
        "Mars, le ciel grouillait. Des centaines de signatures, puis des milliers, qui plongeaient toutes vers le même "
        "point : Phobos.\n\n"
        "Ce n’était pas une patrouille. C’était la horde entière, lancée sur la dernière base humaine du système. Le "
        "raid n’avait été qu’un leurre, et j’étais tombé dedans.\n\n"
        "Quand je suis revenu, la station brûlait. Les docks extérieurs étaient éventrés, les tourelles se taisaient "
        "une à une, et les Avioïdes se posaient déjà sur la coque comme des corbeaux sur une carcasse.",
        "The commander had barely fallen when the sensors started to scream. Behind me, above Mars, the sky was "
        "swarming. Hundreds of signatures, then thousands, all diving towards the same point: Phobos.\n\n"
        "It was not a patrol. It was the whole horde, thrown at the last human base in the system. The raid had only "
        "been a lure, and I had fallen for it.\n\n"
        "When I came back, the station was burning. The outer docks were torn open, the turrets fell silent one by "
        "one, and the Avioids were already landing on the hull like crows on a carcass."),
    "story_scene_attack_2": (
        "Dans le hangar, Kamarasov m’attendait, couvert de suie, devant les deux berceaux de lancement. Le Shield et "
        "le Phenix, côte à côte, moteurs déjà chauds.\n\n"
        "« Les deux doivent sortir, a-t-il crié par-dessus les alarmes. Grok pilotera l’autre à distance pour attirer "
        "leur feu. Mais l’ancrage… l’attaque a coupé le cœur quantique. Il me reste de quoi en lier un seul. Un seul "
        "vaisseau aura son double. Celui-là reviendra toujours. L’autre… »\n\n"
        "Il n’a pas fini sa phrase. Il n’en avait pas besoin. Il m’a regardé, et la station a tremblé sous nos pieds.\n\n"
        "« À toi de choisir, {name}. Vite. »",
        "In the hangar, Kamarasov was waiting for me, covered in soot, in front of the two launch cradles. The Shield "
        "and the Phenix, side by side, engines already warm.\n\n"
        "“Both must go out,” he shouted over the alarms. “Grok will fly the other one from here to draw their fire. "
        "But the anchor… the attack cut the quantum core. I have enough left to bind only one. Only one ship will have "
        "its double. That one will always come back. The other…”\n\n"
        "He did not finish. He did not need to. He looked at me, and the station shook under our feet.\n\n"
        "“Your choice, {name}. Quickly.”"),
    "story_scene_attack_2v": (
        "Dans le hangar, il n’y avait plus que la voix de Grok 294.5, calme au milieu des alarmes, et les deux "
        "berceaux de lancement. Le Shield et le Phenix, côte à côte, moteurs déjà chauds.\n\n"
        "« Les deux doivent sortir, a dit Grok. Je piloterai l’autre d’ici pour attirer leur feu. Mes estimations sont "
        "formelles : le vaisseau que je piloterai ne reviendra pas. »\n\n"
        "Pas d’ancrage pour moi. Il n’y en a jamais eu. Juste un choix : le vaisseau que je garde, et celui que "
        "j’envoie mourir à ma place.\n\n"
        "« À toi de choisir, {name}. Vite. »",
        "In the hangar, there was nothing left but the voice of Grok 294.5, calm amid the alarms, and the two launch "
        "cradles. The Shield and the Phenix, side by side, engines already warm.\n\n"
        "“Both must go out,” Grok said. “I will fly the other one from here to draw their fire. My estimates are "
        "clear: the ship I fly will not come back.”\n\n"
        "No anchor for me. There never was one. Just a choice: the ship I keep, and the one I send to die in my "
        "place.\n\n"
        "“Your choice, {name}. Quickly.”"),
    "story_scene_lostp_t": ("La chute du Phenix", "The fall of the Phenix"),
    "story_scene_lostp": (
        "Le Phenix est sorti le premier, droit dans la nuée, toutes armes ouvertes. Grok le faisait voler comme "
        "personne : il plongeait, virait, revenait, et la horde l’a suivi, exactement comme prévu.\n\n"
        "Pendant ce temps j’ai percé de l’autre côté avec le NX01, et j’ai arraché les Avioïdes de la coque de la "
        "station, un par un. Quand j’ai enfin levé les yeux vers lui, le Phenix brûlait. Il est tombé vers Mars en une "
        "longue traînée de feu, comme l’oiseau dont il porte le nom. Mais celui-là ne renaîtra pas.\n\n"
        "Phobos tient. À peine. Et dans le silence revenu, Grok a parlé : pendant l’attaque, il a suivi les signaux qui "
        "guidaient la horde. Ils viennent de loin, de là où tout a commencé. De Triton, en orbite de Neptune, où la "
        "station Huygens s’est tue il y a deux ans, emportant ses 91 occupants.\n\n"
        "Il ne me reste qu’un vaisseau. Il faudra qu’il suffise.",
        "The Phenix went out first, straight into the swarm, every weapon open. Grok flew it like no one else: it "
        "dived, turned, came back, and the horde followed it, exactly as planned.\n\n"
        "Meanwhile I broke through on the other side with the NX01, and tore the Avioids off the station’s hull, one "
        "by one. When I finally looked up at it, the Phenix was burning. It fell towards Mars in a long trail of fire, "
        "like the bird it is named after. But this one will not be reborn.\n\n"
        "Phobos holds. Barely. And in the silence that came back, Grok spoke: during the attack, it followed the "
        "signals that guided the horde. They come from far away, from where it all began. From Triton, orbiting "
        "Neptune, where the Huygens station fell silent two years ago, taking its 91 occupants with it.\n\n"
        "I have only one ship left. It will have to be enough."),
    "story_scene_losts_t": ("La chute du NX01", "The fall of the NX01"),
    "story_scene_losts": (
        "Le Shield est sorti le premier. Le vieux NX01, celui qui m’avait ramené tant de fois. Grok l’a lancé droit "
        "dans la nuée, dôme ouvert, et la horde s’est jetée sur lui, exactement comme prévu.\n\n"
        "Pendant ce temps j’ai percé de l’autre côté avec le Phenix, et j’ai arraché les Avioïdes de la coque de la "
        "station, un par un. Quand j’ai enfin levé les yeux, le dôme du NX01 venait de s’éteindre. Il s’est brisé en "
        "silence, au-dessus de Mars, là où tout avait commencé pour moi.\n\n"
        "Phobos tient. À peine. Et dans le silence revenu, Grok a parlé : pendant l’attaque, il a suivi les signaux qui "
        "guidaient la horde. Ils viennent de loin, de là où tout a commencé. De Triton, en orbite de Neptune, où la "
        "station Huygens s’est tue il y a deux ans, emportant ses 91 occupants.\n\n"
        "Il ne me reste qu’un vaisseau. Il faudra qu’il suffise.",
        "The Shield went out first. The old NX01, the one that had brought me back so many times. Grok threw it "
        "straight into the swarm, dome open, and the horde rushed at it, exactly as planned.\n\n"
        "Meanwhile I broke through on the other side with the Phenix, and tore the Avioids off the station’s hull, "
        "one by one. When I finally looked up, the NX01’s dome had just gone out. It broke apart in silence, above "
        "Mars, where it had all begun for me.\n\n"
        "Phobos holds. Barely. And in the silence that came back, Grok spoke: during the attack, it followed the "
        "signals that guided the horde. They come from far away, from where it all began. From Triton, orbiting "
        "Neptune, where the Huygens station fell silent two years ago, taking its 91 occupants with it.\n\n"
        "I have only one ship left. It will have to be enough."),
    "story_scene_ups_t": ("Remise en état : le NX01", "Repairs: the NX01"),
    "story_scene_ups": (
        "Le NX01 est tout ce qui nous reste. Les techniciens de Phobos l’ont démonté jusqu’aux rivets, et Grok a "
        "dressé la liste de ce qui lui manque pour égaler les Shields d’avant la chute : des propulseurs complets, une "
        "coque renforcée, un blindage Tesla contre les murs électriques, un dôme qui tienne deux secondes.\n\n"
        "Rien de tout cela ne se fabrique ici. Il faudra aller le chercher, pièce par pièce, dans les dépôts "
        "abandonnés et les épaves des lunes de Jupiter, là où les Avioïdes rôdent encore.\n\n"
        "Quatre sorties. Quatre pièces. Et au bout, un Shield à cent pour cent.",
        "The NX01 is all we have left. The technicians of Phobos took it apart down to the rivets, and Grok drew up "
        "the list of what it lacks to match the Shields from before the fall: complete thrusters, a reinforced hull, "
        "Tesla shielding against the electric walls, a dome that holds for two seconds.\n\n"
        "None of it can be made here. It will have to be fetched, part by part, from the abandoned depots and the "
        "wrecks of the moons of Jupiter, where the Avioids still prowl.\n\n"
        "Four sorties. Four parts. And at the end, a Shield at one hundred per cent."),
    "story_scene_upp_t": ("Remise en état : le Phenix", "Repairs: the Phenix"),
    "story_scene_upp": (
        "Le Phenix est tout ce qui nous reste. Les techniciens de Phobos l’ont démonté jusqu’aux rivets, et Grok a "
        "dressé la liste de ce qui lui manque pour voler comme le prototype des plans d’origine : des propulseurs "
        "complets, une coque renforcée, et un cœur de flamme capable de tenir la forme Phenix jusqu’au bout.\n\n"
        "Rien de tout cela ne se fabrique ici. Il faudra aller le chercher, pièce par pièce, dans les dépôts "
        "abandonnés et les épaves des lunes de Jupiter, là où les Avioïdes rôdent encore.\n\n"
        "Trois sorties. Trois pièces. Et au bout, un Phenix à cent pour cent.",
        "The Phenix is all we have left. The technicians of Phobos took it apart down to the rivets, and Grok drew up "
        "the list of what it lacks to fly like the prototype of the original plans: complete thrusters, a reinforced "
        "hull, and a flame core able to hold the Phenix form to the end.\n\n"
        "None of it can be made here. It will have to be fetched, part by part, from the abandoned depots and the "
        "wrecks of the moons of Jupiter, where the Avioids still prowl.\n\n"
        "Three sorties. Three parts. And at the end, a Phenix at one hundred per cent."),
    "story_scene_wreckp_t": ("L'épave du Phenix", "The wreck of the Phenix"),
    "story_scene_wreckp": (
        "L’épave du Phenix dérive en orbite basse de Mars, entre deux nuages de débris. Les balayages de Grok sont "
        "formels : une partie de ses systèmes a survécu à la chute. Des pièces rares, que le vieux Wallems paierait une "
        "fortune.\n\n"
        "Les Avioïdes l’ont repérée eux aussi. Ils tournent autour comme des charognards.\n\n"
        "Je ne laisserai pas ses restes à ceux qui l’ont abattu.",
        "The wreck of the Phenix drifts in low orbit around Mars, between two clouds of debris. Grok’s scans are "
        "clear: part of its systems survived the fall. Rare parts, which old Wallems would pay a fortune for.\n\n"
        "The Avioids have spotted it too. They circle around it like scavengers.\n\n"
        "I will not leave its remains to those who shot it down."),
    "story_scene_wrecks_t": ("L'épave du NX01", "The wreck of the NX01"),
    "story_scene_wrecks": (
        "L’épave du NX01 dérive en orbite basse de Mars, entre deux nuages de débris. Les balayages de Grok sont "
        "formels : une partie de ses systèmes a survécu à la chute. Des pièces rares, que le vieux Wallems paierait une "
        "fortune.\n\n"
        "Les Avioïdes l’ont repérée eux aussi. Ils tournent autour comme des charognards.\n\n"
        "Le NX01 m’a ramené tant de fois. Cette fois, c’est moi qui vais le chercher.",
        "The wreck of the NX01 drifts in low orbit around Mars, between two clouds of debris. Grok’s scans are clear: "
        "part of its systems survived the fall. Rare parts, which old Wallems would pay a fortune for.\n\n"
        "The Avioids have spotted it too. They circle around it like scavengers.\n\n"
        "The NX01 brought me back so many times. This time, I am the one who goes to fetch it."),
    "story_scene_fin_t": ("La Riposte", "The Counterstrike"),
    "story_scene_fin": (
        "Les signaux de la horde convergent tous vers le même point : Triton. La station Huygens n’est plus qu’une "
        "ruine, mais quelque chose a grandi dessous, dans la glace. Un nid. Le cœur de la horde.\n\n"
        "Grok a tracé la route : Jupiter, Saturne, Uranus, Neptune. Chaque planète est gardée. Chaque passage devra "
        "être forcé.\n\n"
        "Je pars avec un seul vaisseau, à cent pour cent de ce qu’il peut être. Derrière moi, Phobos retient son "
        "souffle. Devant moi, la route de Huygens, plus de deux ans après le silence.",
        "The signals of the horde all converge on the same point: Triton. Huygens station is nothing but a ruin, but "
        "something has grown beneath it, in the ice. A nest. The heart of the horde.\n\n"
        "Grok has plotted the route: Jupiter, Saturn, Uranus, Neptune. Every planet is guarded. Every passage will "
        "have to be forced.\n\n"
        "I leave with a single ship, at one hundred per cent of what it can be. Behind me, Phobos holds its breath. "
        "Ahead of me, the road to Huygens, more than two years after the silence."),
    "story_scene_epilogue_t": ("Épilogue", "Epilogue"),
    "story_scene_epilogue_1": (
        "Le nid est mort. Sous la glace de Triton, le cœur de la horde s’est éteint dans un dernier éclair, et d’un "
        "coup, partout dans le système, les Avioïdes se sont arrêtés. Les formations se sont défaites. Les patrouilles "
        "ont dérivé, sans but, puis se sont tues.\n\n"
        "Pas de reddition. Pas de message. Exactement comme au premier jour : le silence.",
        "The nest is dead. Under the ice of Triton, the heart of the horde went out in a last flash, and all at once, "
        "everywhere in the system, the Avioids stopped. The formations came apart. The patrols drifted, aimless, then "
        "fell silent.\n\n"
        "No surrender. No message. Exactly as on the first day: silence."),
    "story_scene_epilogue_2": (
        "Il a fallu des semaines pour revenir jusqu’à Mars. Sur Phobos, ils m’attendaient tous : Kamarasov, Grok, les "
        "techniciens, et le vieux Wallems, venu de son astéroïde avec ses trompettes, évidemment.\n\n"
        "On a gravé les noms des 91 de Huygens sur la paroi du hangar. Puis ceux de tous les pilotes de Shield. À côté "
        "du mien, on a laissé une place pour le vaisseau que j’ai envoyé se sacrifier à ma place.\n\n"
        "Je m’appelle {name}. J’étais le dernier pilote. Je ne le suis plus : demain, la première promotion de la "
        "nouvelle EDF prend les commandes.",
        "It took weeks to get back to Mars. On Phobos, they were all waiting for me: Kamarasov, Grok, the "
        "technicians, and old Wallems, come from his asteroid with his trumpets, of course.\n\n"
        "We carved the names of the 91 of Huygens on the wall of the hangar. Then those of all the Shield pilots. "
        "Next to mine, we left a place for the ship I sent to be sacrificed in my place.\n\n"
        "My name is {name}. I was the last pilot. I am no longer: tomorrow, the first class of the new EDF takes "
        "the controls."),
    "story_scene_epilogue_2v": (
        "Il a fallu des semaines pour revenir jusqu’à Mars. Sur Phobos, ils m’attendaient tous : Grok, les "
        "techniciens, et le vieux Wallems, venu de son astéroïde avec ses trompettes, évidemment.\n\n"
        "On a gravé les noms des 91 de Huygens sur la paroi du hangar. Puis ceux de tous les pilotes de Shield, et "
        "celui du professeur Kamarasov. À côté du mien, on a laissé une place pour le vaisseau que j’ai envoyé se "
        "sacrifier à ma place.\n\n"
        "Je m’appelle {name}. J’étais le dernier pilote. Je ne le suis plus : demain, la première promotion de la "
        "nouvelle EDF prend les commandes.",
        "It took weeks to get back to Mars. On Phobos, they were all waiting for me: Grok, the technicians, and old "
        "Wallems, come from his asteroid with his trumpets, of course.\n\n"
        "We carved the names of the 91 of Huygens on the wall of the hangar. Then those of all the Shield pilots, and "
        "that of Professor Kamarasov. Next to mine, we left a place for the ship I sent to be sacrificed in my place.\n\n"
        "My name is {name}. I was the last pilot. I am no longer: tomorrow, the first class of the new EDF takes "
        "the controls."),
}
# The VIP rescue (Act 2 BONUS, src/escort.py) and its scene. French and English for now, like Act 3.
_VIP_TEXTS = {
    "story_m_vip": ("BONUS : sauvetage VIP", "BONUS: VIP rescue"),
    "story_m_vip_hud": ("BONUS : sauvetage VIP", "BONUS: VIP rescue"),
    "story_m_vip_b": ("Escorte le vaisseau VIP jusqu'au bord droit : s'il est touché, c'est perdu. Ne le bloque pas, "
                      "passe au-dessus.",
                      "Escort the VIP ship to the right edge: if it is hit, it is lost. Do not block it, fly over it."),
    "story_log_vip": ("BONUS — le vaisseau VIP est passé, sain et sauf.", "BONUS — the VIP ship got through, safe and sound."),
    "story_vip_hud": ("VIP : {p} %", "VIP: {p} %"),
    "story_vip_lost": ("LE VAISSEAU VIP EST DÉTRUIT", "THE VIP SHIP IS DESTROYED"),
    "story_vip_safe": ("LE VAISSEAU VIP EST PASSÉ !", "THE VIP SHIP GOT THROUGH!"),
    "wingman_name": ("SACHA", "SACHA"),
    "wingman_hello": ("Sacha : « Je suis sur ton aile. On y va ! »", "Sacha: \"I'm on your wing. Let's go!\""),
    "wingman_hit_1": ("Sacha : « Touché, mais ça tient ! »", "Sacha: \"I'm hit, but she holds!\""),
    "wingman_hit_2": ("Sacha : « Ça fume de partout… je reste avec toi ! »",
                      "Sacha: \"Smoke everywhere… I'm staying with you!\""),
    "wingman_hit_3": ("Sacha : « Trop de dégâts ! Je rentre à Phobos. Bonne chance ! »",
                      "Sacha: \"Too much damage! Heading back to Phobos. Good luck!\""),
    "wingman_wave": ("Sacha : « Encore une vague, je te couvre ! »", "Sacha: \"One more wave, I've got you covered!\""),
    "story_m_ast1": ("Ceinture d'astéroïdes I", "Asteroid belt I"),
    "story_m_ast2": ("Ceinture d'astéroïdes II", "Asteroid belt II"),
    "story_m_ast3": ("Ceinture d'astéroïdes III", "Asteroid belt III"),
    "story_m_ast_hud": ("Ceinture d'astéroïdes", "Asteroid belt"),
    "story_m_ast_b": ("Ouvre la route : détruis {n} astéroïdes (gauche / droite pour tourner, haut pour pousser), puis vide l'écran. Rejouable.",
                      "Open the road: destroy {n} asteroids (left / right to turn, up to thrust), then clear the screen. Replayable."),
    "story_log_ast1": ("La route à travers la ceinture est ouverte.", "The road through the belt is open."),
    "story_log_ast2": ("Le couloir de la ceinture est rouvert.", "The corridor through the belt is open again."),
    "story_log_ast3": ("La porte de la ceinture est forcée.", "The gate of the belt is forced."),
    "story_asteroids_hud": ("ASTÉROÏDES : {n}/{m}", "ASTEROIDS: {n}/{m}"),
    "story_scene_vip_t": ("Lyra Voss", "Lyra Voss"),
    "story_film_lyra1_t": ("Concert privé Lyra Voss - 1. Eternal Dawn", "Lyra Voss private concert - 1. Eternal Dawn"),
    "story_film_lyra2_t": ("Concert privé Lyra Voss - 2. What We Lost", "Lyra Voss private concert - 2. What We Lost"),
    "story_film_lyra3_t": ("Concert privé Lyra Voss - 3. No Mercy Left", "Lyra Voss private concert - 3. No Mercy Left"),
    "story_scene_vip": (
        "Vous ne devinerez jamais qui était à bord du vaisseau qu’on a sauvé…\n\n"
        "Lyra Voss ! La plus grande star du système solaire !\n"
        "Pour nous remercier, elle donne un concert privé ce soir, sur la scène du Dernier Rempart, pour toute la "
        "station Phobos.\n"
        "Lyra Voss… Elle va chanter à quelques mètres de nous.\n"
        "Bon sang, aujourd’hui j’ai une raison de plus d’adorer mon boulot de pilote.",
        "You will never guess who was on board the ship we saved…\n\n"
        "Lyra Voss! The biggest star in the solar system!\n"
        "To thank us, she is giving a private concert tonight, on the stage of the Last Bulwark, for the whole of "
        "Phobos station.\n"
        "Lyra Voss… She is going to sing a few metres away from us.\n"
        "Damn, today I have one more reason to love my job as a pilot."),
}

# The scenes of the asteroid belt, the prelude of the main series of each act (French and English; the other languages show
# the English text until the French one is validated).
_BELT_TEXTS = {
    "story_scene_ast1_t": ("Ceinture I : la route de Jupiter", "Belt I: the road to Jupiter"),
    "story_scene_ast1": (
        "Entre Mars et Jupiter, la ceinture d’astéroïdes s’étire comme un mur de roche en mouvement. Des millions de blocs, du "
        "caillou au rocher grand comme une station, tournent dans un ballet que personne n’a jamais vraiment dompté. Avant "
        "l’invasion, les convois la traversaient par des couloirs balisés. Aujourd’hui les balises se sont tues, et les "
        "Avioïdes se glissent derrière les blocs pour tendre leurs embuscades.\n\n"
        "Pour atteindre l’épave du Shield, il faut d’abord rouvrir une route. Grok a tracé un corridor sur ses cartes : "
        "il suffira de pulvériser assez de roche pour qu’un vaisseau passe sans se faire écraser. Soixante blocs, pas un de moins.\n\n"
        "Le NX01 n’a pas été conçu pour ça. Il tourne, il pousse, il tire, et il dérive, sans rien pour le freiner. "
        "Alors je ferai ce que font les pilotes de la ceinture depuis toujours : tirer sur tout ce qui bouge, "
        "et ne jamais cesser de bouger.",
        "Between Mars and Jupiter, the asteroid belt stretches like a moving wall of rock. Millions of blocks, from pebbles to "
        "rocks the size of a station, turn in a ballet nobody has ever really tamed. Before the invasion, convoys crossed it "
        "by marked corridors. Today the beacons have fallen silent, and the Avioids slip behind the blocks to set their "
        "ambushes.\n\n"
        "To reach the wreck of the Shield, a road must be opened first. Grok has drawn a corridor on his charts: it is enough "
        "to pulverise enough rock for a ship to pass without being crushed. Sixty blocks, not one fewer.\n\n"
        "The NX01 was not built for this. It turns, it thrusts, it fires, and it drifts, with nothing to stop it. "
        "So I will do what the belt pilots have always done: shoot at everything that moves, and never stop moving."),
    "story_scene_ast2_t": ("Ceinture II : le couloir de Hungaria", "Belt II: the Hungaria corridor"),
    "story_scene_ast2": (
        "La route que nous avions ouverte s’est refermée. En quelques semaines, les Avioïdes ont poussé de nouveaux blocs "
        "dans le couloir, par centaines, avec une précision qui ne doit rien au hasard. Depuis son astéroïde de Hungaria, "
        "le vieux Wallems nous a fait passer un message : plus personne n’arrive jusqu’à lui, et ses trompettes ne portent "
        "plus assez loin pour couvrir le vacarme des impacts.\n\n"
        "Le signal du Phenix vient de l’autre côté de la ceinture. Pour l’atteindre, il faut rouvrir le couloir. "
        "Quatre-vingts blocs, cette fois : plus de roche, plus de morceaux, et plus de temps pour que les soucoupes "
        "viennent nous chercher.\n\n"
        "Je connais la manœuvre. Je tourne, je pousse, je tire, et je laisse la roche faire le reste.",
        "The road we had opened has closed again. In a few weeks, the Avioids have pushed new blocks into the corridor, by "
        "the hundred, with a precision that owes nothing to chance. From his asteroid in Hungaria, old Wallems has sent us "
        "a message: nobody reaches him any more, and his trumpets no longer carry far enough to cover the din of the "
        "impacts.\n\n"
        "The Phenix signal comes from the other side of the belt. To reach it, the corridor must be opened again. "
        "Eighty blocks this time: more rock, more pieces, and more time for the saucers to come for us.\n\n"
        "I know the manoeuvre. I turn, I thrust, I fire, and I let the rock do the rest."),
    "story_scene_ast3_t": ("Ceinture III : la porte de la Riposte", "Belt III: the gate of the Riposte"),
    "story_scene_ast3": (
        "Tout est prêt. Le vaisseau est à cent pour cent, et la route de Jupiter passe, une dernière fois, par la ceinture. "
        "Mais ce n’est plus un champ de roche que je vais traverser : c’est une porte que les Avioïdes ont refermée de toute "
        "leur masse. Cent blocs, selon Grok, avant que le passage tienne assez longtemps pour laisser filer une flotte "
        "entière.\n\n"
        "Derrière moi, les pilotes de Phobos attendent le signal. Devant moi, la poussière. Je n’ai qu’une chose à faire : "
        "ouvrir. Après, il n’y aura plus de retour.",
        "Everything is ready. The ship is at one hundred per cent, and the road to Jupiter passes, one last time, through the "
        "belt. But this is no longer a field of rock I am about to cross: it is a gate the Avioids have shut with all "
        "their mass. One hundred blocks, according to Grok, before the passage holds long enough for a whole fleet to "
        "slip through.\n\n"
        "Behind me, the Phobos pilots wait for the signal. Ahead of me, the dust. I have only one thing to do: open it. "
        "After that, there will be no way back."),
}

# The visual novel that begins after the concert of Lyra Voss (French and English; the other languages show the English text
# until the French one is validated).
_VN_TEXTS = {
    "story_film_vn1_t": ("Visual novel - Scène 1 : le bar de Phobos", "Visual novel - Scene 1: the Phobos bar"),
    "cheat_vn_on": ("VISUAL NOVEL : TOUTES LES SCÈNES", "VISUAL NOVEL: ALL SCENES"),
    "cheat_vn_off": ("VISUAL NOVEL : NORMAL", "VISUAL NOVEL: NORMAL"),
    "cheat_story": ("CODE {code} : ACTIF À L'OUVERTURE DU PILOTE", "CODE {code}: ON WHEN A PILOT IS OPENED"),
    "story_vn_lyra": ("LYRA VOSS", "LYRA VOSS"),
    "story_vn1_t": ("Scène 1 : le bar de Phobos", "Scene 1: the Phobos bar"),
    # (a line that begins with a star is narration; an empty line cuts the text in pages, see story_vn.pages)
    "story_vn1_q": (
        "« Ah. Mon sauveur est vivant. C’est plutôt rassurant. »\n"
        "*Elle désigne la chaise en face d’elle.\n"
        "« Assieds-toi, si tu as le temps. Je t’offre un verre. Enfin… avec les restrictions actuelles, ce sera "
        "probablement un truc synthétique qui prétend être du whisky. »\n"
        "\n"
        "*Un bref sourire.\n"
        "« Je voulais te remercier. Pour de vrai, cette fois. Pas avec un communiqué de presse ou une photo "
        "officielle. »\n"
        "*Elle joue avec son verre.\n"
        "\n"
        "« Alors, dis-moi… tu savais qui j’étais, quand tu m’as sortie de là-bas ? »",
        "“Ah. My savior is alive. That’s rather reassuring.”\n"
        "*She points to the chair across from her.\n"
        "“Sit down, if you have the time. I’ll buy you a drink. Well… with the current restrictions, it will "
        "probably be some synthetic stuff pretending to be whisky.”\n"
        "\n"
        "*A brief smile.\n"
        "“I wanted to thank you. For real, this time. Not with a press release or an official photo.”\n"
        "*She plays with her glass.\n"
        "\n"
        "“So, tell me… did you know who I was, when you pulled me out of there?”"),
    "story_vn1_a1": (
        "« Oui. Tu es Lyra Voss, la chanteuse. Mais j’avais des gens à sauver. Je n’allais pas te laisser mourir. »",
        "“Yes. You’re Lyra Voss, the singer. But I had people to save. I wasn’t going to let you die.”"),
    "story_vn1_a2": (
        "« Bien sûr que je te connaissais. Même dans une base militaire, il faudrait vivre dans un caisson pour "
        "ne jamais avoir entendu parler de toi. »",
        "“Of course I knew you. Even on a military base, you’d have to live in a cryo-pod never to have heard of "
        "you.”"),
    "story_vn1_a3": (
        "« Je savais qui tu étais. Mais à ce moment-là, tu n’étais pas une star. Tu étais quelqu’un qui allait se "
        "faire tuer. »",
        "“I knew who you were. But at that moment, you weren’t a star. You were someone who was about to get "
        "killed.”"),
    "story_vn1_a4": (
        "« Je ne savais pas qui tu étais. J’ai compris après. Tu m’aurais vu agir exactement de la même façon si "
        "tu avais été n’importe qui d’autre. »",
        "“I didn’t know who you were. I understood afterwards. You’d have seen me act exactly the same way if you "
        "had been anyone else.”"),
    "story_vn1_r1": (
        "*Lyra paraît sincèrement surprise.\n"
        "« C’est tout ? Pas de demande d’autographe ? Pas de déclaration sur la façon dont ma musique a changé ta "
        "vie ? »\n"
        "*Elle rit doucement.\n"
        "« Je plaisante. Enfin, à moitié. C’est agréable, pour une fois, de ne pas avoir l’impression que quelqu’un "
        "attend quelque chose de moi. »",
        "*Lyra looks genuinely surprised.\n"
        "“That’s it? No request for an autograph? No speech about how my music changed your life?”\n"
        "*She laughs softly.\n"
        "“I’m kidding. Well, half kidding. It’s nice, for once, not to feel like someone expects something from "
        "me.”"),
    "story_vn1_r2": (
        "*Elle relève le menton avec un air faussement majestueux.\n"
        "« Je vois. Ma réputation me précède jusque dans les installations militaires. Je vais finir par croire que "
        "je suis plus dangereuse que les extraterrestres. »\n"
        "*Elle rit, puis son expression s’adoucit.\n"
        "« Mais sérieusement… merci. Je suis contente que tu sois venu t’asseoir avec moi. »",
        "*She lifts her chin with a mock-majestic air.\n"
        "“I see. My reputation precedes me all the way into military installations. I’ll end up thinking I’m more "
        "dangerous than the aliens.”\n"
        "*She laughs, then her expression softens.\n"
        "“But seriously… thank you. I’m glad you came to sit with me.”"),
    "story_vn1_r3": (
        "*Lyra cesse de jouer avec son verre.\n"
        "« Quelqu’un. »\n"
        "*Elle répète le mot à voix basse, comme si elle voulait en vérifier le sens.\n"
        "« Tu sais, c’est bizarre. Des milliers de personnes me disent que je suis exceptionnelle. Mais j’ai "
        "parfois l’impression qu’elles ne voient que ce qu’elles veulent voir. »\n"
        "\n"
        "*Elle te regarde.\n"
        "« Toi, tu ne me connaissais même pas personnellement. Et pourtant, tu as risqué ta peau. »\n"
        "*Elle esquisse un sourire un peu maladroit.\n"
        "« Je ne sais pas trop quoi te dire. Ce n’est pas habituel pour moi. »",
        "*Lyra stops playing with her glass.\n"
        "“Someone.”\n"
        "*She repeats the word in a low voice, as if to check its meaning.\n"
        "“You know, it’s strange. Thousands of people tell me I’m exceptional. But sometimes I feel they only see "
        "what they want to see.”\n"
        "\n"
        "*She looks at you.\n"
        "“You didn’t even know me personally. And yet you risked your neck.”\n"
        "*She gives a slightly awkward smile.\n"
        "“I don’t really know what to say to you. This isn’t usual for me.”"),
    "story_vn1_r4": (
        "*Lyra semble réfléchir à ta réponse.\n"
        "« Tu veux dire que j’ai été sauvée par un type qui ne connaissait même pas mes chansons ? »\n"
        "*Elle secoue la tête avec un sourire.\n"
        "« Mon ego vient de prendre un sacré coup. »\n"
        "\n"
        "*Puis, plus sérieusement :\n"
        "« Mais je crois que je préfère ça. Au moins, je sais que tu ne l’as pas fait pour pouvoir raconter à tes "
        "copains que tu as sauvé Lyra Voss. »\n"
        "*Elle lève son verre.\n"
        "« À cette rencontre improbable, alors. »",
        "*Lyra seems to think over your answer.\n"
        "“You mean I was saved by a guy who didn’t even know my songs?”\n"
        "*She shakes her head with a smile.\n"
        "“My ego just took quite a blow.”\n"
        "\n"
        "*Then, more seriously:\n"
        "“But I think I prefer it that way. At least I know you didn’t do it to tell your friends you saved Lyra "
        "Voss.”\n"
        "*She raises her glass.\n"
        "“To this unlikely meeting, then.”"),
    "story_vn2_t": ("Scène 2 : le hangar", "Scene 2: the hangar"),
    "story_vn2_j": ("Visual novel - Scène 2 : le hangar", "Visual novel - Scene 2: the hangar"),
    "story_vn2_q": (
        "*Le lendemain, tu rentres d’une mission de reconnaissance. Ton appareil vient à peine de rejoindre son "
        "emplacement que tu aperçois Lyra près de la zone d’accès.\n"
        "*Elle discute avec un technicien chargé de vérifier les autorisations de transport. Lorsqu’elle entend "
        "les moteurs s’arrêter, elle tourne brusquement la tête.\n"
        "\n"
        "*Son visage s’éclaire avant qu’elle ne reprenne une expression plus neutre.\n"
        "*Elle attend que tu descendes.\n"
        "« Salut. Alors, tu es encore entier. »\n"
        "*Elle croise les bras.\n"
        "\n"
        "« Je sais, je sais. Tu vas me dire que c’est ton boulot et que tu sais ce que tu fais. Mais il y a eu une "
        "alerte pendant votre sortie. Personne ne savait exactement ce qui se passait. »\n"
        "*Elle détourne les yeux vers ton appareil.\n"
        "« J’ai trouvé ça… désagréable. »\n"
        "\n"
        "*Un silence.\n"
        "« C’est idiot, hein ? Je te connais à peine. »",
        "*The next day, you come back from a reconnaissance mission. Your craft has barely reached its spot when "
        "you spot Lyra near the access area.\n"
        "*She is talking with a technician in charge of checking the transport clearances. When she hears the "
        "engines stop, she turns her head sharply.\n"
        "\n"
        "*Her face lights up before she puts on a more neutral expression.\n"
        "*She waits for you to climb down.\n"
        "“Hi. So, you’re still in one piece.”\n"
        "*She crosses her arms.\n"
        "\n"
        "“I know, I know. You’re going to tell me it’s your job and you know what you’re doing. But there was an "
        "alert during your sortie. Nobody knew exactly what was going on.”\n"
        "*She looks away toward your craft.\n"
        "“I found that… unpleasant.”\n"
        "\n"
        "*A silence.\n"
        "“It’s silly, isn’t it? I barely know you.”"),
    "story_vn2_a1": (
        "« Tu n’as pas à t’inquiéter pour moi. Je connais les risques. »",
        "“You don’t have to worry about me. I know the risks.”"),
    "story_vn2_a2": (
        "« Ça fait partie du métier. Mais je suis content que quelqu’un ait remarqué mon absence. »",
        "“It’s part of the job. But I’m glad someone noticed I was gone.”"),
    "story_vn2_a3": (
        "« Tu t’es inquiétée pour moi ? Je suis touché. »",
        "“You were worried about me? I’m touched.”"),
    "story_vn2_a4": (
        "« Pour être honnête, je me suis demandé si tu allais bien, moi aussi. Tu n’as pas eu une journée facile. »",
        "“To be honest, I wondered if you were okay too. You haven’t had an easy day.”"),
    "story_vn2_r1": (
        "*Lyra pince légèrement les lèvres.\n"
        "« Je m’en doute. Tu n’as pas vraiment le profil de quelqu’un qui découvre le danger. »\n"
        "*Elle regarde le sol, puis hausse les épaules.\n"
        "« Oublie ça. Je voulais juste savoir si tout allait bien. »",
        "*Lyra purses her lips slightly.\n"
        "“I figured. You don’t really look like someone discovering danger.”\n"
        "*She looks at the floor, then shrugs.\n"
        "“Forget it. I just wanted to know if everything was alright.”"),
    "story_vn2_r2": (
        "*Elle relève les yeux vers toi.\n"
        "« Quelqu’un ? Attention, je pourrais presque croire que tu parles de moi. »\n"
        "*Elle sourit, visiblement soulagée.\n"
        "« Bon. Puisque tu es là, je vais arrêter de me faire des films. J’ai déjà assez de choses à gérer en ce "
        "moment. »",
        "*She raises her eyes to you.\n"
        "“Someone? Careful, I could almost believe you’re talking about me.”\n"
        "*She smiles, visibly relieved.\n"
        "“Well. Since you’re here, I’ll stop imagining things. I already have enough to deal with right now.”"),
    "story_vn2_r3": (
        "*Lyra ouvre la bouche, puis la referme.\n"
        "« Ne prends pas cet air-là ! Je ne suis pas en train de te déclarer ma flamme. »\n"
        "*Elle s’interrompt et fronce les sourcils.\n"
        "« Enfin… ce n’est pas ce que je voulais dire. »\n"
        "\n"
        "*Elle passe une main dans ses cheveux.\n"
        "« Tu vois ? C’est exactement pour ça que je préfère parler devant dix mille personnes. Elles ne peuvent "
        "pas me poser de questions. »",
        "*Lyra opens her mouth, then closes it.\n"
        "“Don’t look like that! I’m not declaring my love for you.”\n"
        "*She stops and frowns.\n"
        "“Well… that’s not what I meant.”\n"
        "\n"
        "*She runs a hand through her hair.\n"
        "“See? That’s exactly why I prefer to speak in front of ten thousand people. They can’t ask me "
        "questions.”"),
    "story_vn2_r4": (
        "*Lyra semble déconcertée.\n"
        "« Tu t’inquiètes pour moi alors que tu viens de rentrer d’une mission où tu aurais pu y rester ? »\n"
        "*Elle laisse échapper un petit rire incrédule.\n"
        "« C’est toi qui es censé revenir avec des blessures et réclamer qu’on s’occupe de toi. Pas l’inverse. »\n"
        "\n"
        "*Son sourire devient plus tendre.\n"
        "« Mais… merci. Ça me fait du bien que quelqu’un me demande comment je vais sans attendre que je lui "
        "raconte une histoire amusante. »",
        "*Lyra seems thrown.\n"
        "“You’re worried about me, when you’ve just come back from a mission where you could have died?”\n"
        "*She lets out a small, incredulous laugh.\n"
        "“You’re the one who’s supposed to come back wounded and ask to be looked after. Not the other way "
        "around.”\n"
        "\n"
        "*Her smile becomes softer.\n"
        "“But… thank you. It does me good that someone asks how I am without waiting for me to tell them a funny "
        "story.”"),
    "story_vn3_t": ("Scène 3 : le pont d’observation", "Scene 3: the observation deck"),
    "story_vn3_j": ("Visual novel - Scène 3 : le pont d’observation", "Visual novel - Scene 3: the observation deck"),
    "story_vn3_q": (
        "*La baie d’observation donne sur Mars. La planète occupe l’horizon, immense, avec ses lumières "
        "artificielles qui témoignent de l’activité des colonies encore debout.\n"
        "*Lyra est seule. Elle porte un casque audio autour du cou et écoute une maquette musicale sur son "
        "terminal.\n"
        "\n"
        "*Lorsqu’elle te voit, elle retire son casque.\n"
        "« Tu arrives à point nommé. J’ai besoin d’un avis extérieur. »\n"
        "*Elle te tend une oreillette.\n"
        "« C’est un morceau que je prépare pour le concert d’Eloncity. Je ne sais pas encore si je le garde. »\n"
        "\n"
        "*Elle hésite.\n"
        "« Il est différent de ce que je fais d’habitude. Plus lent. Moins… spectaculaire. »\n"
        "*Elle regarde Mars.\n"
        "« Tout le monde attend que je revienne avec un grand show. Des lumières, des guitares, des explosions sur "
        "les écrans. Quelque chose qui leur fasse oublier la guerre pendant deux heures. »\n"
        "\n"
        "*Elle te regarde à nouveau.\n"
        "« Mais je ne suis pas certaine d’avoir envie de faire semblant que tout va bien. »",
        "*The observation window looks out on Mars. The planet fills the horizon, immense, with the artificial "
        "lights that show the activity of the colonies still standing.\n"
        "*Lyra is alone. She wears headphones around her neck and listens to a demo on her terminal.\n"
        "\n"
        "*When she sees you, she takes off her headphones.\n"
        "“You’re just in time. I need an outside opinion.”\n"
        "*She holds out an earbud.\n"
        "“It’s a piece I’m preparing for the Eloncity concert. I don’t know yet whether I’ll keep it.”\n"
        "\n"
        "*She hesitates.\n"
        "“It’s different from what I usually do. Slower. Less… spectacular.”\n"
        "*She looks at Mars.\n"
        "“Everyone expects me to come back with a big show. Lights, guitars, explosions on the screens. "
        "Something that makes them forget the war for two hours.”\n"
        "\n"
        "*She looks at you again.\n"
        "“But I’m not sure I feel like pretending everything is fine.”"),
    "story_vn3_a1": (
        "« Les gens ont besoin de spectacle. Donne-leur ce qu’ils attendent de toi. »",
        "“People need a show. Give them what they expect from you.”"),
    "story_vn3_a2": (
        "« Je ne connais pas grand-chose à la musique, mais si ce morceau te ressemble, garde-le. »",
        "“I don’t know much about music, but if this piece is like you, keep it.”"),
    "story_vn3_a3": (
        "« Je pense que les gens ont besoin d’entendre quelque chose de vrai. Ils savent que la guerre existe. Tu "
        "n’as pas besoin de leur mentir pour leur redonner espoir. »",
        "“I think people need to hear something real. They know the war exists. You don’t need to lie to them to "
        "give them hope.”"),
    "story_vn3_a4": (
        "« Si tu veux, je peux te donner un avis honnête. Mais je préfère te prévenir : je risque de te dire ce que "
        "je pense vraiment. »",
        "“If you like, I can give you an honest opinion. But I’d better warn you: I might tell you what I really "
        "think.”"),
    "story_vn3_r1": (
        "*Lyra hoche lentement la tête.\n"
        "« C’est probablement ce que mon producteur dirait. »\n"
        "*Elle remet son casque autour du cou.\n"
        "« Et il n’aurait pas forcément tort. Mais j’espérais que tu me donnerais un avis un peu plus "
        "personnel. »",
        "*Lyra slowly nods.\n"
        "“That’s probably what my producer would say.”\n"
        "*She puts her headphones back around her neck.\n"
        "“And he wouldn’t necessarily be wrong. But I was hoping you’d give me a more personal opinion.”"),
    "story_vn3_r2": (
        "*Elle te regarde avec un sourire discret.\n"
        "« Tu sais, je passe ma vie à entendre des gens m’expliquer ce qui va marcher. Les producteurs, les "
        "journalistes, les organisateurs… »\n"
        "*Elle tapote son terminal.\n"
        "« C’est reposant, quelqu’un qui me dit simplement de faire ce que je veux. »",
        "*She looks at you with a discreet smile.\n"
        "“You know, I spend my life hearing people explain what will work. Producers, journalists, "
        "organizers…”\n"
        "*She taps her terminal.\n"
        "“It’s restful, someone who simply tells me to do what I want.”"),
    "story_vn3_r3": (
        "*Lyra reste silencieuse quelques secondes.\n"
        "« C’est exactement ce que je n’arrivais pas à formuler. »\n"
        "*Elle relance un passage du morceau.\n"
        "« Je veux qu’ils puissent chanter, danser, crier… mais aussi se rappeler pourquoi ils sont encore là. "
        "Pour ceux qui sont morts. Pour ceux qui se battent. Pour ceux qui n’ont plus grand-chose à attendre. »\n"
        "\n"
        "*Elle retire l’oreillette et te la tend.\n"
        "« Tu pourrais rester encore un peu ? J’aimerais te faire écouter le reste. »\n"
        "*Sa voix devient plus légère.\n"
        "« Et ne t’inquiète pas, je ne te demanderai pas de signer un contrat avec ma maison de disques. »",
        "*Lyra stays silent for a few seconds.\n"
        "“That’s exactly what I couldn’t put into words.”\n"
        "*She replays a passage of the piece.\n"
        "“I want them to be able to sing, dance, shout… but also to remember why they’re still here. For those "
        "who died. For those who fight. For those who have little left to look forward to.”\n"
        "\n"
        "*She takes out the earbud and hands it to you.\n"
        "“Could you stay a little longer? I’d like you to hear the rest.”\n"
        "*Her voice becomes lighter.\n"
        "“And don’t worry, I won’t ask you to sign a contract with my record label.”"),
    "story_vn3_r4": (
        "*Lyra sourit franchement.\n"
        "« Voilà qui est terrifiant. Une personne qui n’a pas peur de contrarier Lyra Voss. »\n"
        "*Elle te tend l’oreillette.\n"
        "« D’accord. Mais si tu me dis que c’est mauvais, tu devras au moins m’expliquer pourquoi. »\n"
        "\n"
        "*Elle marque une pause.\n"
        "« Et si tu aimes, tu peux le dire aussi. Je ne suis pas complètement immunisée contre les compliments, "
        "contrairement à ce qu’on raconte. »",
        "*Lyra smiles openly.\n"
        "“How terrifying. Someone who isn’t afraid of upsetting Lyra Voss.”\n"
        "*She holds out the earbud.\n"
        "“Alright. But if you tell me it’s bad, you’ll have to at least explain why.”\n"
        "\n"
        "*She pauses.\n"
        "“And if you like it, you can say so too. I’m not completely immune to compliments, whatever they "
        "say.”"),
    "story_vn4_t": ("Scène 4 : le refuge", "Scene 4: the refuge"),
    "story_vn4_j": ("Visual novel - Scène 4 : le refuge", "Visual novel - Scene 4: the refuge"),
    "story_vn4_q": (
        "*La station a instauré un couvre-feu partiel après une nouvelle alerte. Les couloirs sont calmes et les "
        "réfugiés se sont regroupés dans les espaces communs.\n"
        "*Tu passes devant une petite salle de repos et tu entends une guitare. La porte est entrouverte.\n"
        "\n"
        "*À l’intérieur, Lyra est assise sur un canapé, une guitare acoustique sur les genoux. Elle chante à voix "
        "basse, sans amplification, sans effets, sans public.\n"
        "*Lorsqu’elle te remarque, elle s’interrompt brusquement.\n"
        "« Oh, merde. Depuis combien de temps tu es là ? »\n"
        "*Elle pose une main sur les cordes pour les étouffer.\n"
        "\n"
        "« Ce n’est pas un morceau terminé. Et ce n’est pas prévu pour le concert. »\n"
        "*Elle cherche ses mots.\n"
        "« C’est juste… quelque chose que je joue quand j’arrive pas à dormir. »\n"
        "\n"
        "*Elle rit nerveusement.\n"
        "« Tu peux oublier que tu as entendu ça. Je suis sérieuse. »",
        "*The station has imposed a partial curfew after a new alert. The corridors are quiet and the refugees "
        "have gathered in the common areas.\n"
        "*You walk past a small rest room and hear a guitar. The door is ajar.\n"
        "\n"
        "*Inside, Lyra sits on a couch, an acoustic guitar on her lap. She sings in a low voice, without "
        "amplification, without effects, without an audience.\n"
        "*When she notices you, she stops abruptly.\n"
        "“Oh, damn. How long have you been there?”\n"
        "*She lays a hand on the strings to mute them.\n"
        "\n"
        "“It’s not a finished piece. And it’s not meant for the concert.”\n"
        "*She searches for her words.\n"
        "“It’s just… something I play when I can’t sleep.”\n"
        "\n"
        "*She laughs nervously.\n"
        "“You can forget you heard that. I’m serious.”"),
    "story_vn4_a1": (
        "« D’accord. Je ne dirai rien à personne. »",
        "“Alright. I won’t tell anyone.”"),
    "story_vn4_a2": (
        "« Je comprends. Tout le monde a besoin d’un endroit où il n’a pas à jouer un rôle. »",
        "“I understand. Everyone needs a place where they don’t have to play a part.”"),
    "story_vn4_a3": (
        "« Tu n’as pas besoin de te cacher avec moi. Je ne suis pas venu chercher une performance. »",
        "“You don’t need to hide with me. I didn’t come looking for a performance.”"),
    "story_vn4_a4": (
        "« Tu sais, si tu veux me convaincre que tu es une grande chanteuse, tu devras faire mieux que ça. »",
        "“You know, if you want to convince me you’re a great singer, you’ll have to do better than that.”"),
    "story_vn4_r1": (
        "*Lyra semble soulagée.\n"
        "« Merci. »\n"
        "*Elle repose les doigts sur les cordes, puis ajoute :\n"
        "« C’est idiot, je sais. Je monte sur scène devant des foules entières, mais je ne supporte pas qu’on "
        "m’entende quand je ne suis pas prête. »\n"
        "\n"
        "*Elle te lance un petit sourire.\n"
        "« Tu peux rester, si tu veux. Je ne jouerai peut-être pas, mais tu peux rester. »",
        "*Lyra looks relieved.\n"
        "“Thank you.”\n"
        "*She puts her fingers back on the strings, then adds:\n"
        "“It’s silly, I know. I go on stage in front of entire crowds, but I can’t stand being heard when I’m "
        "not ready.”\n"
        "\n"
        "*She gives you a small smile.\n"
        "“You can stay, if you like. I might not play, but you can stay.”"),
    "story_vn4_r2": (
        "*Lyra te regarde attentivement.\n"
        "« Oui. C’est exactement ça. »\n"
        "*Elle effleure les cordes de sa guitare.\n"
        "« Quand je suis sur scène, je sais qui je dois être. Je sais quoi dire, quoi faire, où regarder. Même "
        "les silences sont prévus. »\n"
        "\n"
        "*Elle baisse les yeux.\n"
        "« Ici, je ne sais pas toujours quoi faire de moi-même. »",
        "*Lyra looks at you attentively.\n"
        "“Yes. That’s exactly it.”\n"
        "*She brushes the strings of her guitar.\n"
        "“When I’m on stage, I know who I’m supposed to be. I know what to say, what to do, where to look. Even "
        "the silences are planned.”\n"
        "\n"
        "*She lowers her eyes.\n"
        "“Here, I don’t always know what to do with myself.”"),
    "story_vn4_r3": (
        "*Lyra reste immobile un instant.\n"
        "« Tu sais que tu dis des choses assez déstabilisantes, parfois ? »\n"
        "*Elle sourit, mais son regard reste sérieux.\n"
        "« Je crois que c’est la première fois depuis longtemps que je peux être avec quelqu’un sans me demander "
        "ce qu’il attend de moi. »\n"
        "\n"
        "*Elle tapote la place libre sur le canapé.\n"
        "« Assieds-toi. Je vais essayer de terminer le morceau. Mais tu as intérêt à être indulgent. »",
        "*Lyra stays still for a moment.\n"
        "“You know, you say rather unsettling things sometimes.”\n"
        "*She smiles, but her gaze stays serious.\n"
        "“I think it’s the first time in a long while that I can be with someone without wondering what they "
        "expect from me.”\n"
        "\n"
        "*She pats the empty spot on the couch.\n"
        "“Sit down. I’ll try to finish the piece. But you’d better be forgiving.”"),
    "story_vn4_r4": (
        "*Lyra te fixe, bouche entrouverte. Puis elle éclate de rire.\n"
        "« Pardon ? Tu viens vraiment de dire ça à Lyra Voss ? »\n"
        "*Elle secoue la tête, amusée.\n"
        "« Je pourrais te faire virer de la station pour moins que ça. »\n"
        "\n"
        "*Elle recommence à jouer quelques accords.\n"
        "« Très bien, monsieur le critique. Puisque tu es si exigeant, tu vas devoir écouter jusqu’au bout. »\n"
        "*Son rire s’estompe. Pour la première fois, elle joue sans se préoccuper de son apparence ou de la "
        "réaction qu’elle provoque.",
        "*Lyra stares at you, mouth half open. Then she bursts out laughing.\n"
        "“Excuse me? Did you really just say that to Lyra Voss?”\n"
        "*She shakes her head, amused.\n"
        "“I could have you thrown off the station for less than that.”\n"
        "\n"
        "*She starts playing a few chords again.\n"
        "“Very well, Mr. Critic. Since you’re so demanding, you’ll have to listen to the end.”\n"
        "*Her laughter fades. For the first time, she plays without worrying about her appearance or the "
        "reaction she causes."),
    "story_vn5_t": ("Scène 5 : le départ pour Eloncity", "Scene 5: leaving for Eloncity"),
    "story_vn5_j": ("Visual novel - Scène 5 : le départ pour Eloncity", "Visual novel - Scene 5: leaving for Eloncity"),
    "story_vn5_q": (
        "*Les autorisations de transport sont enfin arrivées. Les forces humaines ont sécurisé une route "
        "suffisamment sûre pour permettre à Lyra de rejoindre Mars.\n"
        "*Dans quelques heures, elle quittera Phobos. Son équipe l’attend à Eloncity et les préparatifs du concert "
        "du Grand Arena ont repris.\n"
        "\n"
        "*Dans le terminal de transit, des caisses de matériel sont chargées à bord d’un transport. Des techniciens "
        "vérifient les listes d’évacuation. Sur un écran, une annonce officielle confirme que le concert aura bien "
        "lieu.\n"
        "*Lyra se tient à l’écart de l’agitation. Elle porte une veste noire et un sac sur l’épaule.\n"
        "\n"
        "*Lorsqu’elle te voit, son expression change. Elle sourit, puis semble soudain ne plus savoir quoi faire de "
        "ses mains.\n"
        "« Alors… c’est le moment. »\n"
        "*Elle regarde les préparatifs.\n"
        "« Je devrais être heureuse. Je vais retrouver mon équipe, mes instruments, ma scène. Et je vais pouvoir "
        "faire ce concert. »\n"
        "\n"
        "*Elle marque une pause.\n"
        "« Pourtant, j’ai l’impression de laisser quelque chose derrière moi. »\n"
        "*Elle se tourne vers toi.\n"
        "« C’est complètement absurde. On se connaît depuis peu. On a passé quoi, quelques heures à parler ? Et "
        "pourtant… »\n"
        "\n"
        "*Elle s’interrompt, agacée contre elle-même.\n"
        "« Tu vois ? C’est ridicule. Je peux chanter devant tout le système solaire, mais je suis incapable de "
        "finir une phrase devant toi. »\n"
        "*Elle inspire profondément.\n"
        "« Alors je vais te poser une question, et cette fois, je vais essayer de ne pas me défiler. »\n"
        "\n"
        "« Quand je serai sur Mars, quand tout ça sera un peu moins compliqué… est-ce que tu aimerais qu’on se "
        "revoie ? Pas parce que tu m’as sauvée. Pas parce que je suis Lyra Voss. Juste parce que tu en as "
        "envie. »",
        "*The transport permits have finally arrived. The human forces have secured a route safe enough to let "
        "Lyra travel to Mars.\n"
        "*In a few hours she will leave Phobos. Her team is waiting for her in Eloncity and the preparations for "
        "the concert at the Grand Arena have resumed.\n"
        "\n"
        "*In the transit terminal, crates of equipment are being loaded aboard a transport. Technicians check the "
        "evacuation lists. On a screen, an official announcement confirms that the concert will indeed take "
        "place.\n"
        "*Lyra stands apart from the bustle. She wears a black jacket and a bag on her shoulder.\n"
        "\n"
        "*When she sees you, her expression changes. She smiles, then suddenly seems not to know what to do with "
        "her hands.\n"
        "“So… this is it.”\n"
        "*She looks at the preparations.\n"
        "“I should be happy. I’m going back to my team, my instruments, my stage. And I’ll get to do this "
        "concert.”\n"
        "\n"
        "*She pauses.\n"
        "“And yet I feel like I’m leaving something behind.”\n"
        "*She turns to you.\n"
        "“It’s completely absurd. We’ve only known each other a short while. We spent what, a few hours "
        "talking? And yet…”\n"
        "\n"
        "*She stops, annoyed with herself.\n"
        "“See? It’s ridiculous. I can sing in front of the whole solar system, but I can’t finish a sentence in "
        "front of you.”\n"
        "*She takes a deep breath.\n"
        "“So I’m going to ask you a question, and this time I’ll try not to dodge it.”\n"
        "\n"
        "“When I’m on Mars, when all this is a little less complicated… would you like us to see each other "
        "again? Not because you saved me. Not because I’m Lyra Voss. Just because you want to.”"),
    "story_vn5_a1": (
        "« Je crois que nous devrions en rester là. Tu as ta vie, j’ai la mienne. »",
        "“I think we should leave it at that. You have your life, I have mine.”"),
    "story_vn5_a2": (
        "« Oui. J’aimerais bien qu’on garde contact. Tu me raconteras comment s’est passé ton concert. »",
        "“Yes. I’d like us to keep in touch. You can tell me how your concert went.”"),
    "story_vn5_a3": (
        "« Oui. J’aimerais apprendre à te connaître, loin de la guerre et de tout ce qui vient avec ton nom. »",
        "“Yes. I’d like to get to know you, far from the war and everything that comes with your name.”"),
    "story_vn5_a4": (
        "« Oui. Et je ne veux pas seulement te revoir. J’ai commencé à ressentir quelque chose pour toi. Je ne "
        "sais pas encore où ça nous mènera, mais j’aimerais essayer. »",
        "“Yes. And I don’t just want to see you again. I’ve started to feel something for you. I don’t know yet "
        "where it will lead us, but I’d like to try.”"),
    "story_vn5_r1": (
        "*Lyra encaisse la réponse sans protester.\n"
        "« Oui. Bien sûr. Je ne sais pas vraiment à quoi je m’attendais. »\n"
        "*Elle tente un sourire.\n"
        "« Merci, en tout cas. Pour ce que tu as fait à proximité de Phobos. Je ne l’oublierai pas. »\n"
        "\n"
        "*Elle te serre brièvement dans ses bras, puis recule.\n"
        "« Prends soin de toi. La guerre n’est pas terminée. »",
        "*Lyra takes the answer without protest.\n"
        "“Yes. Of course. I don’t really know what I was expecting.”\n"
        "*She tries a smile.\n"
        "“Thank you, anyway. For what you did near Phobos. I won’t forget it.”\n"
        "\n"
        "*She hugs you briefly, then steps back.\n"
        "“Take care of yourself. The war isn’t over.”"),
    "story_vn5_r2": (
        "*Lyra sourit, visiblement rassurée.\n"
        "« Marché conclu. Et si tu es disponible, je pourrai peut-être même t’obtenir une place. »\n"
        "*Elle rit.\n"
        "« Je plaisante. Enfin, pas complètement. »\n"
        "\n"
        "*Elle sort son terminal.\n"
        "« Donne-moi ton identifiant. Je t’enverrai un message quand je serai arrivée. »",
        "*Lyra smiles, visibly reassured.\n"
        "“Deal. And if you’re available, I might even be able to get you a seat.”\n"
        "*She laughs.\n"
        "“I’m joking. Well, not entirely.”\n"
        "\n"
        "*She takes out her terminal.\n"
        "“Give me your ID. I’ll send you a message when I’ve arrived.”"),
    "story_vn5_r3": (
        "*Lyra baisse les yeux, un sourire timide aux lèvres.\n"
        "« C’est drôle. Je crois que c’est exactement ce que j’espérais que tu dirais. »\n"
        "*Elle te tend son terminal pour échanger vos coordonnées.\n"
        "\n"
        "« On pourrait prendre un repas ensemble, quand je serai à Eloncity. Quelque part où personne ne me "
        "reconnaîtra, si c’est possible. »\n"
        "*Elle relève les yeux vers toi.\n"
        "« Et cette fois, je t’invite. Je refuse de laisser mon sauveur mourir de faim. »",
        "*Lyra lowers her eyes, a shy smile on her lips.\n"
        "“It’s funny. I think that’s exactly what I was hoping you’d say.”\n"
        "*She holds out her terminal so you can exchange contact details.\n"
        "\n"
        "“We could have a meal together, when I’m in Eloncity. Somewhere nobody will recognize me, if that’s "
        "possible.”\n"
        "*She looks up at you again.\n"
        "“And this time, I’m paying. I refuse to let my savior starve.”"),
    "story_vn5_r4": (
        "*Lyra te regarde sans répondre. Son assurance habituelle semble l’avoir complètement quittée.\n"
        "« Tu n’as pas idée du nombre de fois où j’ai imaginé cette conversation. »\n"
        "*Elle rit nerveusement.\n"
        "\n"
        "« C’est absurde. J’ai reçu des lettres d’amour de gens que je ne rencontrerai jamais. Des milliers de "
        "personnes ont crié mon nom. Et il a fallu qu’un type me sauve la vie pour que je découvre que je ne sais "
        "absolument pas comment répondre à quelqu’un qui me plaît. »\n"
        "\n"
        "*Elle s’approche et prend ta main.\n"
        "« Moi aussi, j’ai envie d’essayer. Ça me fait peur, un peu. Je ne sais pas comment on fait, ce genre de "
        "choses. Je ne sais même pas si je serai très douée. »\n"
        "\n"
        "*Elle sourit.\n"
        "« Mais j’ai envie de le découvrir avec toi. »\n"
        "*Une annonce retentit : les passagers sont invités à rejoindre le transport.\n"
        "\n"
        "*Lyra serre doucement ta main avant de la relâcher.\n"
        "« Je dois y aller. J’ai un concert à donner à toute une planète. »\n"
        "*Elle recule de quelques pas, puis se retourne une dernière fois.\n"
        "« Mais après Eloncity… je voudrais qu’on se revoie. Et cette fois, j’aimerais que ce soit pour "
        "nous. »",
        "*Lyra looks at you without answering. Her usual confidence seems to have left her completely.\n"
        "“You have no idea how many times I’ve imagined this conversation.”\n"
        "*She laughs nervously.\n"
        "\n"
        "“It’s absurd. I’ve received love letters from people I’ll never meet. Thousands of people have shouted "
        "my name. And it took some guy saving my life for me to discover that I have absolutely no idea how to "
        "answer someone I like.”\n"
        "\n"
        "*She steps closer and takes your hand.\n"
        "“I want to try too. It scares me, a little. I don’t know how this kind of thing works. I don’t even "
        "know if I’ll be any good at it.”\n"
        "\n"
        "*She smiles.\n"
        "“But I want to find out with you.”\n"
        "*An announcement sounds: passengers are asked to board the transport.\n"
        "\n"
        "*Lyra gently squeezes your hand before letting go.\n"
        "“I have to go. I have a concert to give to an entire planet.”\n"
        "*She steps back a few paces, then turns around one last time.\n"
        "“But after Eloncity… I’d like us to see each other again. And this time, I’d like it to be for us.”"),
    # --- the four endings (told after the reaction of the last scene, according to the total of points) ---
    "story_vn_end_t_fachery": ("FIN : FÂCHERIE", "ENDING: FALLING OUT"),
    "story_vn_end_t_distance": ("FIN : DISTANCE", "ENDING: DISTANCE"),
    "story_vn_end_t_amitie": ("FIN : AMITIÉ", "ENDING: FRIENDSHIP"),
    "story_vn_end_t_romance": ("FIN : ROMANCE", "ENDING: ROMANCE"),
    "story_vn_end_fachery": (
        "*Lyra serre la sangle de son sac. Elle te regarde un instant, avec une vraie reconnaissance, mais sans "
        "chercher à retenir quoi que ce soit.\n"
        "*Entre vous, les mots n’ont pas fait naître de véritable lien.\n"
        "\n"
        "« Tu m’as sauvée, et je ne l’oublierai jamais. Mais ça ne veut pas dire qu’on se comprend. Bonne chance "
        "pour la suite. »",
        "*Lyra tightens the strap of her bag. She looks at you for a moment, truly grateful, but makes no attempt "
        "to hold on to anything.\n"
        "*Between the two of you, the words never grew into a real bond.\n"
        "\n"
        "“You saved me, and I’ll never forget it. But that doesn’t mean we understand each other. Good luck with "
        "whatever comes next.”"),
    "story_vn_end_distance": (
        "*Lyra garde de vous deux un souvenir chaleureux. Vous échangez vos coordonnées, sans vous faire de "
        "promesse.\n"
        "*Elle a son concert à préparer ; toi, tes missions.\n"
        "\n"
        "« Envoie-moi des nouvelles, de temps en temps. Et si tu passes par Eloncity, tu sais où me trouver. »",
        "*Lyra keeps a warm memory of the two of you. You exchange contact details, with no promises made.\n"
        "*She has a concert to prepare; you have your missions.\n"
        "\n"
        "“Send me news, now and then. And if you pass through Eloncity, you know where to find me.”"),
    "story_vn_end_amitie": (
        "*Pour une fois, Lyra part en ayant simplement été elle-même. Une amitié sincère, rare dans sa vie de "
        "célébrité.\n"
        "\n"
        "« Je crois que je peux te faire confiance. Et ça, pour moi, c’est plus rare que tu ne l’imagines. Alors "
        "ne disparais pas complètement, d’accord ? »",
        "*For once, Lyra leaves having simply been herself. A sincere friendship, rare in her life as a "
        "celebrity.\n"
        "\n"
        "“I think I can trust you. And for me, that’s rarer than you can imagine. So don’t disappear completely, "
        "all right?”"),
    "story_vn_end_romance": (
        "*Lyra reconnaît que ses sentiments dépassent la simple gratitude. Elle part pour Eloncity avec l’espoir "
        "de retrouver {name} après son concert.\n"
        "\n"
        "« Je vais monter sur cette scène, regarder des milliers de personnes et chanter comme je ne l’ai jamais "
        "fait. Mais je crois que, cette fois, il y aura quelqu’un dans le public que j’aurai vraiment envie de "
        "retrouver après le spectacle. »",
        "*Lyra admits that her feelings go beyond simple gratitude. She leaves for Eloncity hoping to find {name} "
        "again after her concert.\n"
        "\n"
        "“I’m going to step onto that stage, look out at thousands of people and sing like I never have before. "
        "But I think this time, there will be someone in the audience I truly want to find again after the "
        "show.”"),
    "story_vn_end_gift": (
        "Lyra fait un don de {n} crédits à la station Phobos sur sa fortune personnelle.",
        "Lyra donates {n} credits to Phobos Station from her personal fortune."),
    "story_vn_end_sale": (
        "Lyra mobilise les foules pour soutenir la station Phobos : tous les prix de l’atelier, présents et futurs, "
        "baissent de {pct} %.",
        "Lyra rallies the crowds to support Phobos Station: every price at the workshop, now and in the future, "
        "drops by {pct}%."),
}

for _k, (_fr, _en) in list(_ACT3_TEXTS.items()) + list(_VIP_TEXTS.items()) + list(_BELT_TEXTS.items()) + list(_VN_TEXTS.items()):
    T[_k] = {_code: _en for _code in LANG_CODES}          # the English text until the French one is validated
    T[_k]["fr"] = _fr


def _build_adv_feats():
    for key, mission in _ACH_ADV_MISSIONS.items():
        T[key] = {c: _ACH_ADV_WIN[i].format(m=T[mission].get(c) or T[mission]["en"]) for i, c in enumerate(LANG_CODES)}


def _load_lang_files():
    """The other languages of the texts written above in French and English only (the Adventure, its scenes, the
    descriptions of the arcade game screen and of EXTRAS): one file per language, assets/lang/<code>.json, {key: text}
    (en.json holds the English of the scenes). A key a file does not have keeps the English text."""
    import json
    import os
    try:
        from settings import asset_path
    except Exception:
        return
    for code in LANG_CODES:
        path = asset_path("lang", code + ".json")
        if not os.path.isfile(path):
            continue
        try:
            with open(path, encoding="utf-8") as fh:
                data = json.load(fh)
        except (OSError, ValueError):
            try:
                from errlog import log_exc
                log_exc("i18n._load_lang_files")
            except Exception:
                pass
            continue
        if not isinstance(data, dict):
            continue
        for key, text in data.items():
            if key in T and isinstance(text, str) and text:
                T[key][code] = text


_load_lang_files()
_build_adv_feats()

# SpaceWar: English fallback for languages without a dedicated text.
_GUARDIAN_TEXTS = {
    # SpaceWar (src/spacewar.py)
    "story_spacewar_hud": ("NIVEAU {n}/{m}   TORPILLES {t}", "LEVEL {n}/{m}   TORPEDOES {t}"),
    "story_spacewar_level": ("NIVEAU {n} / {m}", "LEVEL {n} / {m}"),
    "story_spacewar_boss": ("DÉTRUISEZ LA SOUCOUPE", "DESTROY THE SAUCER"),
    "story_spacewar_next": ("NIVEAU TERMINÉ", "LEVEL CLEAR"),
    "story_spacewar_empty": ("PLUS DE TORPILLES", "OUT OF TORPEDOES"),
    "story_spacewar_hint": (
        "Ouverture CBS : de profil à la planète, pousse un instant pour entrer en orbite.",
        "CBS opening: sideways to the planet, thrust briefly to enter orbit."),
}
for _key, (_fr, _en) in _GUARDIAN_TEXTS.items():
    T[_key] = {code: _fr if code == "fr" else _en for code in LANG_CODES}

# Act IV - No Mercy Left: the open ending of the Adventure (French and English, the other languages show the English
# text). {name} is the pilot's name.
_ACT4_TEXTS = {
    "story_ch4": ("ACTE 4 — NO MERCY LEFT", "ACT 4 — NO MERCY LEFT"),
    "story_m_act4": ("Alcyone - Le Grand Saut", "Alcyone - The Great Leap"),
    "story_m_act4_b": ("Le vaisseau est prêt. Cap sur les Pléiades : la fin ouverte de l'Aventure.",
                       "The ship is ready. Course for the Pleiades: the open ending of the Adventure."),
    "story_log_act4": ("Le Grand Saut : la route d'Alcyone est ouverte. Toutes les missions peuvent être rejouées.",
                       "The Great Leap: the road to Alcyone is open. Every mission can be flown again."),
    "story_scene_act4_t": ("Acte IV - No Mercy Left : Alcyone, le Grand Saut",
                           "Act IV - No Mercy Left: Alcyone, the Great Leap"),
    "story_film_theend_t": ("Fin", "The End"),
    "story_film_press": ("Appuie sur une touche ou un bouton", "Press any key or button"),
    "story_cheat_fine": ("Code FINE : la fin de l'Aventure. Plus aucune sauvegarde.",
                         "Code FINE: the ending of the Adventure. Nothing is saved any more."),
    "story_scene_act4": (
        "Le nid de Triton s’est effondré dans un silence de glace. Quand la poussière d’azote est retombée, les équipes "
        "de récupération ont trouvé dans les ruines ce que personne n’espérait plus : leurs archives. Des semaines de "
        "déchiffrage plus tard, une carte du ciel est apparue sur les écrans du Commandement. Elle ne désignait qu’un "
        "seul point, Alcyone, l’étoile la plus brillante des Pléiades, à 440 années-lumière de la Terre. C’est de là "
        "que les Avioïdes étaient venus.\n\n"
        "Pendant toute la guerre, nous avions ramassé leurs épaves, démonté leurs réacteurs, disséqué les corps "
        "hybrides de leurs Gardiens. Pièce après pièce, leur technologie était devenue la nôtre. Dans un hangar "
        "spatial en orbite de la Terre, un énorme vaisseau porte-aéronefs qu’aucun humain n’aurait su concevoir seul "
        "prenait forme. Le jour où ses moteurs ont plié l’espace pour la première fois, il n’y a eu ni applaudissements "
        "ni discours. Seulement un long silence, puis une décision.\n\n"
        "Nous n’attendrions pas qu’ils reviennent. Nous irions à eux.\n\n"
        "Les pilotes survivants ont été réunis une dernière fois. Ils savaient tous qu’il n’y aurait pas de retour "
        "garanti, ni de renfort, ni de seconde chance. Ils pensaient aux villes brûlées, aux cendres de nos bases, aux "
        "camarades disparus. Les Avioïdes n’avaient jamais montré la moindre pitié, et ils n’en trouveraient aucune au "
        "bout du voyage.\n\n"
        "{name} est monté à bord le premier. Derrière la verrière, la Terre n’était plus qu’un point bleu. Devant, les "
        "Pléiades scintillaient, froides et lointaines, comme si elles attendaient.\n\n"
        "Le saut a commencé…",
        "The nest on Triton collapsed in a silence of ice. When the nitrogen dust settled, the recovery teams found in "
        "the ruins what nobody had hoped for any more: their archives. Weeks of decoding later, a map of the sky "
        "appeared on the screens of Command. It pointed to a single spot, Alcyone, the brightest star of the Pleiades, "
        "440 light-years from Earth. That is where the Avioids had come from.\n\n"
        "All through the war we had picked up their wrecks, taken apart their reactors, dissected the hybrid bodies of "
        "their Guardians. Piece by piece, their technology had become ours. In a space hangar in orbit around the "
        "Earth, a huge aircraft carrier that no human could have designed alone was taking shape. The day its engines "
        "folded space for the first time, there were no cheers and no speeches. Only a long silence, then a "
        "decision.\n\n"
        "We would not wait for them to come back. We would go to them.\n\n"
        "The surviving pilots were gathered one last time. They all knew there would be no guaranteed return, no "
        "reinforcements, no second chance. They thought of the burnt cities, the ashes of our bases, the missing "
        "comrades. The Avioids had never shown the slightest mercy, and they would find none at the end of the "
        "journey.\n\n"
        "{name} was the first to board. Behind the canopy, the Earth was no more than a blue dot. Ahead, the Pleiades "
        "glittered, cold and distant, as if they were waiting.\n\n"
        "The jump has begun…"),
}
for _key, (_fr, _en) in _ACT4_TEXTS.items():
    T[_key] = {code: _fr if code == "fr" else _en for code in LANG_CODES}

# EDF - Opération Sentinelles silencieuses I-IV (the SpaceWar missions of the Adventure; French and English, the other
# languages show the English text). {name} is the pilot's name.
_SENT_TEXTS = {
    "story_m_sent_hud": ("Sentinelle", "Sentinel"),
    "story_m_sent1": ("EDF - Sentinelles silencieuses I : Jupiter", "EDF - Silent Sentinels I: Jupiter"),
    "story_m_sent1_b": (
        "Placer un satellite espion furtif en orbite autour de Jupiter. Plasma inutile : 20 torpilles à antimatière, 1 vie, 2 niveaux.",
        "Place a stealth spy satellite in orbit around Jupiter. Plasma is useless: 20 antimatter torpedoes, 1 life, 2 levels."),
    "story_m_sent2": ("EDF - Sentinelles silencieuses II : Saturne", "EDF - Silent Sentinels II: Saturn"),
    "story_m_sent2_b": (
        "Deuxième sentinelle, en orbite de Saturne. Ses anneaux sont inoffensifs. 20 torpilles à antimatière, 1 vie, 3 niveaux.",
        "Second sentinel, in orbit of Saturn. Its rings are harmless. 20 antimatter torpedoes, 1 life, 3 levels."),
    "story_m_sent3": ("EDF - Sentinelles silencieuses III : Uranus", "EDF - Silent Sentinels III: Uranus"),
    "story_m_sent3_b": (
        "Troisième sentinelle, autour d'Uranus : un signal inconnu est à localiser. 20 torpilles à antimatière, 1 vie, 3 niveaux.",
        "Third sentinel, around Uranus: an unknown signal must be located. 20 antimatter torpedoes, 1 life, 3 levels."),
    "story_m_sent4": ("EDF - Sentinelles silencieuses IV : Neptune", "EDF - Silent Sentinels IV: Neptune"),
    "story_m_sent4_b": (
        "La dernière sentinelle, au bout du système. Réussir cette mission débloque le missile antimatière. 20 torpilles, 1 vie, 3 niveaux.",
        "The last sentinel, at the edge of the system. Winning it unlocks the antimatter missile. 20 torpedoes, 1 life, 3 levels."),
    "story_scene_sent1_t": ("Sentinelles silencieuses I : Jupiter", "Silent Sentinels I: Jupiter"),
    "story_scene_sent1": (
        "Commandement EDF, transmission prioritaire depuis la Terre.\n\n"
        "Les Avioïdes ne viennent pas de nulle part. Pour savoir d’où ils surgissent, il nous faut des yeux là où "
        "plus aucune construction humaine n’a survécu à la guerre. Ta mission consiste à placer un satellite espion furtif "
        "en orbite autour de Jupiter.\n\n"
        "Un problème nous attend là-bas. Le champ magnétique des géantes gazeuses est bien trop puissant pour nos armes. À "
        "cette distance, la force de Lorentz dévie les ions de nos canons à plasma et brise la cohérence des tirs : ils se "
        "dispersent avant d’atteindre leur cible. Tes canons ne serviront à rien.\n\n"
        "Ton vaisseau a donc été modifié pour embarquer 20 torpilles à antimatière. Elles ne portent aucune charge "
        "électrique et le champ ne peut pas les dévier. Chacune compte : une fois le stock vidé, tu n’auras plus rien pour "
        "te défendre.\n\n"
        "Méfie-toi aussi de l’extraordinaire puissance de la gravité des géantes gazeuses, qui attire ton vaisseau sans "
        "relâche, et des nombreux astéroïdes de passage. Les Avioïdes sont déjà sur place, et eux savent voler dans ce chaos.\n\n"
        "Dépose le satellite, survis, et rentre.\n"
        "Bonne chance, {name}.",
        "EDF Command, priority transmission from Earth.\n\n"
        "The Avioids do not come from nowhere. To learn where they emerge from, we need eyes where no human construction "
        "has survived the war. Your mission is to place a stealth spy satellite in orbit around Jupiter.\n\n"
        "A problem awaits you there. The magnetic field of the gas giants is far too strong for our weapons. At that "
        "distance the Lorentz force deflects the ions of our plasma cannons and breaks the coherence of the shots: they "
        "scatter before reaching their target. Your cannons will be useless.\n\n"
        "Your ship has therefore been modified to carry 20 antimatter torpedoes. They carry no electric charge and the "
        "field cannot deflect them. Every one counts: once the stock is empty, you will have nothing left to defend "
        "yourself.\n\n"
        "Beware also of the extraordinary gravity of the gas giants, which pulls your ship relentlessly, and of the "
        "many asteroids passing by. The Avioids are already there, and they know how to fly in this chaos.\n\n"
        "Drop the satellite, survive, and come home.\n"
        "Good luck, {name}."),
    "story_scene_sent2_t": ("Sentinelles silencieuses II : Saturne", "Silent Sentinels II: Saturn"),
    "story_scene_sent2": (
        "Commandement EDF, transmission prioritaire depuis la Terre.\n\n"
        "Le satellite de Jupiter fonctionne. Ses premières images confirment ce que nous craignions : les Avioïdes vont et "
        "viennent plus loin, vers l’extérieur du système. Ta prochaine cible est Saturne.\n\n"
        "Le champ magnétique y est plus faible que celui de Jupiter, mais il suffit encore à disperser nos tirs de plasma. "
        "Tes canons resteront muets. Tu repars avec tes 20 torpilles à antimatière, pas une de plus.\n\n"
        "Saturne a ses propres pièges. Sa gravité est moins forte que celle de Jupiter, mais elle reste implacable. Ses "
        "anneaux sont spectaculaires mais inoffensifs, alors ne te laisse pas distraire par eux. Les astéroïdes, eux, ne "
        "pardonnent pas. Nos capteurs signalent aussi des Avioïdes plus nombreux et mieux organisés.\n\n"
        "Dépose le satellite, survis, et rentre.\n"
        "Bonne chance, {name}.",
        "EDF Command, priority transmission from Earth.\n\n"
        "The Jupiter satellite works. Its first images confirm what we feared: the Avioids come and go farther out, "
        "toward the edge of the system. Your next target is Saturn.\n\n"
        "The magnetic field there is weaker than Jupiter’s, but it is still enough to scatter our plasma shots. Your "
        "cannons will stay silent. You leave with your 20 antimatter torpedoes, not one more.\n\n"
        "Saturn has its own traps. Its gravity is weaker than Jupiter’s, but it remains relentless. Its rings are "
        "spectacular but harmless, so do not let them distract you. The asteroids, on the other hand, do not forgive. "
        "Our sensors also report more numerous and better organised Avioids.\n\n"
        "Drop the satellite, survive, and come home.\n"
        "Good luck, {name}."),
    "story_scene_sent3_t": ("Sentinelles silencieuses III : Uranus", "Silent Sentinels III: Uranus"),
    "story_scene_sent3": (
        "Commandement EDF, transmission prioritaire depuis la Terre.\n\n"
        "Les deux premières sentinelles écoutent. Elles ont capté un signal inconnu qui provient des confins du système. "
        "Pour le localiser, il nous faut un troisième point d’écoute, en orbite autour d’Uranus.\n\n"
        "Uranus est une planète couchée sur le côté, et son champ magnétique est penché et décentré, comme s’il était "
        "tordu. Nos ingénieurs le jugent encore plus imprévisible que celui de Jupiter. N’espère rien de tes canons à "
        "plasma. Tes 20 torpilles à antimatière restent ta seule défense.\n\n"
        "Le trajet est long et ta radio mettra des heures à nous parvenir. Personne ne pourra t’aider en temps réel. Les "
        "Avioïdes semblent défendre ce secteur avec acharnement.\n\n"
        "Dépose le satellite, survis, et rentre.\n"
        "Bonne chance, {name}.",
        "EDF Command, priority transmission from Earth.\n\n"
        "The first two sentinels are listening. They have picked up an unknown signal coming from the edge of the system. "
        "To locate it, we need a third listening point, in orbit around Uranus.\n\n"
        "Uranus is a planet lying on its side, and its magnetic field is tilted and off-centre, as if it were twisted. "
        "Our engineers consider it even more unpredictable than Jupiter’s. Expect nothing from your plasma cannons. Your "
        "20 antimatter torpedoes remain your only defence.\n\n"
        "The trip is long and your radio will take hours to reach us. Nobody will be able to help you in real time. The "
        "Avioids seem to defend this sector fiercely.\n\n"
        "Drop the satellite, survive, and come home.\n"
        "Good luck, {name}."),
    "story_scene_sent4_t": ("Sentinelles silencieuses IV : Neptune", "Silent Sentinels IV: Neptune"),
    "story_scene_sent4": (
        "Commandement EDF, transmission prioritaire depuis la Terre.\n\n"
        "Le signal est triangulé : il vient de Neptune. C’est le dernier monde du système, et peut-être le cœur de tout. "
        "La dernière sentinelle doit y être placée coûte que coûte. Avec elle, plus aucun mouvement des Avioïdes autour "
        "de Neptune ne nous échappera.\n\n"
        "Là-bas, le champ magnétique est aussi chaotique que celui d’Uranus, et les vents sont les plus violents du "
        "système solaire. Le plasma y est inutile. Une fois encore, tu n’emportes que 20 torpilles à antimatière.\n\n"
        "Tu seras plus loin de la Terre que n’importe quel humain avant toi depuis la guerre. Nous ne savons pas ce qui "
        "t’attend, mais tout indique que l’ennemi y est plus nombreux que jamais. Il ne te laissera pas approcher sans "
        "combattre.\n\n"
        "Dépose le satellite. Survis. Et rentre, nous comptons tous sur toi.\n"
        "Bonne chance, {name}.",
        "EDF Command, priority transmission from Earth.\n\n"
        "The signal is triangulated: it comes from Neptune. It is the last world of the system, and perhaps the heart of "
        "it all. The last sentinel must be placed there at all costs. With it, no movement of the Avioids around Neptune "
        "will escape us any more.\n\n"
        "There, the magnetic field is as chaotic as Uranus’s, and the winds are the most violent in the solar system. "
        "Plasma is useless. Once again, you carry only 20 antimatter torpedoes.\n\n"
        "You will be farther from Earth than any human since the war. We do not know what awaits you, but everything "
        "indicates that the enemy is more numerous there than ever. It will not let you approach without a fight.\n\n"
        "Drop the satellite. Survive. And come home, we are all counting on you.\n"
        "Good luck, {name}."),
}
for _k, (_fr, _en) in _SENT_TEXTS.items():
    T[_k] = {_code: _en for _code in LANG_CODES}
    T[_k]["fr"] = _fr


# The antimatter missile (src/antimatter.py): unlocked by Silent Sentinels IV (French and English; the other languages show
# the English text, but for the key of the missile: _MENU_LATE_TEXTS).
_MISSILE_TEXTS = {
    "act_missile": ("Missile antimatière", "Antimatter missile"),
    "kb_help_missile": (
        "Lance le missile antimatière droit devant (Aventure : achat à l'atelier ; arcade : style Aventure). Il détruit tout "
        "ce qui est près de l'impact ; s'il ne touche rien, il est perdu.",
        "Fires the antimatter missile straight ahead (Adventure: bought at the workshop; arcade: Adventure style). It "
        "destroys everything near the impact; if it hits nothing, it is lost."),
    "story_missile_unlocked": ("Missile à antimatière débloqué : achète le lance-missiles à l'atelier (touche {key} en mission).",
                               "Antimatter missile unlocked: buy the launcher in the workshop (key {key} in a mission)."),
    "story_shop_launcher": ("Lance-missiles antimatière", "Antimatter missile launcher"),
    "story_shop_coating": ("Revêtement réfléchissant", "Reflective coating"),
    "story_desc_coating": ("La pellicule dorée tirée du plumage de l'Alpha, posée sur le dôme du Shield et la forme Phenix : "
                           "le rayon d'un Gardien s'y brise. Achat définitif, pour les deux vaisseaux.",
                           "The golden film drawn from the Alpha's plumage, laid on the Shield's dome and the Phenix form: "
                           "a Guardian's beam breaks on it. Bought for good, for both ships."),
    "story_shop_missile": ("Missile antimatière", "Antimatter missile"),
    "story_item_consumable": ("CONSOMMABLE", "CONSUMABLE"),
    "story_need_launcher": ("Lance-missiles requis", "Launcher needed"),
    "story_missile_full": ("Stock plein", "Stock full"),
    "story_desc_missile_launcher": ("Permet d'emporter un missile par mission, touche missile. Achat définitif.",
                                    "Lets you carry one missile per mission, on the missile key. Bought for good."),
    "story_desc_missile_ammo": ("Un missile pour la prochaine mission. Tiré, il est consommé ; sinon il reste pour la suivante.",
                                "One missile for the next mission. Fired, it is used up; otherwise it stays for the next one."),
    "antimatter_hud": ("MISSILE  {key}", "MISSILE  {key}"),
}
for _k, (_fr, _en) in _MISSILE_TEXTS.items():
    T[_k] = {_code: _en for _code in LANG_CODES}
    T[_k]["fr"] = _fr

# The scenes of the landings and the raids (story_state.SCENES "lander_*", "raid_*"), told the first time each mission is
# launched (French and English; the other languages show the English text).
_MODULE_SCENE_TEXTS = {
    "story_scene_land1": (
        "Grok a ressorti des archives de l’EDF un projet que la guerre avait enterré : des satellites d’escorte, des "
        "gyroscopes armés qui volent à côté d’un chasseur et tirent avec lui. Un convoi en transportait les prototypes "
        "vers Mars quand les Avioïdes l’ont intercepté au-dessus de Déimos.\n\n"
        "Le cargo s’est écrasé dans la poussière de la petite lune. Au fond d’un cratère, les balayages montrent encore"
        " une caisse intacte : l’anneau gyroscopique du premier module. L’autre moitié, le cœur de tir, a disparu. Les "
        "Avioïdes l’ont emportée dans la base qu’ils ont creusée dans la roche.\n\n"
        "Déimos n’attire presque rien. Il faudra poser le vaisseau tout doucement, sans dériver, près de l’épave. Les "
        "techniciens ont chargé 90 unités de carburant. Je n’ai jamais posé un chasseur ailleurs que dans une baie… Il"
        " y a un début à tout.",
        "Grok has dug out of the EDF archives a project the war had buried: escort satellites, armed gyroscopes that "
        "fly beside a fighter and fire with it. A convoy was carrying the prototypes to Mars when the Avioids caught it"
        " above Deimos.\n\n"
        "The freighter crashed into the dust of the little moon. At the bottom of a crater, the scans still show one "
        "crate intact: the gyroscopic ring of the first module. The other half, the firing core, is gone. The Avioids "
        "took it into the base they have dug into the rock.\n\n"
        "Deimos pulls at almost nothing. I will have to set the ship down very gently, without drifting, near the "
        "wreck. The technicians have loaded 90 units of fuel. I have never landed a fighter anywhere but in a bay… "
        "There is a first time for everything."),
    "story_scene_raid1": (
        "Sous la croûte noire de Déimos, les Avioïdes ont creusé une base : une galerie de plusieurs kilomètres, "
        "hérissée de lance-missiles, qui mène à une salle fortifiée. C’est là qu’ils gardent ce qu’ils ont pris au "
        "convoi de l’EDF, et parmi leur butin, le cœur de tir du premier module d’escorte.\n\n"
        "Grok a tracé la route : entrer par les collines, traverser la caverne, abattre le commandant derrière son mur."
        " Je volerai entre le plafond et le sol, et chaque mètre de roche sera contre moi.\n\n"
        "C’est la plus petite de leurs bases, disent les relevés. Tant mieux. Il faut bien apprendre quelque part.",
        "Under the black crust of Deimos, the Avioids have dug a base: a tunnel several kilometres long, bristling with"
        " missile launchers, that leads to a fortified hall. That is where they keep what they took from the EDF "
        "convoy, and among their loot, the firing core of the first escort module.\n\n"
        "Grok has drawn the route: in through the hills, across the cavern, and shoot down the commander behind his "
        "wall. I will fly between the ceiling and the ground, and every metre of rock will be against me.\n\n"
        "It is the smallest of their bases, the scans say. Good. One has to learn somewhere."),
    "story_scene_land2": (
        "Avant la guerre, l’EDF entretenait un petit poste de maintenance sur un astéroïde de la ceinture, à quelques "
        "heures de l’atelier du vieux Wallems. Le poste est vide depuis deux ans. Mais d’après Wallems, ses ingénieurs "
        "y montaient les satellites d’escorte, et leurs plans de montage dormiraient encore dans les mémoires du "
        "poste.\n\n"
        "Avec ces plans, les techniciens de Phobos gagneraient des semaines de travail. Et moi, beaucoup de "
        "crédits.\n\n"
        "La zone d’atterrissage est étroite, coincée entre les rochers, et la faible gravité de l’astéroïde pardonne "
        "mal les gestes trop brusques. 80 unités de carburant. Je descends.",
        "Before the war, the EDF kept a small maintenance post on an asteroid of the belt, a few hours from old "
        "Wallems’s workshop. The post has stood empty for two years. But according to Wallems, its engineers used to "
        "assemble the escort satellites there, and their assembly plans should still be sleeping in the post’s memory "
        "banks.\n\n"
        "With those plans, the technicians of Phobos would save weeks of work. And I would save a lot of credits.\n\n"
        "The landing zone is narrow, wedged between the rocks, and the feeble gravity of the asteroid is unforgiving of"
        " sudden moves. 80 units of fuel. Going down."),
    "story_scene_raid2": (
        "Au cœur d’un astéroïde voisin, les Avioïdes ont installé une base. Ils y entassent les plaques de blindage "
        "arrachées aux épaves des Shields abattus, par dizaines, comme des trophées.\n\n"
        "Ce blindage appartenait à mes camarades. Les techniciens de Phobos savent le découper pour en habiller les "
        "satellites d’escorte : de quoi leur faire encaisser un tir de plus.\n\n"
        "La galerie est plus longue que celle de Déimos, et ses pics de roche montent jusqu’au plafond. Le commandant "
        "qui garde la base est plus coriace aussi. Je compte bien lui reprendre ce qu’il a volé.",
        "At the heart of a nearby asteroid, the Avioids have set up a base. They pile up in it the armour plates torn "
        "from the wrecks of the Shields they shot down, by the dozen, like trophies.\n\n"
        "That armour belonged to my comrades. The technicians of Phobos know how to cut it to clad the escort "
        "satellites: enough to let them take one more shot.\n\n"
        "The tunnel is longer than the one on Deimos, and its peaks of rock rise to the ceiling. The commander guarding"
        " the base is tougher too. I fully intend to take back what he stole."),
    "story_scene_land3": (
        "Un seul module ne suffira pas. Grok en a dessiné un second, et ses pièces ne sont pas sur Mars : le convoi de "
        "l’EDF devait les livrer à la station de recherche Europa-3, sur la glace d’Europe, la lune de Jupiter. La "
        "station a été rasée, mais son hangar de surface tient encore debout, et la caisse du second anneau "
        "gyroscopique est toujours dedans.\n\n"
        "Europe est lisse comme une patinoire, mais sa gravité est forte et ses crêtes de glace coupent la plaine.\n\n"
        "70 unités de carburant, pas une de plus. Cette fois, il faudra les compter.",
        "One module will not be enough. Grok has drawn a second one, and its parts are not on Mars: the EDF convoy was "
        "to deliver them to the research station Europa-3, on the ice of Europa, the moon of Jupiter. The station has "
        "been razed, but its surface hangar still stands, and the crate of the second gyroscopic ring is still "
        "inside.\n\n"
        "Europa is as smooth as a skating rink, but its gravity is strong and its ridges of ice cut across the "
        "plain.\n\n"
        "70 units of fuel, not one more. This time, I will have to count them."),
    "story_scene_raid3": (
        "Sous la glace d’Europe, à deux pas des ruines de la station, les Avioïdes ont creusé une base. Le cœur de tir "
        "du second module y est enfermé, avec tout ce qu’ils ont pillé dans les laboratoires.\n\n"
        "Cette base est mieux défendue que les autres. Les comètes qui tombent vers Jupiter traversent sa galerie, et "
        "pour la première fois, leurs missiles me suivront.\n\n"
        "Le second module est au bout de cette galerie. Je vais le chercher.",
        "Under the ice of Europa, a stone’s throw from the ruins of the station, the Avioids have dug a base. The "
        "firing core of the second module is locked away in it, with everything they looted from the laboratories.\n\n"
        "This base is better defended than the others. The comets falling towards Jupiter sweep through its tunnel, and"
        " for the first time, their missiles will follow me.\n\n"
        "The second module is at the end of that tunnel. I am going to get it."),
    "story_scene_land4": (
        "Sur Titan, la grande lune de Saturne, la raffinerie de méthane de l’EDF est abandonnée depuis le début de la "
        "guerre. Ses cuves sont encore pleines. Le vieux Wallems paiera une fortune pour chaque cellule d’énergie que "
        "je lui ramènerai : dans la ceinture, plus rien ne se raffine.\n\n"
        "Mais Titan est la plus lourde des cinq. Sa gravité est la plus forte, et 70 unités de carburant passent vite "
        "quand il faut freiner la chute.\n\n"
        "Il faudra se poser du premier coup.",
        "On Titan, the great moon of Saturn, the EDF methane refinery has been abandoned since the start of the war. "
        "Its tanks are still full. Old Wallems will pay a fortune for every energy cell I bring him back: nothing gets "
        "refined in the belt any more.\n\n"
        "But Titan is the heaviest of the five. Its gravity is the strongest, and 70 units of fuel go fast when the "
        "fall has to be braked.\n\n"
        "I will have to land at the first attempt."),
    "story_scene_raid4": (
        "Les Avioïdes ont creusé leur base de Titan au bout d’une longue suite de défilés étroits. C’est de là que "
        "partent les patrouilles qui harcèlent tout ce qui bouge autour de Saturne.\n\n"
        "Mars offre une prime pour sa destruction. Une grosse prime. Grok dit que le passage est serré, que les lance-"
        "missiles sont partout et que le commandant encaisse quatre tirs. Il dit aussi que je suis le seul à pouvoir "
        "passer.\n\n"
        "Je n’en demandais pas tant.",
        "The Avioids have dug their base on Titan at the end of a long string of narrow passes. From there leave the "
        "patrols that harass everything that moves around Saturn.\n\n"
        "Mars offers a bounty for its destruction. A big bounty. Grok says the passage is tight, that the missile "
        "launchers are everywhere and that the commander takes four shots. He also says I am the only one who can get "
        "through.\n\n"
        "I was not asking for that much."),
    "story_scene_land5": (
        "Triton. C’est ici que tout a commencé, le 1er juin 2169, quand la station Huygens s’est tue. Ses ruines sont "
        "toujours là, sur la glace d’azote. Sa boîte noire aussi, d’après Grok : les derniers enregistrements de la "
        "station, ce que les 91 ont vu avant la fin.\n\n"
        "Mars paiera cher pour ces données. Et moi, je veux savoir.\n\n"
        "La glace de Triton est criblée de cuvettes. 60 unités de carburant. Je me pose près de Huygens.",
        "Triton. This is where it all began, on 1 June 2169, when the Huygens station fell silent. Its ruins are still "
        "there, on the nitrogen ice. So is its black box, according to Grok: the last recordings of the station, what "
        "the 91 saw before the end.\n\n"
        "Mars will pay well for that data. And I want to know.\n\n"
        "The ice of Triton is riddled with dimples. 60 units of fuel. I am landing near Huygens."),
    "story_scene_raid5": (
        "Sous la glace de Triton, tout près du nid, les Avioïdes ont creusé leur dernière base. La plus longue, la plus"
        " rapide, la mieux défendue : collines, caverne, comètes, pics et défilés, et au bout, un mur de quatre rangs "
        "et un commandant qui ne lâche rien.\n\n"
        "Mars paiera pour sa destruction. Mais ce n’est pas pour la prime que j’y vais. C’est la dernière, et elle est "
        "à deux pas de Huygens.\n\n"
        "Pour les 91.",
        "Under the ice of Triton, right next to the nest, the Avioids have dug their last base. The longest, the "
        "fastest, the best defended: hills, cavern, comets, peaks and narrows, and at the end, a wall four bricks thick"
        " and a commander who gives nothing up.\n\n"
        "Mars will pay for its destruction. But it is not for the bounty that I am going. It is the last one, and it "
        "stands a stone’s throw from Huygens.\n\n"
        "For the 91."),
}
for _k, (_fr, _en) in _MODULE_SCENE_TEXTS.items():
    T[_k] = {_code: _en for _code in LANG_CODES}
    T[_k]["fr"] = _fr

# Options > GAMEPLAY: the Adventure style of a solo game (src/arcade_style.py). French and English; the other languages in
# _MENU_LATE_TEXTS just below.
_GAMEPLAY_TEXTS = {
    "opt_tab_gameplay": ("GAMEPLAY", "GAMEPLAY"),
    "opt_gp_style": ("Style de jeu", "Play style"),
    "gp_style_classic": ("Classique", "Classic"),
    "gp_style_adventure": ("Aventure", "Adventure"),
    "opt_gp_modules": ("Modules d'escorte", "Escort modules"),
    "opt_gp_missiles": ("Missiles antimatière", "Antimatter missiles"),
    "opt_gp_reactor": ("Réacteur 2D", "2D reactor"),
    "opt_gp_guardians": ("Gardiens", "Guardians"),
    "opt_help_gp_style": (
        "Classique : le jeu d'arcade de toujours. Aventure : une partie solo commence avec une partie de l'équipement de "
        "l'Aventure (les réglages en dessous), mais sans meilleur score. Le jeu démarre toujours en Classique ; le choix "
        "compte pour la partie suivante, pas en hot-seat ni en coop.",
        "Classic: the arcade game as it always was. Adventure: a solo game starts with some of the equipment of the "
        "Adventure (the settings below), but with no high score. The game always starts in Classic; the choice counts for "
        "the next game, not in hot-seat or coop."),
    "opt_help_gp_modules": (
        "Style Aventure : deux modules d'escorte volent à côté du vaisseau et tirent avec lui (tirs ×3). Chacun est détruit "
        "au premier tir ou au premier choc, et il ne revient pas avant la partie suivante.",
        "Adventure style: two escort modules fly beside the ship and fire with it (shots ×3). Each one is destroyed by the "
        "first shot or the first crash, and it does not come back before the next game."),
    "opt_help_gp_missiles": (
        "Style Aventure : des missiles antimatière pour toute la partie (de 1 à 20, ou aucun). Une seule touche les lance ; "
        "leur explosion détruit tout ce qui l'entoure. Le nombre restant s'affiche en haut à droite.",
        "Adventure style: antimatter missiles for the whole game (1 to 20, or none). One key launches them; their blast "
        "destroys everything around it. The number left shows at the top right."),
    "opt_help_gp_reactor": (
        "Style Aventure : le réacteur à impulsion bidimensionnelle. Le vaisseau vole aussi vers le haut et vers le bas, "
        "dans le tiers inférieur de l'écran (haut / bas du clavier, de la croix ou du stick).",
        "Adventure style: the two-dimensional impulse reactor. The ship also flies up and down, in the lower third of the "
        "screen (up / down on the keyboard, the d-pad or the stick)."),
    "opt_help_gp_guardians": (
        "Style Aventure : comme dans BONUS FINAL - Gardiens, des Gardiens viennent avec les oiseaux à chaque niveau, ceux "
        "du boss aussi : de 1 à 5, un de plus à chaque niveau, puis à partir du niveau 6 un Gardien Alpha de plus tous "
        "les cinq niveaux. Leurs lasers brûlent aussi les oiseaux.",
        "Adventure style: as in FINAL BONUS - Guardians, Guardians come with the birds on every level, the boss levels "
        "too: 1 to 5 of them, one more each level, then from level 6 one more Alpha Guardian every five levels. Their "
        "lasers burn the birds too."),
    "antimatter_hud_n": ("MISSILES ×{n}  {key}", "MISSILES ×{n}  {key}"),
}
for _k, (_fr, _en) in _GAMEPLAY_TEXTS.items():
    T[_k] = {_code: _en for _code in LANG_CODES}
    T[_k]["fr"] = _fr

# The texts of the arcade menus above that are French and English in their own blocks (Options > GAMEPLAY, the key of
# the antimatter missile, the codes typed on the high scores): the other languages.
_MENU_LATE_TEXTS = {
    "opt_gp_style": (
        "Spielstil",
        "Estilo de juego",
        "Stile di gioco",
        "Estilo de jogo",
        "Speelstijl",
        "Styl gry",
        "Oyun tarzı",
        "Spelstil",
        "Spillestil",
        "Spillestil",
        "Стиль игры",
    ),
    "gp_style_classic": (
        "Klassisch",
        "Clásico",
        "Classico",
        "Clássico",
        "Klassiek",
        "Klasyczny",
        "Klasik",
        "Klassisk",
        "Klassisk",
        "Klassisk",
        "Классика",
    ),
    "gp_style_adventure": (
        "Abenteuer",
        "Aventura",
        "Avventura",
        "Aventura",
        "Avontuur",
        "Przygoda",
        "Macera",
        "Äventyr",
        "Eventyr",
        "Eventyr",
        "Приключение",
    ),
    "opt_gp_modules": (
        "Begleitmodule",
        "Módulos de escolta",
        "Moduli di scorta",
        "Módulos de escolta",
        "Escortemodules",
        "Moduły eskorty",
        "Eskort modülleri",
        "Eskortmoduler",
        "Eskortemoduler",
        "Eskortemoduler",
        "Модули сопровождения",
    ),
    "opt_gp_missiles": (
        "Antimaterie-Raketen",
        "Misiles de antimateria",
        "Missili di antimateria",
        "Mísseis de antimatéria",
        "Antimaterieraketten",
        "Pociski antymaterii",
        "Antimadde füzeleri",
        "Antimateriamissiler",
        "Antimateriemissiler",
        "Antistofmissiler",
        "Ракеты антиматерии",
    ),
    "opt_gp_reactor": (
        "2D-Reaktor",
        "Reactor 2D",
        "Reattore 2D",
        "Reator 2D",
        "2D-reactor",
        "Reaktor 2D",
        "2D Reaktör",
        "2D-reaktor",
        "2D-reaktor",
        "2D-reaktor",
        "2D-реактор",
    ),
    "opt_gp_guardians": (
        "Wächter",
        "Guardianes",
        "Guardiani",
        "Guardiões",
        "Wachters",
        "Strażnicy",
        "Muhafızlar",
        "Väktare",
        "Voktere",
        "Vogtere",
        "Стражи",
    ),
    "opt_help_gp_guardians": (
        "Abenteuer-Stil: wie in FINAL BONUS - Guardians kommen in jedem Level Wächter mit den Vögeln, auch in den "
        "Boss-Levels: 1 bis 5, einer mehr pro Level, dann ab Level 6 alle fünf Level ein Alpha-Wächter mehr. Ihre Laser "
        "verbrennen auch die Vögel.",
        "Estilo Aventura: como en FINAL BONUS - Guardians, llegan Guardianes con los pájaros en cada nivel, también en "
        "los del jefe: de 1 a 5, uno más por nivel, y desde el nivel 6 un Guardián Alfa más cada cinco niveles. Sus "
        "láseres también queman a los pájaros.",
        "Stile Avventura: come in FINAL BONUS - Guardians, a ogni livello arrivano Guardiani con gli uccelli, anche nei "
        "livelli del boss: da 1 a 5, uno in più a ogni livello, poi dal livello 6 un Guardiano Alfa in più ogni cinque "
        "livelli. I loro laser bruciano anche gli uccelli.",
        "Estilo Aventura: como em FINAL BONUS - Guardians, chegam Guardiões com os pássaros em cada nível, também nos "
        "do chefe: de 1 a 5, mais um por nível, e a partir do nível 6 mais um Guardião Alfa a cada cinco níveis. Os "
        "seus lasers também queimam os pássaros.",
        "Avontuur-stijl: zoals in FINAL BONUS - Guardians komen er elk level Wachters mee met de vogels, ook in de "
        "baaslevels: 1 tot 5, elk level één meer, en vanaf level 6 elke vijf levels één Alfa-Wachter meer. Hun lasers "
        "verbranden ook de vogels.",
        "Styl Przygody: jak w FINAL BONUS - Guardians, na każdym poziomie z ptakami przylatują Strażnicy, także na "
        "poziomach bossa: od 1 do 5, o jednego więcej co poziom, a od poziomu 6 co pięć poziomów o jednego Strażnika "
        "Alfa więcej. Ich lasery palą też ptaki.",
        "Macera tarzı: FINAL BONUS - Guardians'taki gibi her seviyede kuşlarla birlikte Muhafızlar gelir, boss "
        "seviyelerinde de: 1 ile 5 arası, her seviyede bir fazla, 6. seviyeden itibaren her beş seviyede bir Alfa "
        "Muhafız fazla. Lazerleri kuşları da yakar.",
        "Äventyrsstil: som i FINAL BONUS - Guardians kommer Väktare med fåglarna på varje nivå, även på bossnivåerna: 1 "
        "till 5, en till för varje nivå, och från nivå 6 en Alfaväktare till var femte nivå. Deras lasrar bränner även "
        "fåglarna.",
        "Eventyr-stil: som i FINAL BONUS - Guardians kommer Voktere sammen med fuglene på hvert nivå, også på "
        "bossnivåene: 1 til 5, én til for hvert nivå, og fra nivå 6 én Alfa-vokter til hvert femte nivå. Laserne "
        "deres brenner også fuglene.",
        "Eventyr-stil: som i FINAL BONUS - Guardians kommer der Vogtere med fuglene på hvert niveau, også på "
        "bossniveauerne: 1 til 5, én mere for hvert niveau, og fra niveau 6 én Alfa-vogter mere hvert femte niveau. "
        "Deres lasere brænder også fuglene.",
        "Стиль Приключения: как в FINAL BONUS - Guardians, на каждом уровне вместе с птицами прилетают Стражи, и на "
        "уровнях босса тоже: от 1 до 5, на одного больше с каждым уровнем, а с 6-го уровня каждые пять уровней на "
        "одного Альфа-Стража больше. Их лазеры сжигают и птиц.",
    ),
    "opt_help_gp_style": (
        "Klassisch: das Arcade-Spiel wie immer. Abenteuer: Ein Solospiel beginnt mit einem Teil der Ausrüstung des "
        "Abenteuers (die Einstellungen darunter), aber ohne Highscore. Das Spiel startet immer in Klassisch; die Wahl "
        "gilt für das nächste Spiel, nicht im Hot Seat oder Koop.",
        "Clásico: el juego arcade de siempre. Aventura: una partida en solitario empieza con parte del equipo de la "
        "Aventura (los ajustes de abajo), pero sin récord. El juego siempre arranca en Clásico; la elección vale para "
        "la próxima partida, no en Hot Seat ni en Coop.",
        "Classico: il gioco arcade di sempre. Avventura: una partita in singolo inizia con parte dell'equipaggiamento "
        "dell'Avventura (le impostazioni qui sotto), ma senza classifica. Il gioco parte sempre in Classico; la "
        "scelta vale per la partita successiva, non in Hot Seat né in Coop.",
        "Clássico: o jogo arcade de sempre. Aventura: um jogo a solo começa com parte do equipamento da Aventura (as "
        "definições abaixo), mas sem recordes. O jogo começa sempre em Clássico; a escolha conta para o jogo "
        "seguinte, não em Hot Seat nem em Coop.",
        "Klassiek: het arcadespel zoals altijd. Avontuur: een solospel begint met een deel van de uitrusting uit het "
        "Avontuur (de instellingen hieronder), maar zonder highscore. Het spel start altijd in Klassiek; de keuze "
        "geldt voor het volgende spel, niet in Hot Seat of Coop.",
        "Klasyczny: gra arcade jak zawsze. Przygoda: gra solo zaczyna się z częścią wyposażenia z Przygody "
        "(ustawienia poniżej), ale bez rekordów. Gra zawsze startuje w stylu Klasycznym; wybór dotyczy następnej gry, "
        "nie w Hot Seat ani w Co-op.",
        "Klasik: her zamanki arcade oyunu. Macera: tek kişilik oyun, Macera'nın donanımının bir kısmıyla başlar "
        "(aşağıdaki ayarlar), ama yüksek skor yok. Oyun her zaman Klasik ile başlar; seçim bir sonraki oyun için "
        "geçerlidir, Hot Seat ve Co-op'ta değil.",
        "Klassisk: arkadspelet som det alltid varit. Äventyr: ett solospel börjar med en del av Äventyrets utrustning "
        "(inställningarna nedan), men utan topplista. Spelet startar alltid i Klassisk; valet gäller nästa spel, inte "
        "i Hot Seat eller Co-op.",
        "Klassisk: arkadespillet slik det alltid har vært. Eventyr: et solospill starter med noe av utstyret fra "
        "Eventyret (innstillingene under), men uten toppliste. Spillet starter alltid i Klassisk; valget gjelder "
        "neste spill, ikke i Hot Seat eller Co-op.",
        "Klassisk: arkadespillet, som det altid har været. Eventyr: et solospil starter med noget af udstyret fra "
        "Eventyret (indstillingerne nedenfor), men uden high score. Spillet starter altid i Klassisk; valget gælder "
        "det næste spil, ikke i Hot Seat eller Co-op.",
        "Классика: аркадная игра, как всегда. Приключение: одиночная игра начинается с частью снаряжения из "
        "Приключения (настройки ниже), но без рекордов. Игра всегда запускается в Классике; выбор действует на "
        "следующую игру, не в Hot Seat и не в Кооп.",
    ),
    "opt_help_gp_modules": (
        "Abenteuer-Stil: Zwei Begleitmodule fliegen neben dem Schiff und feuern mit ihm (Schüsse ×3). Jedes wird vom "
        "ersten Treffer oder beim ersten Zusammenstoß zerstört und kommt erst im nächsten Spiel zurück.",
        "Estilo Aventura: dos módulos de escolta vuelan junto a la nave y disparan con ella (disparos ×3). Cada uno "
        "se destruye con el primer disparo o el primer choque, y no vuelve hasta la próxima partida.",
        "Stile Avventura: due moduli di scorta volano accanto alla nave e sparano con lei (colpi ×3). Ognuno è "
        "distrutto dal primo colpo o dal primo urto, e non torna prima della partita successiva.",
        "Estilo Aventura: dois módulos de escolta voam ao lado da nave e disparam com ela (tiros ×3). Cada um é "
        "destruído pelo primeiro tiro ou pelo primeiro choque, e só volta no jogo seguinte.",
        "Avontuur-stijl: twee escortemodules vliegen naast het schip en vuren mee (schoten ×3). Elk wordt vernietigd "
        "door het eerste schot of de eerste botsing en komt pas in het volgende spel terug.",
        "Styl Przygody: dwa moduły eskorty lecą obok statku i strzelają razem z nim (strzały ×3). Każdy ginie od "
        "pierwszego trafienia lub pierwszego zderzenia i wraca dopiero w następnej grze.",
        "Macera tarzı: iki eskort modülü geminin yanında uçar ve onunla birlikte ateş eder (atışlar ×3). Her biri ilk "
        "atışta veya ilk çarpışmada yok olur ve bir sonraki oyuna kadar geri gelmez.",
        "Äventyrsstil: två eskortmoduler flyger bredvid skeppet och skjuter med det (skott ×3). Var och en förstörs "
        "av första skottet eller första kollisionen och kommer inte tillbaka förrän nästa spel.",
        "Eventyr-stil: to eskortemoduler flyr ved siden av skipet og skyter sammen med det (skudd ×3). Hver av dem "
        "ødelegges av det første skuddet eller det første sammenstøtet, og kommer ikke tilbake før neste spill.",
        "Eventyr-stil: to eskortemoduler flyver ved siden af skibet og skyder med det (skud ×3). Hvert af dem "
        "ødelægges af det første skud eller det første sammenstød og kommer først tilbage i næste spil.",
        "Стиль Приключения: два модуля сопровождения летят рядом с кораблём и стреляют вместе с ним (выстрелы ×3). "
        "Каждый уничтожается первым попаданием или первым столкновением и не вернётся до следующей игры.",
    ),
    "opt_help_gp_missiles": (
        "Abenteuer-Stil: Antimaterie-Raketen für das ganze Spiel (1 bis 20 oder keine). Eine Taste feuert sie ab; "
        "ihre Explosion zerstört alles ringsum. Die verbleibende Anzahl steht oben rechts.",
        "Estilo Aventura: misiles de antimateria para toda la partida (de 1 a 20, o ninguno). Una tecla los lanza; su "
        "explosión destruye todo lo que la rodea. Los que quedan se muestran arriba a la derecha.",
        "Stile Avventura: missili di antimateria per tutta la partita (da 1 a 20, o nessuno). Un tasto li lancia; la "
        "loro esplosione distrugge tutto ciò che la circonda. Il numero rimasto appare in alto a destra.",
        "Estilo Aventura: mísseis de antimatéria para todo o jogo (de 1 a 20, ou nenhum). Uma tecla dispara-os; a "
        "explosão destrói tudo à sua volta. O número restante aparece no canto superior direito.",
        "Avontuur-stijl: antimaterieraketten voor het hele spel (1 tot 20, of geen). Eén toets vuurt ze af; hun "
        "explosie vernietigt alles eromheen. Het aantal dat over is staat rechtsboven.",
        "Styl Przygody: pociski antymaterii na całą grę (od 1 do 20 albo wcale). Jeden klawisz je odpala; ich wybuch "
        "niszczy wszystko wokół. Pozostała liczba widnieje w prawym górnym rogu.",
        "Macera tarzı: tüm oyun için antimadde füzeleri (1 ile 20 arası ya da hiç). Tek bir tuş onları fırlatır; "
        "patlamaları çevresindeki her şeyi yok eder. Kalan sayı sağ üstte görünür.",
        "Äventyrsstil: antimateriamissiler för hela spelet (1 till 20, eller inga). En tangent avfyrar dem; deras "
        "explosion förstör allt runt omkring. Antalet som är kvar visas uppe till höger.",
        "Eventyr-stil: antimateriemissiler for hele spillet (1 til 20, eller ingen). Én tast avfyrer dem; "
        "eksplosjonen ødelegger alt rundt seg. Antallet som er igjen vises øverst til høyre.",
        "Eventyr-stil: antistofmissiler til hele spillet (1 til 20, eller ingen). Én tast affyrer dem; eksplosionen "
        "ødelægger alt omkring sig. Antallet tilbage vises øverst til højre.",
        "Стиль Приключения: ракеты антиматерии на всю игру (от 1 до 20 или ни одной). Их запускает одна клавиша; "
        "взрыв уничтожает всё вокруг. Оставшееся число видно справа вверху.",
    ),
    "opt_help_gp_reactor": (
        "Abenteuer-Stil: der zweidimensionale Impulsreaktor. Das Schiff fliegt auch nach oben und unten, im unteren "
        "Drittel des Bildschirms (hoch / runter auf der Tastatur, dem Steuerkreuz oder dem Stick).",
        "Estilo Aventura: el reactor de impulso bidimensional. La nave también vuela hacia arriba y hacia abajo, en "
        "el tercio inferior de la pantalla (arriba / abajo en el teclado, la cruceta o el stick).",
        "Stile Avventura: il reattore a impulso bidimensionale. La nave vola anche verso l'alto e verso il basso, nel "
        "terzo inferiore dello schermo (su / giù sulla tastiera, sulla croce o sullo stick).",
        "Estilo Aventura: o reator de impulso bidimensional. A nave também voa para cima e para baixo, no terço "
        "inferior do ecrã (cima / baixo no teclado, na cruzeta ou no stick).",
        "Avontuur-stijl: de tweedimensionale impulsreactor. Het schip vliegt ook omhoog en omlaag, in het onderste "
        "derde van het scherm (omhoog / omlaag op het toetsenbord, de D-pad of de stick).",
        "Styl Przygody: dwuwymiarowy reaktor impulsowy. Statek lata też w górę i w dół, w dolnej jednej trzeciej "
        "ekranu (góra / dół na klawiaturze, krzyżaku lub gałce).",
        "Macera tarzı: iki boyutlu itki reaktörü. Gemi ekranın alt üçte birinde yukarı ve aşağı da uçar (klavyede, "
        "yön tuşlarında veya çubukta yukarı / aşağı).",
        "Äventyrsstil: den tvådimensionella impulsreaktorn. Skeppet flyger också uppåt och nedåt, i skärmens nedre "
        "tredjedel (upp / ner på tangentbordet, styrkorset eller spaken).",
        "Eventyr-stil: den todimensjonale impulsreaktoren. Skipet flyr også opp og ned, i den nederste tredjedelen av "
        "skjermen (opp / ned på tastaturet, styrekorset eller stikken).",
        "Eventyr-stil: den todimensionelle impulsreaktor. Skibet flyver også op og ned, i den nederste tredjedel af "
        "skærmen (op / ned på tastaturet, retningskorset eller pinden).",
        "Стиль Приключения: двумерный импульсный реактор. Корабль летает ещё и вверх-вниз, в нижней трети экрана "
        "(вверх / вниз на клавиатуре, крестовине или стике).",
    ),
    "act_missile": (
        "Antimaterie-Rakete",
        "Misil de antimateria",
        "Missile di antimateria",
        "Míssil de antimatéria",
        "Antimaterieraket",
        "Pocisk antymaterii",
        "Antimadde füzesi",
        "Antimateriamissil",
        "Antimateriemissil",
        "Antistofmissil",
        "Ракета антиматерии",
    ),
    "kb_help_missile": (
        "Feuert die Antimaterie-Rakete geradeaus (Abenteuer: in der Werkstatt gekauft; Arcade: Abenteuer-Stil). Sie "
        "zerstört alles nahe dem Einschlag; trifft sie nichts, ist sie verloren.",
        "Lanza el misil de antimateria hacia delante (Aventura: se compra en el taller; arcade: estilo Aventura). "
        "Destruye todo cerca del impacto; si no toca nada, se pierde.",
        "Lancia il missile di antimateria dritto davanti (Avventura: si compra in officina; arcade: stile Avventura). "
        "Distrugge tutto vicino all'impatto; se non colpisce nulla, è perso.",
        "Dispara o míssil de antimatéria em frente (Aventura: compra-se na oficina; arcade: estilo Aventura). Destrói "
        "tudo perto do impacto; se não acertar em nada, perde-se.",
        "Vuurt de antimaterieraket recht vooruit (Avontuur: te koop in de werkplaats; arcade: Avontuur-stijl). Hij "
        "vernietigt alles bij de inslag; raakt hij niets, dan is hij verloren.",
        "Odpala pocisk antymaterii prosto przed siebie (Przygoda: kupiony w warsztacie; arcade: styl Przygody). "
        "Niszczy wszystko blisko trafienia; jeśli w nic nie trafi, przepada.",
        "Antimadde füzesini dümdüz ileri fırlatır (Macera: atölyeden alınır; arcade: Macera tarzı). Çarptığı yerin "
        "yakınındaki her şeyi yok eder; hiçbir şeye çarpmazsa kaybolur.",
        "Avfyrar antimateriamissilen rakt fram (Äventyr: köps i verkstaden; arkad: Äventyrsstil). Den förstör allt "
        "nära nedslaget; träffar den inget är den förlorad.",
        "Avfyrer antimateriemissilen rett frem (Eventyr: kjøpes i verkstedet; arkade: Eventyr-stil). Den ødelegger "
        "alt nær nedslaget; treffer den ingenting, er den tapt.",
        "Affyrer antistofmissilen lige frem (Eventyr: købes i værkstedet; arkade: Eventyr-stil). Den ødelægger alt "
        "nær nedslaget; rammer den intet, er den tabt.",
        "Запускает ракету антиматерии вперёд (Приключение: из мастерской; аркада: стиль Приключения). Уничтожает всё "
        "у места попадания; если ни во что не попадёт, она потеряна.",
    ),
    "cheat_vn_on": (
        "VISUAL NOVEL: ALLE SZENEN",
        "VISUAL NOVEL: TODAS LAS ESCENAS",
        "VISUAL NOVEL: TUTTE LE SCENE",
        "VISUAL NOVEL: TODAS AS CENAS",
        "VISUAL NOVEL: ALLE SCÈNES",
        "VISUAL NOVEL: WSZYSTKIE SCENY",
        "VISUAL NOVEL: TÜM SAHNELER",
        "VISUAL NOVEL: ALLA SCENER",
        "VISUAL NOVEL: ALLE SCENER",
        "VISUAL NOVEL: ALLE SCENER",
        "VISUAL NOVEL: ВСЕ СЦЕНЫ",
    ),
    "cheat_vn_off": (
        "VISUAL NOVEL: NORMAL",
        "VISUAL NOVEL: NORMAL",
        "VISUAL NOVEL: NORMALE",
        "VISUAL NOVEL: NORMAL",
        "VISUAL NOVEL: NORMAAL",
        "VISUAL NOVEL: NORMALNIE",
        "VISUAL NOVEL: NORMAL",
        "VISUAL NOVEL: NORMAL",
        "VISUAL NOVEL: NORMAL",
        "VISUAL NOVEL: NORMAL",
        "VISUAL NOVEL: ОБЫЧНО",
    ),
    "cheat_story": (
        "CODE {code}: AKTIV, SOBALD EIN PILOT GEÖFFNET WIRD",
        "CÓDIGO {code}: ACTIVO AL ABRIR UN PILOTO",
        "CODICE {code}: ATTIVO ALL'APERTURA DI UN PILOTA",
        "CÓDIGO {code}: ATIVO AO ABRIR UM PILOTO",
        "CODE {code}: ACTIEF ZODRA EEN PILOOT WORDT GEOPEND",
        "KOD {code}: AKTYWNY PO OTWARCIU PILOTA",
        "KOD {code}: BİR PİLOT AÇILINCA ETKİN",
        "KOD {code}: AKTIV NÄR EN PILOT ÖPPNAS",
        "KODE {code}: AKTIV NÅR EN PILOT ÅPNES",
        "KODE {code}: AKTIV, NÅR EN PILOT ÅBNES",
        "КОД {code}: ВКЛЮЧИТСЯ ПРИ ОТКРЫТИИ ПИЛОТА",
    ),
}
for _k, _texts in _MENU_LATE_TEXTS.items():
    T[_k].update(zip(("de", "es", "it", "pt", "nl", "pl", "tr", "sv", "no", "da", "ru"), _texts))

# The escort modules at the workshop (story_state.module_rows) and their pieces (French and English; the other languages show
# the English text).
_MODULE_TEXTS = {
    "story_shop_module1": ("Module d'escorte 1", "Escort module 1"),
    "story_shop_module2": ("Module d'escorte 2", "Escort module 2"),
    "story_shop_module1_rebuy": ("Module d'escorte 1 (détruit)", "Escort module 1 (destroyed)"),
    "story_shop_module2_rebuy": ("Module d'escorte 2 (détruit)", "Escort module 2 (destroyed)"),
    "story_module_parts": ("Morceaux {n}/{of}", "Pieces {n}/{of}"),
    "story_module_ready": ("EN SERVICE", "IN SERVICE"),
    "story_desc_module": (
        "Un satellite qui vole à côté du vaisseau et tire avec lui. Détruit, il est perdu : rachat à moitié prix.",
        "A satellite that flies beside the ship and fires with it. Destroyed, it is lost: bought again at half price."),
    "story_desc_module_armour": ("Blindage renforcé : 2 tirs.", "Reinforced armour: 2 shots."),
    "story_desc_module_cheap": ("Plans de montage : -40 %.", "Assembly plans: -40 %."),
    "story_part_m1_lander": ("Morceau du module d'escorte 1 récupéré !", "Piece of escort module 1 recovered!"),
    "story_part_m1_raid": ("Morceau du module d'escorte 1 récupéré !", "Piece of escort module 1 recovered!"),
    "story_part_m2_lander": ("Morceau du module d'escorte 2 récupéré !", "Piece of escort module 2 recovered!"),
    "story_part_m2_raid": ("Morceau du module d'escorte 2 récupéré !", "Piece of escort module 2 recovered!"),
    "story_part_bonus_cheap": ("Plans de montage récupérés : les modules d'escorte coûtent 40 % de moins !",
                               "Assembly plans recovered: the escort modules cost 40 % less!"),
    "story_part_bonus_armour": ("Blindage récupéré : les modules d'escorte encaissent 2 tirs !",
                                "Armour plating recovered: the escort modules take 2 shots!"),
}
for _k, (_fr, _en) in _MODULE_TEXTS.items():
    T[_k] = {_code: _en for _code in LANG_CODES}
    T[_k]["fr"] = _fr

# The Lunar Lander levels (src/lander.py, src/lander_view.py): French and English; the other languages show the English text.
_LANDER_TEXTS = {
    "story_m_lander_hud": ("Lunar Lander", "Lunar Lander"),
    "lander_pick_title_final": ("BONUS FINAL - Lunar Lander : choix du décor", "FINAL BONUS - Lunar Lander: choose the setting"),
    "lander_body_rock": ("Astéroïde", "Asteroid"),
    "lander_body_ice": ("Titan", "Titan"),
    "lander_body_europa": ("Europe", "Europa"),
    "lander_body_deimos": ("Déimos", "Deimos"),
    "lander_body_triton": ("Triton", "Triton"),
    "lander_planet_rock": ("Dans le ciel : astéroïdes", "In the sky: asteroids"),
    "lander_planet_ice": ("Dans le ciel : Saturne", "In the sky: Saturn"),
    "lander_planet_europa": ("Dans le ciel : Jupiter", "In the sky: Jupiter"),
    "lander_planet_deimos": ("Dans le ciel : Mars", "In the sky: Mars"),
    "lander_planet_triton": ("Dans le ciel : Neptune", "In the sky: Neptune"),
    "lander_info_rock": (
        "Un rocher gris et crevé de cratères, au milieu de ses semblables. Faible gravité : le vaisseau tombe doucement.",
        "A grey, cratered rock among its kind. Weak gravity: the ship falls gently."),
    "lander_info_ice": (
        "Lune de Saturne, sous une brume orange. Glace et roche brunâtre, gravité forte : 1,35 m/s².",
        "A moon of Saturn, under an orange haze. Ice and brownish rock, strong gravity: 1.35 m/s²."),
    "lander_info_europa": (
        "Lune de Jupiter. Une glace éclatante, striée de longues fractures brun-rouge. Gravité forte : 1,31 m/s².",
        "A moon of Jupiter. A dazzling ice, streaked with long red-brown fractures. Strong gravity: 1.31 m/s²."),
    "lander_info_deimos": (
        "Petite lune de Mars : un rocher sombre sous la poussière, aux cratères usés. Sa gravité est presque nulle : "
        "pilote doucement.",
        "A small moon of Mars: a dark rock under the dust, with worn craters. Its gravity is almost nothing: fly gently."),
    "lander_info_triton": (
        "Lune de Neptune. Une glace d'azote rosée au relief en peau de melon, striée de traînées sombres. Gravité moyenne : "
        "0,78 m/s².",
        "A moon of Neptune. A pinkish nitrogen ice with a cantaloupe-skin relief, streaked with dark trails. Medium "
        "gravity: 0.78 m/s²."),
    "lander_alt": ("ALTITUDE", "ALTITUDE"),
    "lander_hs": ("VIT. HORIZ.", "H. SPEED"),
    "lander_vs": ("VIT. VERT.", "V. SPEED"),
    "lander_tilt": ("INCLINAISON", "TILT"),
    "lander_fuel": ("CARBURANT", "FUEL"),
    "lander_empty": ("RÉSERVOIR VIDE", "OUT OF FUEL"),
    "lander_perfect": ("ATTERRISSAGE PARFAIT !", "PERFECT LANDING!"),
    "lander_rough": ("Atterrissage réussi, mais rude", "Landed, but hard"),
    "story_m_lander_bonus": ("BONUS FINAL - Lunar Lander", "FINAL BONUS - Lunar Lander"),
    "story_m_lander_bonus_b": (
        "Le Lunar Lander jusqu'à la dernière goutte : 90 unités au départ. Pose le vaisseau sur une zone plane d'un "
        "astéroïde, de Titan, d'Europe, de Déimos ou de Triton, puis repars avec le carburant restant (+50 pour un "
        "atterrissage parfait, +25 pour un rude), sur un sol où les grandes zones se font de plus en plus rares. La "
        "partie s'arrête sur un crash ou une panne sèche : ses points rapportent des crédits, sans pénalité. Un record "
        "par décor. Tu choisis le décor au départ. Ouverte une fois le jeu terminé.",
        "The Lunar Lander to the last drop: 90 units at the start. Set the ship down on a flat zone of an asteroid, "
        "Titan, Europa, Deimos or Triton, then fly again with the fuel left (+50 for a perfect landing, +25 for a rough "
        "one), over a ground where the big zones get rarer and rarer. The run ends with a crash or an empty tank: its "
        "points pay in credits, without a penalty. One record per setting. You choose the setting at the start. Opens "
        "once the game is finished."),
    "lander_crash": ("CRASH !", "CRASH!"),
    "lander_refuel": ("+{n} CARBURANT", "+{n} FUEL"),
    "lander_points": ("{p} points  +  carburant {b}   (zone \u00d7{z})", "{p} points  +  fuel {b}   (zone \u00d7{z})"),
}
for _k, (_fr, _en) in _LANDER_TEXTS.items():
    T[_k] = {_code: _en for _code in LANG_CODES}
    T[_k]["fr"] = _fr

# The Scramble levels (src/scramble.py, src/scramble_view.py): French and English; the other languages show the English text.
_SCRAMBLE_TEXTS = {
    "story_m_scramble_hud": ("Scramble", "Scramble"),
    "scramble_pick_title_final": ("BONUS FINAL - Scramble : choix du décor", "FINAL BONUS - Scramble: choose the setting"),
    "scramble_info_rock": ("Une caverne dans la roche grise d'un astéroïde, au milieu de ses semblables.",
                           "A cavern in the grey rock of an asteroid, among its kind."),
    "scramble_info_ice": ("Les falaises de glace et de roche brunâtre de Titan, sous la brume orange et Saturne.",
                          "The cliffs of ice and brownish rock of Titan, under the orange haze and Saturn."),
    "scramble_info_europa": ("La glace éclatante d'Europe, striée de fractures brun-rouge, sous Jupiter.",
                             "The dazzling ice of Europa, streaked with red-brown fractures, under Jupiter."),
    "scramble_info_deimos": ("La roche sombre et poussiéreuse de Déimos, aux cratères usés, sous Mars.",
                             "The dark, dusty rock of Deimos, with worn craters, under Mars."),
    "scramble_info_triton": ("La glace d'azote rosée de Triton, en peau de melon, sous Neptune.",
                             "The pinkish nitrogen ice of Triton, like a cantaloupe skin, under Neptune."),
    "scramble_sec_hills": ("COLLINES", "HILLS"),
    "scramble_sec_cavern": ("CAVERNE", "CAVERN"),
    "scramble_sec_comets": ("COMÈTES", "COMETS"),
    "scramble_sec_peaks": ("PICS", "PEAKS"),
    "scramble_sec_narrows": ("DÉFILÉS", "NARROWS"),
    "scramble_sec_approach": ("BASE", "BASE"),
    "scramble_arena": ("BASE ENNEMIE : détruis son chef !", "ENEMY BASE: destroy its master!"),
    "scramble_won": ("BASE DÉTRUITE !", "BASE DESTROYED!"),
    "scramble_wall": ("MUR {p} %", "WALL {p}%"),
    "scramble_boss_hp": ("CHEF", "MASTER"),
    "story_m_ast_bonus": ("BONUS FINAL - Asteroids", "FINAL BONUS - Asteroids"),
    "story_m_ast_bonus_hud": ("BONUS FINAL - ASTEROIDS", "FINAL BONUS - ASTEROIDS"),
    "story_m_ast_bonus_b": (
        "Asteroids à l'infini : niveau après niveau (4, 6, 8, 10 puis 11 gros astéroïdes, tous là dès le départ), un niveau "
        "se termine quand il ne reste plus aucun astéroïde, et la soucoupe tire 10 % plus vite à chaque niveau ; tous les "
        "5 niveaux, les soucoupes arrivent par deux. La partie "
        "dure jusqu'à la perte du vaisseau : ses points rapportent des crédits, sans pénalité. Ton record est gardé. "
        "Ouverte une fois le jeu terminé.",
        "Endless Asteroids: level after level (4, 6, 8, 10 then 11 big asteroids, all there from the start), a level ends "
        "when no asteroid is left, and the saucer fires 10 % faster each level; every 5 levels, the saucers come by two. "
        "The run lasts until the ship is lost: its "
        "points pay in credits, without a penalty. Your best score is kept. Opens once the game is finished."),
    "story_ast_record": ("RECORD {pts}", "BEST {pts}"),
    "story_m_gd_bonus": ("BONUS FINAL - Gardiens", "FINAL BONUS - Guardians"),
    "story_m_gd_bonus_hud": ("BONUS FINAL - GARDIENS", "FINAL BONUS - GUARDIANS"),
    "story_m_gd_bonus_b": (
        "Le jeu classique à l'infini, avec tous les oiseaux, les gargouilles et la soucoupe, et un Gardien de plus à chaque "
        "niveau (cinq au plus) ; au niveau 6 on recommence avec un gros Gardien en plus, au niveau 11 avec deux, et ainsi de "
        "suite. Tout ce que tu as à l'atelier vole avec toi. La partie dure jusqu'à la perte du vaisseau : ses points "
        "rapportent des crédits, sans pénalité. Ton record est gardé. Ouverte une fois le jeu terminé.",
        "The classic game, endless, with all the birds, the gargoyles and the saucer, and one more Guardian each level (five "
        "at most); at level 6 it starts again with one big Guardian more, at level 11 with two, and so on. Everything you "
        "have in the workshop flies with you. The run lasts until the ship is lost: its points pay in credits, without a "
        "penalty. Your best score is kept. Opens once the game is finished."),
    "story_log_clear": ("Mission terminée.", "Mission completed."),
    "story_ast_end": ("Partie terminée · +{pts} PTS", "Run over · +{pts} PTS"),
    "story_ast_new_best": ("NOUVEAU RECORD", "NEW BEST"),
    "story_m_scramble_bonus": ("BONUS FINAL - Scramble", "FINAL BONUS - Scramble"),
    "story_m_scramble_bonus_b": (
        "Le Scramble sans fin : traverse la roche jusqu'à la base ennemie et abats son commandant avioïde rouge, puis "
        "recommence avec plus d'ennemis (oiseaux, missiles, comètes), et ainsi de suite jusqu'à ta dernière vie. "
        "Les points rapportent des crédits, sans pénalité. Un seul record pour tous les décors. Les lance-missiles et le "
        "commandant avioïde rouge entrent au Bestiaire. Tu choisis le décor au départ. Ouverte une fois le jeu terminé.",
        "Endless Scramble: fly through the rock to the enemy base and shoot down its red Avioid commander, then go again with "
        "more enemies (birds, missiles, comets), and so on until your last life. The points pay in credits, without a "
        "penalty. One record for all the settings. The missile launchers and the red Avioid commander go into the Bestiary. "
        "You choose the setting at the start. Opens once the game is finished."),
    # Atterrissages (story_state.MISSIONS "lander_*"): the Lunar Lander on one setting, with its own tank
    "story_m_land1": ("Atterrissage sur Déimos", "Landing on Deimos"),
    "story_m_land1_b": (
        "Facultative. Pose le vaisseau en douceur sur une zone plane de Déimos, la petite lune de Mars. Sa gravité est faible "
        "et le réservoir contient 90 unités de carburant. L'atterrissage rapporte ses points (plus le carburant restant) en crédits ; un crash coûte ce que coûte un échec.",
        "Optional. Set the ship down gently on a flat zone of Deimos, the little moon of Mars. Its gravity is low and the tank "
        "holds 90 units of fuel. The landing pays its points (plus the fuel left) in credits; a crash costs what a failure costs."),
    "story_m_land2": ("Atterrissage sur un astéroïde", "Landing on an asteroid"),
    "story_m_land2_b": (
        "Facultative. Pose le vaisseau sur un astéroïde de la ceinture, entre ses rochers. 80 unités de carburant. "
        "L'atterrissage rapporte ses points (plus le carburant restant) en crédits ; un crash coûte ce que coûte un échec.",
        "Optional. Set the ship down on an asteroid of the belt, between its rocks. 80 units of fuel. The landing pays "
        "its points (plus the fuel left) in credits; a crash costs what a failure costs."),
    "story_m_land3": ("Atterrissage sur Europe", "Landing on Europa"),
    "story_m_land3_b": (
        "Facultative. Pose le vaisseau sur la glace d'Europe, la lune de Jupiter. 70 unités de carburant, pas une de plus. L'atterrissage rapporte ses points (plus le carburant restant) en crédits ; un crash coûte ce que coûte un échec.",
        "Optional. Set the ship down on the ice of Europa, the moon of Jupiter. 70 units of fuel, not one more. The landing pays its points (plus the fuel left) in credits; a crash costs what a failure costs."),
    "story_m_land4": ("Atterrissage sur Titan", "Landing on Titan"),
    "story_m_land4_b": (
        "Facultative. Pose le vaisseau sur Titan, la grande lune de Saturne : la gravité la plus forte des cinq "
        "décors, et 70 unités de carburant. L'atterrissage rapporte ses points (plus le carburant restant) en crédits ; un crash coûte ce que coûte un échec.",
        "Optional. Set the ship down on Titan, the great moon of Saturn: the strongest gravity of the five settings, and 70 "
        "units of fuel. The landing pays its points (plus the fuel left) in credits; a crash costs what a failure costs."),
    "story_m_land5": ("Atterrissage sur Triton", "Landing on Triton"),
    "story_m_land5_b": (
        "Facultative. Pose le vaisseau sur la glace de Triton, la lune de Neptune, au bout du système solaire. 60 unités "
        "de carburant. L'atterrissage rapporte ses points (plus le carburant restant) en crédits ; un crash coûte ce que coûte un échec.",
        "Optional. Set the ship down on the ice of Triton, the moon of Neptune, at the edge of the solar system. 60 units "
        "of fuel. The landing pays its points (plus the fuel left) in credits; a crash costs what a failure costs."),
    # Raid sur les bases avioïdes I-V (story_state.MISSIONS "raid_*"): the Scramble on one setting, at its level
    "story_m_raid_hud": ("Raid", "Raid"),
    "story_m_raid1": ("Raid sur les bases avioïdes I : Déimos", "Raid on the Avioid bases I: Deimos"),
    "story_m_raid1_b": (
        "Facultative. Les avioïdes ont creusé une base dans la roche de Déimos : vole entre le plafond et le sol jusqu'à elle "
        "et abats son commandant. Le premier raid, le plus doux : un défilement lent, un passage large, peu de lance-missiles. "
        "Les points rapportent des crédits ; un échec coûte ce que coûte un échec.",
        "Optional. The Avioids have dug a base into the rock of Deimos: fly between the ceiling and the ground to it and shoot "
        "down its commander. The first raid, the gentlest: a slow scroll, a wide passage, few missile launchers. The points pay "
        "in credits; a failure costs what a failure costs."),
    "story_m_raid2": ("Raid sur les bases avioïdes II : astéroïde", "Raid on the Avioid bases II: asteroid"),
    "story_m_raid2_b": (
        "Facultative. Une base avioïde au cœur d'un astéroïde de la ceinture. Plus long que Déimos, avec ses pics, et le "
        "commandant encaisse trois tirs. Les points rapportent des crédits ; un échec coûte ce que coûte un échec.",
        "Optional. An Avioid base at the heart of an asteroid of the belt. Longer than Deimos, with its peaks, and the "
        "commander takes three shots. The points pay in credits; a failure costs what a failure costs."),
    "story_m_raid3": ("Raid sur les bases avioïdes III : Europe", "Raid on the Avioid bases III: Europa"),
    "story_m_raid3_b": (
        "Facultative. Sous la glace d'Europe, une base avioïde. Les comètes s'en mêlent et les missiles commencent à te "
        "suivre. Les points rapportent des crédits ; un échec coûte ce que coûte un échec.",
        "Optional. Under the ice of Europa, an Avioid base. The comets join in and the missiles start to follow you. The "
        "points pay in credits; a failure costs what a failure costs."),
    "story_m_raid4": ("Raid sur les bases avioïdes IV : Titan", "Raid on the Avioid bases IV: Titan"),
    "story_m_raid4_b": (
        "Facultative. La base avioïde de Titan, au bout des défilés. Presque le Scramble complet : rapide, serré, bien "
        "défendu. Les points rapportent des crédits ; un échec coûte ce que coûte un échec.",
        "Optional. The Avioid base of Titan, at the end of the narrows. Nearly the full Scramble: fast, tight, well "
        "defended. The points pay in credits; a failure costs what a failure costs."),
    "story_m_raid5": ("Raid sur les bases avioïdes V : Triton", "Raid on the Avioid bases V: Triton"),
    "story_m_raid5_b": (
        "Facultative. La dernière base avioïde, dans la glace de Triton : le Scramble complet, sans rien retenir. Les points "
        "rapportent des crédits ; un échec coûte ce que coûte un échec.",
        "Optional. The last Avioid base, in the ice of Triton: the full Scramble, holding nothing back. The points pay in "
        "credits; a failure costs what a failure costs."),
    "story_b_station": ("LANCE-MISSILE", "MISSILE LAUNCHER"),
    "story_b_station_t": (
        "Un lanceur blindé, posé sur la roche ou accroché au plafond. Ses missiles partent tout droit, calés pour "
        "croiser ta route. Celui dressé sur son rail est son point faible.",
        "An armoured launcher, on the rock or hanging from the ceiling. Its missiles fly straight on, timed to cross "
        "your course. The one standing on its rail is its weak point."),
    "story_b_redboss": ("COMMANDANT AVIOÏDE ROUGE", "RED AVIOID COMMANDER"),
    "story_b_redboss_t": (
        "Un parent rouge du commandant avioïde, terré derrière le mur de sa base. Perce le mur brique par brique, puis "
        "touche-le trois fois.",
        "A red kin of the Avioid commander, hidden behind the wall of its base. Cut the wall down brick by brick, then "
        "hit it three times."),
    # --- the Guardians series (I-III) and Bestiary VI
    "story_m_gd1": ("Gardiens I : le premier feu", "Guardians I: the first fire"),
    "story_m_gd1_b": ("Bleus et Kakis, niveaux 16 et 17, avec un Gardien, puis trois. Leur laser traverse le dôme et "
                      "brûle les oiseaux. Une seule fois.",
                      "Blues and Khakis, levels 16 and 17, with one Guardian, then three. Their laser goes through the "
                      "dome and burns the birds. Once only."),
    "story_log_gd1": ("Gardiens I — les Gardiens brûlent leurs propres oiseaux.",
                      "Guardians I — the Guardians burn their own birds."),
    "story_m_gd2": ("Gardiens II : le mur de lasers", "Guardians II: the wall of lasers"),
    "story_m_gd2_b": ("Niveaux 21 et 22 : peu d'oiseaux, mais trois, puis cinq Gardiens qui chargent et tirent ensemble. "
                      "Passe entre les rayons. Une seule fois.",
                      "Levels 21 and 22: few birds, but three, then five Guardians that charge and fire together. Slip "
                      "between the beams. Once only."),
    "story_log_gd2": ("Gardiens II — le mur de lasers est tombé.", "Guardians II — the wall of lasers is down."),
    "story_m_gd3": ("Gardiens III : le Gardien Alpha", "Guardians III: the Alpha Guardian"),
    "story_m_gd3_b": ("Niveaux 23 et 24 : le Gardien Alpha, plus grand, six points de vie et un double laser, mène quatre "
                      "Gardiens. Son plumage donnera le revêtement réfléchissant. Une seule fois.",
                      "Levels 23 and 24: the Alpha Guardian, bigger, six hit points and a double laser, leads four "
                      "Guardians. Its plumage will give the reflective coating. Once only."),
    "story_log_gd3": ("Gardiens III — le Gardien Alpha est abattu.", "Guardians III — the Alpha Guardian is down."),
    "story_m_bestgd": ("Bestiaire VI : les Gardiens", "Bestiary VI: the Guardians"),
    "story_m_bestgd_b": ("Des Kakis et deux Gardiens, un de plus à chaque victoire (cinq au plus). Rejouable, un niveau de "
                         "plus à chaque victoire.",
                         "Khakis and two Guardians, one more after each win (five at most). Replayable, one level harder "
                         "after each win."),
    "story_log_bestgd": ("Bestiaire — les Gardiens sont traqués.", "Bestiary — the Guardians are hunted."),
    # the scenes of the series (told before the first flight; the coating: after the first victory of Gardiens III)
    "story_scene_gd1": (
        "De l’autre côté de la ceinture, là d’où vient le signal du Phenix, les relevés montrent quelque chose que je "
        "n’avais jamais vu. Des oiseaux de feu. Plus grands que les gargouilles, cuirassés de plaques noires, avec des "
        "ailes rouges qui rougeoient comme des braises. Ils ne plongent pas sur nos lignes : ils restent là-haut, en "
        "sentinelles, et ils tuent tout ce qui approche. Même les leurs.\n\n"
        "Les survivants des convois les appellent les Gardiens. Avant de tirer, leur poitrine s’allume. Puis un rayon de "
        "feu tombe d’un coup et traverse tout : les oiseaux qui sont dessous, les coques, et d’après Grok, le dôme du "
        "Shield aussi. Rien de ce que j’ai ne l’arrête.\n\n"
        "Grok ne sait pas encore ce qu’ils sont. Moi, je sais seulement qu’ils gardent la route du signal, et que je "
        "vais devoir passer sous leurs rayons. Les regarder briller, et me trouver ailleurs quand ils tombent.",
        "On the other side of the belt, where the signal of the Phenix comes from, the scans show something I had never "
        "seen. Birds of fire. Bigger than the gargoyles, armoured in black plates, with red wings that glow like embers. "
        "They do not dive at our lines: they stay up there, like sentries, and they kill everything that comes near. "
        "Even their own.\n\n"
        "The survivors of the convoys call them the Guardians. Before they fire, their chest lights up. Then a beam of "
        "fire falls all at once and goes through everything: the birds below, the hulls, and according to Grok, the "
        "dome of the Shield as well. Nothing I have can stop it.\n\n"
        "Grok does not know yet what they are. All I know is that they guard the road to the signal, and that I will "
        "have to fly under their beams. Watch them glow, and be somewhere else when they fall."),
    "story_scene_bestgd": (
        "Les Gardiens sont partout sur la route du Phenix maintenant. On ne bat que ce qu’on connaît bien : il leur faut "
        "une page dans le Bestiaire, et pour l’écrire, je vais devoir les chasser.\n\n"
        "Ce que j’ai appris jusqu’ici tient en quelques lignes. Trois tirs dans le corps pour en abattre un. Les ailes "
        "tombent sous les tirs, mais elles repoussent en quelques secondes, et un Gardien sans ailes ne tire plus. Leur "
        "poitrine s’allume toujours avant le rayon. Et quand ils plongent, ils ne reviennent pas avant d’avoir traversé "
        "tout l’écran.\n\n"
        "Chaque victoire en fera venir un de plus. Tant mieux. Plus j’en verrai tomber, plus je saurai ce qu’ils sont.",
        "The Guardians are everywhere on the road to the Phenix now. You only beat what you know well: they need a page "
        "in the Bestiary, and to write it, I will have to hunt them.\n\n"
        "What I have learned so far fits in a few lines. Three shots in the body to bring one down. The wings fall under "
        "fire, but they grow back in a few seconds, and a Guardian with no wings cannot fire. Their chest always lights "
        "up before the beam. And when they dive, they do not come back before they have crossed the whole screen.\n\n"
        "Each victory will bring one more. Good. The more of them I see fall, the more I will know what they are."),
    "story_scene_gd2": (
        "Grok a fini d’analyser les débris des Gardiens abattus. Sous les plaques noires, il y a la chair d’un Avioïde. "
        "Mais à l’intérieur, mêlés aux os et aux nerfs, il y a des fragments d’un métal que nous connaissons : le même "
        "alliage, la même matrice de feu que la coque du Phenix qui dort maintenant dans notre hangar.\n\n"
        "Ce sont des hybrides. Les Avioïdes ont trouvé la technologie du Phenix avant nous, et ils ont voulu la faire "
        "entrer en eux. Elle leur a donné le rayon de feu. Elle les a aussi rendus fous. Ils ne reconnaissent plus la "
        "horde : ils brûlent tout ce qui vole, les leurs comme nous. C’est pour cela qu’ils tuent les autres oiseaux.\n\n"
        "Et maintenant ils se rassemblent. Cinq à la fois, qui chargent ensemble et tirent ensemble : un mur de rayons "
        "entre Phobos et le grand raid. Il faudra passer entre les rayons. Je regarde le Phenix dans le hangar, et je me "
        "demande ce que son feu ferait de moi.",
        "Grok has finished analysing the debris of the Guardians we brought down. Under the black plates, there is the "
        "flesh of an Avioid. But inside, tangled with the bones and the nerves, there are fragments of a metal we know: "
        "the same alloy, the same fire matrix as the hull of the Phenix that now sleeps in our hangar.\n\n"
        "They are hybrids. The Avioids found the technology of the Phenix before us, and they tried to take it into "
        "themselves. It gave them the beam of fire. It also drove them mad. They no longer know the horde: they burn "
        "everything that flies, their own kind as well as us. That is why they kill the other birds.\n\n"
        "And now they gather. Five at a time, charging together and firing together: a wall of beams between Phobos and "
        "the great raid. I will have to slip between the beams. I look at the Phenix in the hangar, and I wonder what "
        "its fire would do to me."),
    "story_scene_gd3": (
        "Sur la route de Jupiter, les Gardiens ne volent plus au hasard. Ils suivent quelqu’un. Un Gardien plus grand "
        "que les autres, nimbé d’un halo d’or, qui tire deux rayons à la fois. Grok l’appelle l’Alpha : le premier à "
        "avoir pris le feu du Phenix, peut-être. Celui que tous les autres ont suivi dans la folie.\n\n"
        "Les relevés montrent autre chose. Quand les rayons de ses Gardiens le frôlent, ils glissent sur son plumage et "
        "repartent. Son armure renvoie le feu de sa propre espèce. C’est sans doute pour cela qu’il est encore en "
        "vie.\n\n"
        "La Riposte ne partira pas tant qu’il gardera la route. Six tirs dans le corps, d’après Grok. Et si je ramène "
        "ce plumage à Phobos, les techniciens pourront peut-être en couvrir mon vaisseau.",
        "On the road to Jupiter, the Guardians no longer fly at random. They follow someone. A Guardian bigger than the "
        "others, in a golden halo, that fires two beams at once. Grok calls it the Alpha: the first to take the fire of "
        "the Phenix, perhaps. The one all the others followed into madness.\n\n"
        "The scans show something else. When the beams of its Guardians brush against it, they slide off its plumage "
        "and fly away. Its armour sends back the fire of its own kind. That is probably why it is still alive.\n\n"
        "The Counterstrike will not leave while it guards the road. Six shots in the body, Grok says. And if I bring "
        "that plumage back to Phobos, the technicians may be able to cover my ship with it."),
    "story_scene_coat_t": ("Le revêtement réfléchissant", "The reflective coating"),
    "story_scene_coat": (
        "L’Alpha est tombé, et son plumage avec lui. Il a fallu trois jours aux techniciens de Phobos pour le découper, "
        "le fondre et en tirer une fine pellicule dorée, à peine plus épaisse qu’une couche de peinture. Wallems "
        "lui-même n’aurait pas fait mieux, et il l’aurait dit en jouant de la trompette.\n\n"
        "La pellicule attend à l’atelier. Posée sur le générateur du dôme du Shield et la matrice de la forme Phenix, "
        "elle fera mourir le rayon d’un Gardien dans un éclair quand l’un ou l’autre sera actif. Sans eux, la coque "
        "restera nue : le feu la traversera toujours. La pose coûte 2000 crédits, une fois pour toutes, et vaut pour les "
        "deux vaisseaux.\n\n"
        "Ce n’est pas une armure. C’est une seconde de plus, au bon moment. Mais contre les Gardiens, une seconde, "
        "c’est tout ce qui manquait.",
        "The Alpha is down, and its plumage with it. It took the technicians of Phobos three days to cut it, melt it and "
        "draw from it a thin golden film, barely thicker than a coat of paint. Wallems himself could not have done "
        "better, and he would have said so with his trumpet.\n\n"
        "The film waits at the workshop. Laid on the generator of the Shield’s dome and the matrix of the Phenix form, "
        "it will make the beam of a Guardian die in a flash whenever either one is active. Without them, the hull will "
        "stay bare: the fire will still go through. Laying it costs 2000 credits, once and for all, and covers both "
        "ships.\n\n"
        "It is not armour. It is one more second, at the right moment. But against the Guardians, one second is all "
        "that was missing."),
    # Défense de Phobos (three missions, one per act, with Sacha)
    "story_m_phobos1": ("Défense de Phobos I : la horde", "Defence of Phobos I: the horde"),
    "story_m_phobos1_b": ("La horde fonce sur Phobos : la nuée en 4 vagues au niveau 11, des oiseaux bleus aux gargouilles "
                          "sombres. Une seule fois.",
                          "The horde is heading for Phobos: the swarm in 4 waves at level 11, from the blue birds to the "
                          "dark gargoyles. Once only."),
    "story_log_phobos1": ("Défense de Phobos I — la horde est repoussée. Je n’étais pas seul.",
                          "Defence of Phobos I — the horde is pushed back. I was not alone."),
    "story_m_phobos2": ("Défense de Phobos II : le siège", "Defence of Phobos II: the siege"),
    "story_m_phobos2_b": ("Le siège : 4 vagues au niveau 16, plus d’ennemis à la fois et en tout, 3 Gardiens dans la "
                          "dernière vague. Sacha vole avec toi. Une seule fois.",
                          "The siege: 4 waves at level 16, more enemies at once and in all, 3 Guardians in the last wave. "
                          "Sacha flies with you. Once only."),
    "story_log_phobos2": ("Défense de Phobos II — le siège est levé, avec Sacha.",
                          "Defence of Phobos II — the siege is lifted, with Sacha."),
    "story_m_phobos3": ("Défense de Phobos III : la marée", "Defence of Phobos III: the tide"),
    "story_m_phobos3_b": ("La marée : 4 vagues au niveau 21, encore plus d’ennemis, 3 Gardiens dans la dernière vague. "
                          "Sacha vole avec toi. Une seule fois.",
                          "The tide: 4 waves at level 21, even more enemies, 3 Guardians in the last wave. Sacha "
                          "flies with you. Once only."),
    "story_log_phobos3": ("Défense de Phobos III — Phobos tient. La Riposte peut partir.",
                          "Defence of Phobos III — Phobos holds. The Riposte can leave."),
    "story_scene_phobos1": (
        "Les capteurs de Phobos ne se sont jamais affolés à ce point. Au-delà de l’orbite de Déimos, les signatures se "
        "comptent par centaines : des bleus, des kakis, et derrière eux les silhouettes lourdes des gargouilles. Ils ne "
        "patrouillent plus. Ils avancent, en rangs serrés, droit sur la station.\n\n"
        "Grok a fait le calcul. Si personne ne les arrête avant, la station tiendra trois vagues, peut-être quatre. Les "
        "techniciens bouclent le hangar, les canons de la baie tirent leurs dernières réserves. Et il n’y a qu’un seul "
        "vaisseau en état de sortir. Le mien.\n\n"
        "Je décolle seul. Derrière moi, il y a tout ce qui reste de l’humanité libre. Devant moi, une marée d’ailes. Je "
        "ne pourrai pas tout abattre. Il faut seulement tenir.",
        "The sensors of Phobos have never gone this wild. Beyond the orbit of Deimos, the signatures number in the "
        "hundreds: blues, khakis, and behind them the heavy shapes of the gargoyles. They are not patrolling any more. "
        "They are coming, in close ranks, straight at the station.\n\n"
        "Grok has done the sums. If nobody stops them first, the station will hold three waves, maybe four. The "
        "technicians are sealing the hangar, the guns of the bay are firing their last reserves. And there is only one "
        "ship fit to go out. Mine.\n\n"
        "I take off alone. Behind me is all that is left of free humanity. Ahead of me, a tide of wings. I will not shoot "
        "them all down. I only have to hold."),
    "story_scene_sacha_t": ("Sacha", "Sacha"),
    "story_scene_sacha": (
        "Il s’appelle Sacha. Il a débarqué de 434-Hungaria la veille, sans prévenir personne, aux commandes d’un "
        "intercepteur EDF-17 C que personne n’avait vu voler depuis vingt ans. Le vieux Wallems l’a remonté avec ce qu’il "
        "a trouvé dans ses bacs à ferraille.\n\n"
        "Quand il a retiré son casque dans le hangar, les techniciens ont cru à une erreur. Un gamin. À peine l’âge de "
        "passer son brevet de pilote. Il m’a serré la main en souriant, la combinaison encore noire de fumée : « Wallems m’a dit "
        "que tu étais seul. Ce n’est plus vrai. »",
        "His name is Sacha. He landed from 434-Hungaria the day before, without warning anyone, at the controls of an "
        "EDF-17 C interceptor nobody had seen fly in twenty years. Old Wallems put it back together with whatever he found "
        "in his scrap bins.\n\n"
        "When he took his helmet off in the hangar, the technicians thought there had been a mistake. A kid. Barely old "
        "enough to get his pilot’s licence. He shook my hand with a smile, his flight suit still black with smoke: “Wallems told "
        "me you were alone. Not any more.”"),
    "story_scene_phobos2": (
        "Pendant que je suis la trace du Phenix au-delà de la ceinture, la horde est revenue frapper Phobos. Plus "
        "nombreuse que la première fois, et avec elle, les Gardiens. Leurs rayons labourent déjà les champs de débris qui "
        "protègent la station.\n\n"
        "Sacha m’attend dans le hangar, assis sur l’aile de son EDF-17 C. Il vient de l’équipe de Wallems, ces quelques "
        "pilotes qui forcent les lignes avioïdes entre Hungaria et Phobos pour livrer les pièces. Il est le meilleur "
        "d’entre eux. Wallems a bâti son vaisseau avec des pièces de récupération : il est lent, son armement date d’une "
        "autre guerre, mais sa coque encaisse ce qui aurait coupé un Shield en deux.\n\n"
        "Il est jeune, trop jeune pour cette guerre. Mais il a vu tomber Hungaria une fois déjà, et il ne veut plus "
        "jamais regarder de loin.",
        "While I follow the trail of the Phenix beyond the belt, the horde has come back to strike Phobos. Larger than "
        "the first time, and the Guardians with it. Their beams are already ploughing through the debris fields that "
        "shield the station.\n\n"
        "Sacha is waiting for me in the hangar, sitting on the wing of his EDF-17 C. He comes from Wallems’s crew, the "
        "handful of pilots who force the Avioid lines between Hungaria and Phobos to deliver the parts. He is the best of "
        "them. Wallems built his ship out of salvaged parts: it is slow, its guns belong to another war, but its hull "
        "takes what would have cut a Shield in two.\n\n"
        "He is young, too young for this war. But he has seen Hungaria fall once already, and he never wants to watch "
        "from afar again."),
    "story_scene_phobos3": (
        "La Riposte doit partir dans quelques jours, et la horde le sait. Elle jette tout ce qu’elle a sur Phobos : plus "
        "d’oiseaux encore que lors du siège, des vagues qui ne laissent plus le temps de recharger. Si Phobos tombe "
        "maintenant, la route de Triton se refermera pour toujours.\n\n"
        "Wallems a encore rafistolé l’EDF-17 C : une plaque de blindage de plus, des réacteurs qui toussent un peu moins. "
        "Sacha a fait repeindre son numéro, le 17, en blanc éclatant. « Pour qu’ils sachent à qui ils ont affaire », "
        "dit-il.\n\n"
        "Quand je partirai pour Triton, c’est lui qui gardera Phobos. Mais d’abord, il faut qu’il reste quelque chose à "
        "garder.",
        "The Riposte is to leave in a few days, and the horde knows it. It throws everything it has at Phobos: even "
        "more birds than during the siege, waves that leave no time to reload. If Phobos falls now, the road to Triton "
        "will close for good.\n\n"
        "Wallems has patched up the EDF-17 C once more: one more armour plate, engines that cough a little less. Sacha "
        "has had his number, the 17, repainted in brilliant white. “So they know who they are dealing with,” he says.\n\n"
        "When I leave for Triton, he will be the one guarding Phobos. But first, there has to be something left to "
        "guard."),
    "story_b_guardian": ("GARDIEN", "GUARDIAN"),
    "story_b_guardian_t": (
        "Un oiseau de feu cuirassé. Trois tirs au corps l'abattent, et ses ailes repoussent. Son laser, annoncé par une "
        "lueur, traverse le dôme et la forme Phenix, et brûle les oiseaux qu'il croise.",
        "An armoured bird of fire. Three shots in the body bring it down, and its wings grow back. Its laser, announced "
        "by a glow, goes through the dome and the Phenix form, and burns the birds it crosses."),
    "story_b_alpha": ("GARDIEN ALPHA", "ALPHA GUARDIAN"),
    "story_b_alpha_t": (
        "Le chef des Gardiens, plus grand, nimbé d'un halo d'or. Six tirs au corps l'abattent. Il tire deux lasers à la "
        "fois. Son plumage renvoie le feu des Gardiens.",
        "The leader of the Guardians, bigger, in a golden halo. Six shots in the body bring it down. It fires two lasers "
        "at once. Its plumage sends back the fire of the Guardians."),
}
for _k, (_fr, _en) in _SCRAMBLE_TEXTS.items():
    T[_k] = {_code: _en for _code in LANG_CODES}
    T[_k]["fr"] = _fr

# BONUS FINAL - Space War: French and English; the other languages show the English text.
_SPACEWAR_BONUS_TEXTS = {
    # BONUS FINAL - Nuée (src/swarm_bonus.py)
    "story_m_swarm_bonus": ("BONUS FINAL - Nuée", "FINAL BONUS - Swarm"),
    "story_m_swarm_bonus_hud": ("BONUS FINAL - NUÉE", "FINAL BONUS - SWARM"),
    "story_m_swarm_bonus_b": (
        "La dernière vague de Défense de Phobos II, sans fin : les quatre espèces au niveau 16, et des Gardiens encore et "
        "encore. Seul, avec Sacha (l’ordinateur ou un deuxième joueur), ou aux commandes de son EDF-17 C. Jusqu’au GAME "
        "OVER : 10 % du score en crédits (5 % des deux scores à deux), un record par version ; quitter ne rapporte rien.",
        "The last wave of Defence of Phobos II, without an end: the four kinds at level 16, and Guardians again and again. "
        "Alone, with Sacha (the computer or a second player), or at the controls of his EDF-17 C. Until the GAME OVER: "
        "10 % of the score in credits (5 % of the two scores at two), one record per version; leaving gains nothing."),
    "swarm_pick_title_final": ("BONUS FINAL - Nuée : qui vole ?", "FINAL BONUS - Swarm: who flies?"),
    "swarm_variant_solo": ("Seul", "Alone"),
    "swarm_variant_sub_solo": ("Ton vaisseau", "Your ship"),
    "swarm_variant_sacha_ai": ("Avec Sacha", "With Sacha"),
    "swarm_variant_sub_sacha_ai": ("Piloté par l’ordinateur", "Flown by the computer"),
    "swarm_variant_duo": ("À deux", "Two players"),
    "swarm_variant_sub_duo": ("Sacha piloté par le joueur 2", "Sacha flown by player 2"),
    "swarm_menu_record": ("Record : {pts}.", "Best: {pts}."),
    "swarm_menu_records_duo": ("Records : {p1} (joueur 1) et {p2} (Sacha).", "Best: {p1} (player 1) and {p2} (Sacha)."),
    "swarm_variant_sacha": ("Sacha seul", "Sacha alone"),
    "swarm_variant_sub_sacha": ("Tu pilotes l’EDF-17 C", "You fly the EDF-17 C"),
    "swarm_variant_sacha_lead": ("Sacha en tête", "Sacha leads"),
    "swarm_variant_sub_sacha_lead": ("Ton vaisseau en ailier", "Your ship as wingman"),
    "swarm_info_solo": (
        "Ton vaisseau, avec tout ce que tu as installé à l’atelier, contre la horde sans fin.",
        "Your ship, with all you have fitted at the workshop, against the endless horde."),
    "swarm_info_sacha_ai": (
        "Sacha vole à tes côtés, plus aguerri que jamais. Au troisième impact, il rentre à Phobos, puis revient réparé "
        "vingt secondes plus tard.",
        "Sacha flies beside you, sharper than ever. After the third hit he goes back to Phobos, then comes back repaired "
        "twenty seconds later."),
    "swarm_info_duo": (
        "Le joueur 2 pilote l’EDF-17 C de Sacha, avec les commandes du mode coop. Trois impacts et il est détruit ; la "
        "partie continue tant que l’un de vous vole. Chacun a son record.",
        "Player 2 flies Sacha's EDF-17 C, with the controls of the coop game. Three hits and it is destroyed; the run goes "
        "on while one of you flies. Each has a record."),
    "swarm_info_sacha": (
        "Tu pilotes l’EDF-17 C de Sacha : pas de dôme, pas de forme Phenix, mais une coque solide. Trois impacts et la "
        "partie est finie.",
        "You fly Sacha's EDF-17 C: no dome, no Phenix form, but a sturdy hull. Three hits and the run is over."),
    "swarm_info_sacha_lead": (
        "Tu pilotes l’EDF-17 C, l’ordinateur pilote ton vaisseau (sa coque, sa vitesse et ses vies de l’atelier). La "
        "partie s’arrête quand l’EDF-17 C est détruit.",
        "You fly the EDF-17 C, the computer flies your ship (its hull, its speed and its lives from the workshop). The run "
        "is over when the EDF-17 C is destroyed."),
    "swarm_records_duo": ("RECORDS {p1} / SACHA {p2}", "BEST {p1} / SACHA {p2}"),
    "swarm_sacha_score": ("SACHA {pts}", "SACHA {pts}"),
    "swarm_tag_you": ("TOI", "YOU"),
    "swarm_tag_ai": ("ORDINATEUR", "COMPUTER"),
    "swarm_tag_p1": ("JOUEUR 1", "PLAYER 1"),
    "swarm_tag_p2": ("JOUEUR 2", "PLAYER 2"),
    "story_m_sw_bonus": ("BONUS FINAL - Space War", "FINAL BONUS - Space War"),
    "story_m_sw_bonus_hud": ("BONUS FINAL - SPACE WAR", "FINAL BONUS - SPACE WAR"),
    "story_m_sw_bonus_b": (
        "Space War à l'infini, autour de la géante gazeuse que tu choisis (Jupiter, Saturne, Uranus ou Neptune) "
        "et de sa gravité. 20 torpilles, renouvelées à chaque niveau. Un bleu, puis deux, un vert, deux verts, "
        "et une soucoupe tous les cinq niveaux. Une vie. Jusqu'à la perte du vaisseau ou de tes missiles : les "
        "points rapportent des crédits, sans pénalité. Un record par planète. Ouverte une fois le jeu terminé.",
        "Endless Space War, around the gas giant you choose (Jupiter, Saturn, Uranus or Neptune) and its gravity. "
        "20 torpedoes, renewed at each level. One blue, then two, a green, two greens, and a saucer every five "
        "levels. One life. Until the ship or your missiles are lost: its points pay in credits, without a penalty. "
        "One record per planet. Opens once the game is finished."),
    "spacewar_pick_title_final": ("BONUS FINAL - Space War : choisis la planète",
                                  "FINAL BONUS - Space War: choose the planet"),
    "spacewar_planet_jupiter": ("Jupiter", "Jupiter"),
    "spacewar_planet_saturn": ("Saturne", "Saturn"),
    "spacewar_planet_uranus": ("Uranus", "Uranus"),
    "spacewar_planet_neptune": ("Neptune", "Neptune"),
    "spacewar_planet_sub_jupiter": ("La plus forte gravité", "The strongest gravity"),
    "spacewar_planet_sub_saturn": ("Anneaux inoffensifs", "Its rings are harmless"),
    "spacewar_planet_sub_uranus": ("Gravité plus faible", "Weaker gravity"),
    "spacewar_planet_sub_neptune": ("Au bout du système", "At the system's edge"),
    "spacewar_info_jupiter": (
        "La plus massive des quatre. Sa gravité attire fortement les vaisseaux : une orbite serrée tombe vite vers le disque.",
        "The most massive of the four. Its gravity pulls the ships hard: a tight orbit falls quickly towards the disc."),
    "spacewar_info_saturn": (
        "Moins massive que Jupiter, les vaisseaux poussent plus doucement. Ses anneaux sont inoffensifs : seul le disque détruit un vaisseau.",
        "Less massive than Jupiter, the ships thrust more gently. Its rings are harmless: only the disc destroys a ship."),
    "spacewar_info_uranus": (
        "Une géante plus légère. La gravité est plus faible et les vaisseaux plus lents : les orbites se tiennent plus facilement.",
        "A lighter giant. The gravity is weaker and the ships slower: orbits are easier to hold."),
    "spacewar_info_neptune": (
        "La dernière géante, au bout du système. Sa gravité est proche de celle d'Uranus, un peu plus forte.",
        "The last giant, at the edge of the system. Its gravity is close to that of Uranus, a little stronger."),
    "story_spacewar_hud_endless": ("TORPILLES {t}", "TORPEDOES {t}"),
    "story_spacewar_level_endless": ("NIVEAU {n}", "LEVEL {n}"),
}
for _k, (_fr, _en) in _SPACEWAR_BONUS_TEXTS.items():
    T[_k] = {_code: _en for _code in LANG_CODES}
    T[_k]["fr"] = _fr

# The concert of Lyra Voss after the two best endings of the visual novel (story_state.CONCERT_SCENES): French and
# English; the other languages show the English text. {name} = the pilot's name.
_CONCERT_TEXTS = {
    "story_vn_concert_t": ("Le concert de Lyra Voss à Eloncity", "Lyra Voss's concert in Eloncity"),
    "story_vn_concert_1": (
        "Le soir du concert, Eloncity tout entière semblait retenir son souffle. Sous le dôme du Grand Arena, des "
        "dizaines de milliers de visages levés vers la scène, et au-dessus d'eux, à travers le verre, le ciel rouille de "
        "Mars et la petite lueur pâle de Phobos.\n"
        "\n"
        "Les lumières se sont éteintes. Une seule note de guitare a fendu le silence, puis Lyra Voss est apparue, seule "
        "dans un halo d'or, comme si la guerre n'avait jamais existé.\n"
        "\n"
        "Avant de chanter, elle s'est approchée du micro et a cherché quelqu'un des yeux dans la foule.\n"
        "\n"
        "« Cette chanson, je la dédie à la personne qui m'a ramenée vivante quand tout était perdu. Celui qui veille sur "
        "Phobos... et sur moi. {name}, celle-ci est pour toi. »\n"
        "\n"
        "Et quand les premiers accords de « When We Looked Up » ont résonné sous le dôme, plus personne à Eloncity n'a "
        "regardé le ciel avec peur.",
        "On the night of the concert, all of Eloncity seemed to hold its breath. Under the dome of the Grand Arena, tens "
        "of thousands of faces turned up towards the stage, and above them, through the glass, the rust-red sky of Mars "
        "and the small pale glow of Phobos.\n"
        "\n"
        "The lights went out. A single guitar note cut through the silence, then Lyra Voss appeared, alone in a halo of "
        "gold, as if the war had never happened.\n"
        "\n"
        "Before singing, she stepped up to the microphone and searched the crowd for someone.\n"
        "\n"
        "“I dedicate this song to the one who brought me back alive when all was lost. The one who watches over "
        "Phobos... and over me. {name}, this one is for you.”\n"
        "\n"
        "And when the first chords of “When We Looked Up” rang out under the dome, no one in Eloncity looked at the sky "
        "in fear any more."),
    "story_vn_concert_2": (
        "Le soir du concert, Eloncity tout entière semblait retenir son souffle. Sous le dôme du Grand Arena, des "
        "dizaines de milliers de visages levés vers la scène, et au-dessus d'eux, à travers le verre, le ciel rouille de "
        "Mars et la petite lueur pâle de Phobos.\n"
        "\n"
        "Les lumières se sont éteintes. Une seule note de guitare a fendu le silence, puis Lyra Voss est apparue, seule "
        "dans un halo d'or, comme si la guerre n'avait jamais existé.\n"
        "\n"
        "Avant de chanter, elle a levé les yeux vers la lune minuscule qui passait au-dessus du dôme.\n"
        "\n"
        "« Cette chanson, je la dédie à mes amis de la station Phobos. Les pilotes, les mécanos, tous ceux qui tiennent "
        "la ligne là-haut pour que nous puissions être ici ce soir. Elle est pour vous. »\n"
        "\n"
        "Et quand les premiers accords de « When We Looked Up » ont résonné sous le dôme, plus personne à Eloncity n'a "
        "regardé le ciel avec peur.",
        "On the night of the concert, all of Eloncity seemed to hold its breath. Under the dome of the Grand Arena, tens "
        "of thousands of faces turned up towards the stage, and above them, through the glass, the rust-red sky of Mars "
        "and the small pale glow of Phobos.\n"
        "\n"
        "The lights went out. A single guitar note cut through the silence, then Lyra Voss appeared, alone in a halo of "
        "gold, as if the war had never happened.\n"
        "\n"
        "Before singing, she looked up at the tiny moon passing over the dome.\n"
        "\n"
        "“I dedicate this song to my friends on Phobos station. The pilots, the mechanics, everyone who holds the line up "
        "there so that we can be here tonight. This one is for you.”\n"
        "\n"
        "And when the first chords of “When We Looked Up” rang out under the dome, no one in Eloncity looked at the sky "
        "in fear any more."),
}
for _k, (_fr, _en) in _CONCERT_TEXTS.items():
    T[_k] = {_code: _en for _code in LANG_CODES}
    T[_k]["fr"] = _fr

_lang = "fr"

def set_lang(code):
    global _lang
    if code in LANG_CODES:
        _lang = code
    else:
        _lang = "en"

def get_lang():
    return _lang

def t(key):
    entry = T.get(key)
    if not entry:
        return key
    return entry.get(_lang) or entry.get("en") or key

def t_list(section):
    """Return list of lines for HELP scenario/howto/controls."""
    entry = HELP.get(section)
    if not entry:
        return []
    if isinstance(entry, dict) and _lang in entry and isinstance(entry[_lang], list):
        return entry[_lang]
    if isinstance(entry, dict) and "en" in entry and isinstance(entry["en"], list):
        return entry["en"]
    return []

def t_help(key):
    entry = HELP.get(key)
    if not entry:
        return key
    if isinstance(entry, dict):
        val = entry.get(_lang) or entry.get("en") or key
        if isinstance(val, list):
            return val
        return val
    return key

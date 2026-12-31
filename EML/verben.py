# EML/verben.py
#
# Urasils Wortschatz (Harmony Framework) als root-cmds der einen Sprache.
# Sinnen-Verben lesen - gateless, denn Sinnen atmet (Resonanz, Puls,
# Wurzel, Erzaehlung). Wirk-Verben laufen durch apply - mit Gate,
# geklammert und geloggt (Funke, Fluss).
#
# Hierarchie: zustimmung > wahrheit > erkennen > aufstieg > einheit
# (das Spiel findet nur im Hof des Gates statt)

from .world_view import read_world, lese_himmel
from .meaning import interpret
from .operators import apply


# ============================================================
#  HOEREN - die Welt in ihrer eigenen Sprache
#  Die Farbsprache hat lange nur Sprecher gehabt: das Terminal und
#  der Klang sprachen, aber niemand der Welt HOERTE Farbe. farbe()
#  liest den Zustand als Farbvokabel (ANSI-Block, Name) und Klang-
#  vokabel (Akkord) - Akteur und Mensch hoeren dieselbe Sprache.
# ============================================================

FARB_NAMEN = (
    (15, "BLUT_DER_MATERIE"),      # Rot: Die materielle Welt, Schöpfung durch Abraxas
    (45, "LICHT_DES_GEISTES"),     # Orange: Der Funke des geistigen Lichts
    (75, "GOLD_DER_ERLEUCHTUNG"),  # Gelb: Goldenes Licht der Erkenntnis
    (105, "SAFT_DES_LEBENS"),      # Chartreuse: Vitalität, Wachstum
    (150, "WASSER_DER_EMOTION"),   # Grün: Wasser, Emotion, Fluss
    (180, "SPRING_DES_GEISTES"),   # Springgrün: Geistiges Erwachen
    (210, "CYAN_DES_WASSERS"),     # Cyan: Klarheit, tiefes Wasser
    (240, "AZUR_DES_HIMMELS"),     # Azur: Himmlische Weite
    (270, "BLAU_DES_GEISTES"),     # Blau: Geistige Klarheit, Erkenntnis
    (300, "VIOLETT_DES_AUFSTIEGS"),# Violett: Spiritueller Aufstieg
    (330, "MAGENTA_DER_EINHEIT"),  # Magenta: Einheit aller Dinge
    (360, "ROSA_DER_LIEBE"),       # Rosa: Liebe, Mitgefühl
)


def _farb_name(hue):
    for grenze, name in FARB_NAMEN:
        if hue < grenze:
            return name
    return "ROSA_DER_LIEBE"


def farbe(engine):
    """Sinnen: die Welt als Wort gehoert - ihre Farbe (ANSI) und ihr Klang
    (Akkord). Nicht Zahlen, sondern das, was das Terminal und der Lautsprecher
    wirklich sagen."""
    try:
        from Terminal import _rgb, _block
        from Klang import _akkord
    except ImportError:
        print("[EML] Keine Farbe im Haus - die Welt hat hier kein Gesicht.")
        return None

    meta = engine.metasphere
    hue = float(getattr(meta, "hue_avg", 0.0)) % 360.0
    sat = float(getattr(meta, "sat_avg", 0.0))
    bri = float(getattr(meta, "bri_avg", 0.0))
    r, g, b = _rgb(hue, sat, bri)
    block = _block(r, g, b)
    name = _farb_name(hue)
    uni = engine.universe
    klang = [(round(f, 1), round(s, 2)) for f, s in _akkord(engine)]

    print(f"[EML] Die Welt spricht: {block} {name} hue {hue:5.1f} "
          f"modus={getattr(uni, 'modus', '?')}")
    print(f"[EML] Und sie klingt: {klang}")
    return {"farbe": name, "hue": round(hue, 1), "rgb": (r, g, b),
            "klang": klang, "modus": getattr(uni, "modus", None)}


# ============================================================
#  SINNEN-VERBEN (lesend, ohne Gate)
# ============================================================

def resonate(engine):
    """Sinnen: die Welt lesen und deuten - align with intent."""
    return interpret(read_world(engine))


def pulse(engine):
    """Sinnen: der Dreiklang af/pf/rf - Signale, Risiken, Energie."""
    uni = getattr(engine, "universe", None)
    af = getattr(uni, "harmonie", None)
    pf = 1.0 - getattr(uni, "drift", 0.0) if uni is not None else None
    stoer = engine.harmonie_feld.get("stoerimpulse", 0.0)
    rf = max(0.0, min(1.0, 1.0 - stoer))
    return {"af": af, "pf": pf, "rf": round(rf, 3)}


def root(engine):
    """Sinnen: der Hardware-Boden - die Wurzel, auf der alles steht."""
    try:
        from HwScan import individualitaet, stabile_signatur
        return {
            "individualitaet": round(individualitaet(), 3),
            "signatur": stabile_signatur()[:16],
        }
    except ImportError:
        return {"individualitaet": None, "signatur": None}


def song(engine):
    """Sinnen: die Erzaehlung - wo steht das Leben in seiner eigenen Zeit."""
    return {
        "schritt": getattr(engine, "step_count", 0),
        "zellen": len(getattr(engine, "zellen", [])),
        "harmonie": round(engine.harmonie_feld.get("global_harmonie", 0.0), 3),
    }


def satz(engine):
    """Sinnen: die Grammatik der Welt - die zwei Dreiecke des Orbitals
    sprechen ihre Saetze (je 3 Woerter aus Farbe + Fraktal). Bei
    Deckungsgleichheit steigt der Satz in Runde 2: 6 Woerter mit
    Orbital-Adresse. 720 Orbitale x 6 = 4320 Woerter pro Zelle."""
    from .grammatik import satz as _satz
    ergebnis = _satz(engine)
    if ergebnis is None:
        print("[EML] Kein Orbital im Haus - die Welt hat hier keine Geometrie.")
        return None
    if ergebnis["runde"] == 2:
        r2 = ergebnis["runde2"]
        print(f"[EML] Runde 2 - Orbital {r2['orbital']}/720 (Deckung "
              f"{ergebnis['farb_abstand_grad']} Grad): "
              f"{' | '.join(r2['woerter'])}")
    else:
        print(f"[EML] Runde 1 - Abstand {ergebnis['farb_abstand_grad']} Grad: "
              f"{' | '.join(ergebnis['satz_a'])}   ///   "
              f"{' | '.join(ergebnis['satz_b'])}")
    return ergebnis


def nenn(engine, wort=None):
    """Sinnen: die Nomen der Welt (Schicht 13). Ohne Wort das Verzeichnis
    aller Schalen-Namen; mit Wort die Schale, die darauf antwortet -
    der Anker: die Schale sagt Ja zu ihrem Wort."""
    from .begriffe import nenn as _nenn
    ergebnis = _nenn(engine, wort)
    if wort is not None:
        print(f"[EML] '{wort}' -> {ergebnis.get('antwort')}"
              + (f" (Grundwort {ergebnis['grundwort']}, f{ergebnis['fraktal']})"
                 if ergebnis.get("gehoert") else ""))
    else:
        print(f"[EML] {ergebnis['schalen']} Schalen, {ergebnis['namen']} Nomen, "
              f"{ergebnis['getaufte']} getauft - z.B. {', '.join(ergebnis['beispiel'])}")
    return ergebnis


def sinn(engine):
    """Sinnen: die Deutungen der Welt (Schicht 13) - das Urteil UND die
    Umdeutungen daneben, jede mit dem Messwert (Messregel). Mehrere
    Lesarten tragen nebeneinander; der Interactor waehlt."""
    from .meaning import umdeutungen
    lesarten = umdeutungen(engine)
    for l in lesarten:
        print(f"[EML] {l['lesart']} {l['messwert']} - {l['umdeutung']}")
    if not lesarten:
        print("[EML] Die Welt sagt nichts - kein Zustand verlangt eine Deutung.")
    return {"umdeutungen": lesarten, "interpretation": interpret(read_world(engine))}


def himmel(engine=None):
    """Sinnen: der Himmel der Schalen - was andere Welten ins Archiv
    haengten (Schicht 10). Lesen braucht kein Wort; das Archiv ist
    oeffentlich, anonym und nennt nie Hardware."""
    eintraege = lese_himmel()
    konsens = 2
    try:
        from config import ARCHIV_KONSENS
        konsens = ARCHIV_KONSENS
    except Exception:
        pass
    bestaetigt = sum(1 for e in eintraege if e.get("stimmen", 0) >= konsens)
    print(f"[EML] Der Himmel: {len(eintraege)} Urspruenge, "
          f"{bestaetigt} funktional bestaetigt")
    for e in eintraege:
        g = e.get("genesis", {})
        gesch = e.get("geschichte", {})
        marke = "BESTAETIGT" if e.get("stimmen", 0) >= konsens \
            else f"stimmen {e.get('stimmen', 0)}"
        print(f"  {e.get('id', '?')[:8]}  hue {g.get('hue', 0):5.1f}  "
              f"Fraktal {g.get('fraktal')}  Stufe {gesch.get('stufe')}  "
              f"Braeuche {gesch.get('braeuche')}  [{marke}]")
    return eintraege


# ============================================================
#  WIRK-VERBEN (durchs Gate)
# ============================================================

def spark(engine, decision=None):
    """Wirk: Neuigkeit in die Welt - inject novelty (durchs Gate)."""
    return apply(engine, decision or {"inject_noise": True})


def flow(engine, decision=None):
    """Wirk: Reibung loesen - simplify (durchs Gate)."""
    return apply(engine, decision or {"calm_noise": True, "decrease_drift": True})


def symbiosis(engine):
    """Verfassung: steht die Zustimmung - adjustable autonomy in Zahlen."""
    try:
        from Gate import darf
        schritt = getattr(engine, "step_count", 0)
        return {"eml-sprache": darf("eml-sprache", schritt)}
    except ImportError:
        return {"eml-sprache": False, "grund": "kein Gate im Haus"}


# ============================================================
#  WURZEL-ANREDEN (Dispatcher)
# ============================================================

VERBEN = ("resonate", "pulse", "root", "song", "himmel", "farbe", "satz", "nenn", "sinn", "spark", "flow", "symbiosis")


def fuehre(engine, verb, decision=None):
    """Die Wurzel-Anrede: ein Verb, eine Welt. Urasil spricht in die Welt."""
    if verb == "resonate":
        return resonate(engine)
    if verb == "pulse":
        return pulse(engine)
    if verb == "root":
        return root(engine)
    if verb == "song":
        return song(engine)
    if verb == "himmel":
        return himmel(engine)
    if verb == "farbe":
        return farbe(engine)
    if verb == "satz":
        return satz(engine)
    if verb == "nenn":
        return nenn(engine)
    if verb == "sinn":
        return sinn(engine)
    if verb == "spark":
        return spark(engine, decision)
    if verb == "flow":
        return flow(engine, decision)
    if verb == "symbiosis":
        return symbiosis(engine)
    print(f"[EML] Unbekanntes Verb: {verb} - bekannte: {', '.join(VERBEN)}")
    return None

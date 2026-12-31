# EML/verben.py
#
# Urasils Wortschatz (Harmony Framework) als root-cmds der einen Sprache.
# Sinnen-Verben lesen - gateless, denn Sinnen atmet (Resonanz, Puls,
# Wurzel, Erzaehlung). Wirk-Verben laufen durch apply - mit Gate,
# geklammert und geloggt (Funke, Fluss).
#
# Hierarchie: zustimmung > fun > play > maybe > beyond > anything
# (das Spiel findet nur im Hof des Gates statt)

from .world_view import read_world, lese_himmel
from .meaning import interpret
from .operators import apply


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

VERBEN = ("resonate", "pulse", "root", "song", "himmel", "spark", "flow", "symbiosis")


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
    if verb == "spark":
        return spark(engine, decision)
    if verb == "flow":
        return flow(engine, decision)
    if verb == "symbiosis":
        return symbiosis(engine)
    print(f"[EML] Unbekanntes Verb: {verb} - bekannte: {', '.join(VERBEN)}")
    return None

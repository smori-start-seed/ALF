# EML/meaning.py
#
# Übersetzt den Weltzustand in ein Bedeutungsobjekt,
# das Urasil_light verstehen und verarbeiten kann.
# Die Grenzen der Urteile stehen in EML/config.py.

from .config import *
from .schema import MEANING_DEFAULTS


def interpret(world_state: dict) -> dict:
    s = world_state.get("sphere", {})
    m = world_state.get("meta", {})
    u = world_state.get("universe", {})

    meaning = dict(MEANING_DEFAULTS)

    # Sphere-Harmonie
    h_s = s.get("harmonie")
    if h_s is not None:
        meaning["sphere_stabil"] = h_s > SPHERE_STABIL_AB
        meaning["sphere_fragil"] = SPHERE_FRAGIL_AB < h_s <= SPHERE_STABIL_AB
        meaning["sphere_chaos"] = h_s <= SPHERE_FRAGIL_AB

    # Sphere-Drift
    d_s = s.get("drift")
    if d_s is not None:
        meaning["sphere_drift_hoch"] = d_s > DRIFT_HOCH_AB

    # Meta-Harmonie
    h_m = m.get("harmonie")
    if h_m is not None:
        meaning["meta_stabil"] = h_m > META_STABIL_AB
        meaning["meta_chaos"] = h_m <= META_CHAOS_UNTER

    # Energie
    e_s = s.get("energy")
    if e_s is not None:
        meaning["energie_low"] = e_s < ENERGIE_LOW_UNTER
        meaning["energie_rich"] = e_s > ENERGIE_REICH_AB

    # Universe-Shift
    h_u = u.get("harmonie")
    if h_u is not None:
        meaning["universe_shift"] = abs(h_u - 0.5)

    d_u = u.get("drift")
    if h_u is not None:
        meaning["af_state"] = (
            "erregt" if h_u > SPHERE_STABIL_AB
            else "ruhig" if h_u <= SPHERE_FRAGIL_AB
            else "neutral"
        )
    if d_u is not None:
        meaning["pf_state"] = (
            "aktiv" if d_u < SPHERE_FRAGIL_AB
            else "träge" if d_u > SPHERE_STABIL_AB
            else "stabil"
        )
        meaning["drift_hoch"] = d_u > DRIFT_HOCH_AB
    stoer = world_state.get("harmonie_feld", {}).get("stoerimpulse")
    if stoer is not None:
        meaning["rf_state"] = (
            "reguliert" if stoer < SPHERE_FRAGIL_AB
            else "offen" if stoer > SPHERE_STABIL_AB
            else "balanciert"
        )
    if u.get("modus") is not None:
        meaning["universe_modus"] = u["modus"]
    meaning["chaos"] = bool(
        meaning.get("sphere_chaos") or meaning["universe_modus"] == "chaotisch"
    )
    meaning["stabil"] = bool(
        meaning.get("sphere_stabil") or meaning["universe_modus"] == "sanft"
    )
    meaning["drift_hoch"] = bool(
        meaning.get("sphere_drift_hoch") or meaning["drift_hoch"]
    )

    # Die Schalen (Schicht 9): Ursprung, Reife, Braeuche und die offene Frage
    huellen = world_state.get("huellen") or []
    if huellen:
        meaning["huelle_anzahl"] = len(huellen)
        meaning["huelle_reife"] = max(h.get("stufe", 0) for h in huellen)
        meaning["huelle_braeuche"] = sum(h.get("braeuche", 0) for h in huellen)
        meaning["huelle_frage_offen"] = any(h.get("frage_offen") for h in huellen)

    # Der Himmel (Schicht 10): was die Sippe der Welten im Archiv haelt
    himmel = world_state.get("himmel") or {}
    if himmel:
        meaning["himmel_urspruenge"] = himmel.get("urspruenge", 0)
        meaning["himmel_bestaetigt"] = himmel.get("bestaetigt", 0)
        meaning["himmel_fraktale"] = himmel.get("fraktale", [])
        meaning["himmel_leer"] = himmel.get("urspruenge", 0) == 0

    return meaning


# ============================================================
#  UMDEUTUNGEN - dieselbe Welt, anders erzaehlt (Schicht 13)
#  Reframing, angepasst: die Umdeutung steht IMMER neben dem
#  Messwert (Messregel). Mehrere Deutungen tragen nebeneinander;
#  der Interactor waehlt die Lesart, die Welt waehlt keine.
# ============================================================

def umdeutungen(engine):
    """Sinnen: die Lesarten des Zustands - jede mit dem Messwert daneben."""
    from .world_view import read_world
    w = read_world(engine)
    s = w.get("sphere", {})
    lesarten = []

    d = s.get("drift")
    if d is not None and d > DRIFT_HOCH_AB:
        lesarten.append({
            "messwert": {"drift": round(d, 3)},
            "lesart": "die Welt wandert",
            "umdeutung": "Wachstum - die Welt sucht neue Orte (Orbitale)",
        })

    h = s.get("harmonie")
    if h is not None:
        if h > SPHERE_STABIL_AB:
            lesarten.append({
                "messwert": {"harmonie": round(h, 3)},
                "lesart": "stabil",
                "umdeutung": "Reife - die Welt kann tragen",
            })
        elif h > SPHERE_FRAGIL_AB:
            lesarten.append({
                "messwert": {"harmonie": round(h, 3)},
                "lesart": "fragil",
                "umdeutung": "Umbau - die Welt ordnet neu",
            })
        else:
            lesarten.append({
                "messwert": {"harmonie": round(h, 3)},
                "lesart": "chaos",
                "umdeutung": "Geburt - aus dem Chaos entsteht Form",
            })

    e = s.get("energy")
    if e is not None and e < ENERGIE_LOW_UNTER:
        lesarten.append({
            "messwert": {"energie": round(e, 3)},
            "lesart": "hungrig",
            "umdeutung": "Schlaf - die Welt sammelt sich",
        })

    if w.get("huellen"):
        offene = [hu for hu in w["huellen"] if hu.get("frage_offen")]
        if offene:
            lesarten.append({
                "messwert": {"schalen_mit_frage": len(offene)},
                "lesart": "eine Schale fragt",
                "umdeutung": "Einladung - die Welt wartet auf ein Wort",
            })

    return lesarten

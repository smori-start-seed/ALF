# EML/meaning.py
#
# Übersetzt den Weltzustand in ein Bedeutungsobjekt,
# das Urasil_light verstehen und verarbeiten kann.
# Die Grenzen der Urteile stehen in EML/config.py.

from .config import *


def interpret(world_state: dict) -> dict:
    s = world_state.get("sphere", {})
    m = world_state.get("meta", {})
    u = world_state.get("universe", {})

    meaning = {}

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

    # Die Schalen (Schicht 9): Ursprung, Reife, Braeuche, die offene Frage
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


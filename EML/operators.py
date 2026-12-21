# EML/operators.py
#
# Wendet Entscheidungen (Urasil, spaeter auch Huelle und EMACK) auf die
# Welt an - aber NUR durch das Gate. Ohne Zustimmung schweigt die Sprache.
# Jede Wirkung wird geklammert (0..1), damit Wort nicht Welt bricht.

import sys

# ============================================================
#  EML-KANAL
# ============================================================

EML_KANAL = "eml-sprache"
_gefragt = False
_warnte = False

try:
    from Gate import darf, zustimmung_einholen, _loggen
    GATE_LEBT = True
except ImportError:
    GATE_LEBT = False


# ============================================================
#  ERLAUBNIS (Emack-Muster: einmal pro Leben fragen)
# ============================================================

def _interaktiv():
    return sys.stdin.isatty()


def _erlaubnis(engine):
    global _gefragt
    if not GATE_LEBT:
        global _warnte
        if not _warnte:
            _warnte = True
            print("[EML] Kein Gate im Haus - die Sprache schweigt (Wirkung verweigert).")
        return False

    schritt = getattr(engine, "step_count", 0)
    if darf(EML_KANAL, schritt):
        return True

    if not _gefragt and _interaktiv():
        _gefragt = True
        zustimmung_einholen(EML_KANAL, schritt=schritt,
                            zweck="EML: Sprache wirkt in die Welt")
    erlaubt = darf(EML_KANAL, schritt)
    if not erlaubt:
        _loggen(EML_KANAL, "abgelehnt")
    return erlaubt


# ============================================================
#  WIRKEN (geklammert und geloggt)
# ============================================================

def _klammer(wert):
    return max(0.0, min(1.0, wert))


def apply(engine, decision):
    if not _erlaubnis(engine):
        return False

    hf = engine.harmonie_feld

    # Harmonie
    if decision.get("increase_harmony"):
        hf["global_harmonie"] = _klammer(hf["global_harmonie"] + 0.01)
    if decision.get("decrease_harmony"):
        hf["global_harmonie"] = _klammer(hf["global_harmonie"] - 0.01)

    # Drift
    if decision.get("increase_drift"):
        hf["global_drift"] = _klammer(hf["global_drift"] + 0.01)
    if decision.get("decrease_drift"):
        hf["global_drift"] = _klammer(hf["global_drift"] - 0.01)

    # Stoerimpulse
    if decision.get("inject_noise"):
        hf["stoerimpulse"] = _klammer(hf["stoerimpulse"] + 0.02)
    if decision.get("calm_noise"):
        hf["stoerimpulse"] = _klammer(hf["stoerimpulse"] - 0.01)

    _loggen(EML_KANAL, "gesprochen", erlaubt=True)
    return True

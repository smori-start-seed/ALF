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

from .config import EML_SCHATTEN, ENERGIE_LOW_UNTER


# ============================================================
#  DAS INNERE GERICHT (Schattenlauf vor dem Sprechen)
#  Grundsatz: das System simuliert die Auswirkungen eines Wortes,
#  BEVOR es gesprochen wird. Der Schattenlauf der Welt (Schatten.py)
#  laufen lasst die Welt zweimal: einmal ohne, einmal mit dem Wort.
#  Verschlechtert das Wort den Sinn (Harmonie sinkt, Drift steigt
#  ueber die Toleranz), widerruft sich das Wort selbst.
# ============================================================

_schatten_gewarnt = False


def _ziel_feld(engine, decision):
    """Das Wort als Zielfeld: dieselben Klammerwerte, die apply wirken
    wuerde - als absolute Werte, damit der Schattenlauf das Feld genau
    so haelt wie das echte Sprechen es setzen wuerde."""
    hf = engine.harmonie_feld
    ziel = dict(hf)
    if decision.get("increase_harmony"):
        ziel["global_harmonie"] = _klammer(ziel["global_harmonie"] + 0.01)
    if decision.get("decrease_harmony"):
        ziel["global_harmonie"] = _klammer(ziel["global_harmonie"] - 0.01)
    if decision.get("increase_drift"):
        ziel["global_drift"] = _klammer(ziel["global_drift"] + 0.01)
    if decision.get("decrease_drift"):
        ziel["global_drift"] = _klammer(ziel["global_drift"] - 0.01)
    if decision.get("inject_noise"):
        ziel["stoerimpulse"] = _klammer(ziel["stoerimpulse"] + 0.02)
    if decision.get("calm_noise"):
        ziel["stoerimpulse"] = _klammer(ziel["stoerimpulse"] - 0.01)
    return ziel


def _gericht(engine, decision):
    """Der Schattenlauf: None, wenn kein Gericht im Haus oder abgestellt.
    Sonst das Urteil {annahme, harmonie_delta, drift_delta, ...}."""
    global _schatten_gewarnt
    if not EML_SCHATTEN:
        return None
    try:
        from Schatten import simuliere
    except ImportError:
        if not _schatten_gewarnt:
            _schatten_gewarnt = True
            print("[EML] Kein Schatten im Haus - das Wort wirkt ohne Gericht.")
        return None
    ziel = _ziel_feld(engine, decision)
    if ziel == engine.harmonie_feld:
        return None                    # leeres Wort - nichts zu richten
    patch = lambda w: [w.harmonie_feld.update(ziel)]
    return simuliere(engine, patch=patch)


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


# ============================================================
#  MITGEHEN VOR FUEHREN (Schicht 13, hart)
#  Pacing, angepasst: die Welt prueft, OB sie ein Wort ueberhaupt
#  traegt - BEVOR der Schattenlauf fragt, WOHIN es fuehrt. Was die
#  Welt nicht traegt, wird verweigert, nicht gedrosselt: das Log
#  zeigt ein klares Nein, der Weltzustand bleibt unberuehrt.
# ============================================================

def _pacing(engine, decision):
    """None, wenn die Welt das Wort traegt - sonst der Grund des Nein."""
    hf = engine.harmonie_feld
    if decision.get("calm_noise") and hf.get("global_drift", 0) <= 0.0:
        return "nichts zu beruhigen - die Welt traegt keinen Fluss"
    if decision.get("inject_noise"):
        zellen = getattr(engine, "zellen", None) or []
        if zellen:
            energie = sum(z.energy for z in zellen) / len(zellen)
            if energie < ENERGIE_LOW_UNTER:
                return (f"die Welt ist hungrig (Energie {energie:.2f} < "
                        f"{ENERGIE_LOW_UNTER}) - kein Funke")
    return None


def apply(engine, decision):
    if not _erlaubnis(engine):
        return False

    # Das Mitgehen: traegt die Welt dieses Wort ueberhaupt?
    grund = _pacing(engine, decision)
    if grund is not None:
        _loggen(EML_KANAL, "pacing_verweigert", erlaubt=False)
        print(f"[EML] Das Mitgehen verweigert: {grund}.")
        return False

    # Das innere Gericht: das Wort wird simuliert, bevor es wirkt
    urteil = _gericht(engine, decision)
    if urteil is not None and not urteil["annahme"]:
        _loggen(EML_KANAL, "schatten_verweigert", erlaubt=False)
        print(f"[EML] Der Schatten widerraet (Harmonie {urteil['harmonie_delta']:+.3f}, "
              f"Drift {urteil['drift_delta']:+.3f}) - das Wort verweigert sich selbst.")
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

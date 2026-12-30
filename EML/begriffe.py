# EML/begriffe.py
#
# Die Nomen der Sprache (Schicht 13): die Schalen tragen Worte.
# Zwei Schichten, wie der Interactor entschied:
#   1. Grundwort - aus der Genesis-Farbe abgeleitet (12er-Farbrad +
#      Fraktal-Tiefe, z.B. "GRUEN-f5"). Gleiche Genesis = gleiches Wort,
#      ueberall und immer. Messbar, reproduzierbar, niemand kann umtaufen.
#   2. Taufname - der Interactor spricht ihn zu, durchs Gate (TAUFE_KANAL).
#      Namen sind Vertraege, nicht Ableitungen. Jede Taufe steht im Gate-Log.
# Das Wort der Schale ist der Taufname, wenn getauft, sonst das Grundwort.
#
# Der Anker (neuro-linguistic, angepasst): wird das Wort einer Schale
# gesprochen, antwortet die Schale. Ein Anker ist hier kein Reiz-Reflex,
# sondern ein Namen-Vertrag - die Schale sagt Ja zu ihrem Wort.

try:
    from .verben import _farb_name
except ImportError:                       # flacher Import (Welt-Kontext)
    try:
        from verben import _farb_name
    except ImportError:
        def _farb_name(hue):
            return f"HUE{int(hue)}"


# ============================================================
#  DAS NOMEN - abgeleitet oder getauft
# ============================================================

def grundwort(genesis):
    """Das Grundwort einer Schale: aus der Genesis-Farbe abgeleitet."""
    if not genesis:
        return None
    if genesis.get("wort"):
        return genesis["wort"]
    hue = genesis.get("hue", 0.0)
    fraktal = genesis.get("fraktal", 0)
    return f"{_farb_name(hue)}·f{fraktal}"


def wort_der_schale(huelle):
    """Das Wort, mit dem die Schale angesprochen wird: Taufname, wenn
    getauft, sonst Grundwort. Die Welt kennt ihre eigenen Namen."""
    if hasattr(huelle, "wort"):
        return huelle.wort()
    return grundwort(getattr(huelle, "genesis", None))


def schalen(engine):
    """Alle Schalen mit Genesis - die Ordner der Welt."""
    out = []
    for c in getattr(engine, "cluster", []) or []:
        h = getattr(c, "huelle", None)
        if h is not None and getattr(h, "genesis", None):
            out.append(h)
    return out


# ============================================================
#  NENN - das Nomen lesen (Sinnen, gateless)
# ============================================================

def nenn(engine, wort=None):
    """Sinnen: die Nomen der Welt. Ohne Wort: das Verzeichnis (alle
    Schalen-Namen). Mit Wort: die Schale, die auf das Wort antwortet -
    der Anker; niemand antwortet, dann ist das Wort leer."""
    alle = schalen(engine)

    if wort is not None:
        treffer = [h for h in alle if wort_der_schale(h) == wort]
        if not treffer:
            return {"wort": wort, "gehoert": False, "schalen": len(alle),
                    "antwort": "niemand traegt dieses Wort"}
        h = treffer[0]
        g = h.genesis
        return {
            "wort": wort,
            "gehoert": True,
            "grundwort": grundwort(g),
            "getauft": bool(g.get("taufname")),
            "hue": round(g.get("hue", 0.0), 1),
            "fraktal": g.get("fraktal", 0),
            "geburt_schritt": g.get("schritt", 0),
            "stufe": getattr(h, "stufe", 0),
            "antwort": "die Schale sagt Ja zu ihrem Wort",
        }

    # Das Verzeichnis: alle Nomen, getaufte zuerst erkennbar
    namen = {}
    getaufte = 0
    for h in alle:
        w = wort_der_schale(h)
        namen[w] = namen.get(w, 0) + 1
        if (h.genesis or {}).get("taufname"):
            getaufte += 1
    beispiel = sorted(namen.items())[:5]
    return {
        "schalen": len(alle),
        "namen": len(namen),
        "getaufte": getaufte,
        "beispiel": [f"{w} x{n}" for w, n in beispiel],
    }


# ============================================================
#  DIE TAUFE - Namen sind Vertraege (Wirk, durchs Gate)
# ============================================================

def taufen(engine, wort, name):
    """Wirk: der Interactor tauft eine Schale um. Die Schale selbst wacht
    (Huelle.taufen, Gate TAUFE_KANAL) - die Sprache haelt nur die Rede."""
    treffer = [h for h in schalen(engine) if wort_der_schale(h) == wort]
    if not treffer:
        print(f"[EML] Niemand antwortet auf '{wort}' - niemand wird getauft.")
        return False
    return treffer[0].taufen(name)

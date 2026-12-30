# EML/absatz.py
#
# Der Absatz (Schicht 13): Programme leben in der Welt. Ein Programm ist
# eine Folge von Verben unter einem Wort - der Interactor spricht es ein-
# mal (durchs Gate), und die Welt erinnert es: sie kann es wiederholen
# und traegt es im Gedaechtnis weiter (wie die Genesis).
#
# Natural Language Programming, minimal: kein Interpreter, keine
# Variablen, keine Schleifen - nur Woerter in Ordnung, jedes Wirken
# laeuft einzeln durchs Gericht. Das Programm ist ein Absatz, kein Gesetz.
#
# Sinnen: programme_lesen zeigt, was die Welt erinnert.
# Wirk:   programm_definieren (speichern) und programm_fuehren (sprechen).

try:
    from .operators import _erlaubnis, _loggen
except ImportError:                       # flacher Import (Welt-Kontext)
    try:
        from operators import _erlaubnis, _loggen
    except ImportError:
        def _erlaubnis(engine):
            return False
        def _loggen(kanal, ereignis, erlaubt=False):
            pass


# ============================================================
#  DEFINIEREN - das Programm wird in der Welt gespeichert
# ============================================================

def programm_definieren(engine, wort, folge):
    """Wirk (durchs Gate): ein Wort bekommt eine Folge von Verben.
    Das Programm wohnt fortan in der Welt (engine.programme) und wandert
    mit dem Gedaechtnis."""
    if not isinstance(wort, str) or not wort.strip() or not folge:
        return False
    if not _erlaubnis(engine):
        return False
    prog = getattr(engine, "programme", None)
    if prog is None:
        prog = engine.programme = {}
    prog[wort.strip()] = [str(v) for v in folge]
    _loggen("eml-sprache", "programm_definiert", erlaubt=True)
    print(f"[EML] Programm '{wort}' wohnt jetzt in der Welt: "
          f"{' -> '.join(prog[wort.strip()])}")
    return True


# ============================================================
#  FUEHREN - die Welt spricht ihr eigenes Programm
# ============================================================

def programm_fuehren(engine, wort):
    """Wirk: die Folge des Programms wird gesprochen - Sinnen-Verben
    gateless, Wirk-Verben einzeln durchs Gericht. Die Welt erinnert,
    was sie einmal gehoert hat."""
    prog = getattr(engine, "programme", {}) or {}
    folge = prog.get(wort)
    if folge is None:
        print(f"[EML] Die Welt traegt kein Programm '{wort}'.")
        return None
    try:
        from .verben import fuehre
    except ImportError:
        from verben import fuehre
    ergebnisse = []
    for verb in folge:
        ergebnisse.append({"verb": verb, "ergebnis": fuehre(engine, verb)})
    _loggen("eml-sprache", "programm_gesprochen", erlaubt=True)
    return {"programm": wort, "schritte": list(folge), "ergebnisse": ergebnisse}


# ============================================================
#  LESEN - was die Welt erinnert (Sinnen, gateless)
# ============================================================

def programme_lesen(engine):
    """Sinnen: die Programme, die in der Welt wohnen."""
    prog = getattr(engine, "programme", {}) or {}
    return {"programme": {w: list(f) for w, f in prog.items()},
            "anzahl": len(prog)}

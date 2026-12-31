# EML/world_view.py
#
# Liest den relevanten Zustand aus der Colorverse-Engine (saturings.py)
# und den Himmel der Schalen aus dem Huellen-Archiv (Schicht 10).
import json
import os


def _welt_pfad():
    """Der Boden, auf dem die echte Welt wohnt (Verzeichnis der engine.py)."""
    try:
        import engine
        return os.path.dirname(os.path.abspath(engine.__file__))
    except Exception:
        return os.getcwd()


def _himmel_datei():
    """Wo der Himmel haengt: neben der Welt, sonst im gemeinsamen Boden
    (cwd). Wo mehrere Welten denselben Boden teilen, teilen sie den
    selben Himmel."""
    for basis in (_welt_pfad(), os.getcwd()):
        pfad = os.path.join(basis, "huellen_archiv.jsonl")
        if os.path.exists(pfad):
            return pfad
    return os.path.join(_welt_pfad(), "huellen_archiv.jsonl")


def lese_himmel():
    """Sinnen (gateless): den Himmel der Schalen lesen - die JSONL des
    Huellen-Archivs neben der Welt. Unlesbare Zeilen verwehen, wie
    ueberall im Archiv. Lesen braucht kein Wort - das Archiv ist
    oeffentlich, anonym und haengt nur Farben und Geschichte an."""
    himmel_datei = _himmel_datei()
    if not os.path.exists(himmel_datei):
        return []
    eintraege = []
    try:
        with open(himmel_datei, "r", encoding="utf-8") as f:
            for zeile in f:
                try:
                    eintraege.append(json.loads(zeile))
                except ValueError:
                    continue          # verweht - wie in der Welt selbst
    except OSError:
        return []
    return eintraege


def read_world(engine):
    sphere = engine.spheren[0] if engine.spheren else None
    meta = engine.metasphere if hasattr(engine, "metasphere") else None
    uni = engine.universe if hasattr(engine, "universe") else None

    zustand = {
        "sphere": {
            "hue": getattr(sphere, "hue_avg", None) if sphere else None,
            "sat": getattr(sphere, "sat_avg", None) if sphere else None,
            "bri": getattr(sphere, "bri_avg", None) if sphere else None,
            "energy": getattr(sphere, "energy_avg", None) if sphere else None,
            "harmonie": getattr(sphere, "harmonie_avg", None) if sphere else None,
            "drift": getattr(sphere, "drift_avg", None) if sphere else None,
        },
        "meta": {
            "hue": getattr(meta, "hue_avg", None) if meta else None,
            "sat": getattr(meta, "sat_avg", None) if meta else None,
            "bri": getattr(meta, "bri_avg", None) if meta else None,
            "energy": getattr(meta, "energy_avg", None) if meta else None,
            "harmonie": getattr(meta, "harmonie_avg", None) if meta else None,
            "drift": getattr(meta, "drift_avg", None) if meta else None,
        },
        "universe": {
            "harmonie": getattr(uni, "harmonie", None) if uni else None,
            "drift": getattr(uni, "drift", None) if uni else None,
            "energy": getattr(uni, "energy", None) if uni else None,
            "modus": getattr(uni, "modus", None) if uni else None,
        },
        "harmonie_feld": dict(getattr(engine, "harmonie_feld", {}) or {}),
    }

    # Die Schalen (Schicht 9): Farben und Fraktal der Entstehung, Reife,
    # Braeuche und die offene Frage nach Funktionsaenderung
    huellen = []
    for c in getattr(engine, "cluster", []) or []:
        h = getattr(c, "huelle", None)
        g = getattr(h, "genesis", None)
        if h is None or not g:
            continue
        huellen.append({
            "hue": g.get("hue"),
            "fraktal": g.get("fraktal"),
            "stufe": getattr(h, "stufe", 0),
            "braeuche": getattr(h, "braeche", 0),
            "frage_offen": bool(getattr(h, "gefragt", False) and not getattr(h, "geaendert", False)),
        })
    zustand["huellen"] = huellen

    # Der Himmel (Schicht 10): was andere Welten in das Archiv haengten
    eintraege = lese_himmel()
    konsens = 2
    try:
        from config import ARCHIV_KONSENS
        konsens = ARCHIV_KONSENS
    except Exception:
        pass
    zustand["himmel"] = {
        "urspruenge": len(eintraege),
        "bestaetigt": sum(1 for e in eintraege if e.get("stimmen", 0) >= konsens),
        "fraktale": sorted({e.get("genesis", {}).get("fraktal") for e in eintraege
                            if e.get("genesis", {}).get("fraktal") is not None}),
    }
    return zustand

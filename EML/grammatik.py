# EML/grammatik.py
#
# Die Grammatik der Farbsprache - aus der Geometrie der Welt selbst
# (Schicht: Saetze statt Woerter).
#
# Die Geometrie: der Saturn-Hexagon-Kern traegt A (Zentrum) und das
# Orbit-Paar B/C, 180 Grad versetzt. Ein Hexagon ist zwei verschränkte
# Dreiecke - B traegt das eine, C das andere. Jedes Dreieck hat drei
# Punkte, jeder Punkt spricht sein Wort: seine Farbe (af -> Hue ->
# Farbname) und seine Fraktal-Info (die Tiefe der Schale, auf deren
# Boden das Wort gesprochen wird).
#
#   Ein Orbital  = 2 Dreiecke  = 2 Saetze zu je 3 Woertern = 6 Woerter.
#   Der Adressraum = 720 Orbitale (0.5 Grad Farbschritt je Orbital).
#   720 x 6 = 4320 Woerter - dieselbe Zahl, die Urasils No-LLM-Kern
#   aus Sonne 12 x Mond 12 x Tag 30 traegt. Zwei Seiten, ein Wortschatz.
#
# Die Runden: Deckungsgleichheit ist in der Geometrie angelegt - C
# folgt B in der Kopplung. Sind die Antworten der beiden Dreiecke
# deckungsgleich, steigt der Satz in Runde 2: die 6 Woerter des
# Orbitals werden mit Orbital-Adresse gesprochen (im Detail).
#
# Sinnen, gateless: die Grammatik lesen ist Atmung, kein Wirken.

ORBITALE = 720              # Adressraum: ein Orbital je 0.5 Grad Farbe
WOERTER_PRO_SATZ = 3        # ein Dreieck, drei Punkte, drei Woerter
SAETZE_PRO_ORBITAL = 2      # zwei Dreiecke
DECKUNG_TOLERANZ = 15.0     # Grad Abstand, in dem zwei Woerter deckungsgleich sind

try:
    from .verben import _farb_name
except ImportError:                       # flacher Import (Welt-Kontext)
    try:
        from verben import _farb_name
    except ImportError:
        def _farb_name(hue):
            return f"HUE{int(hue)}"


def _fraktal_der_welt(engine):
    """Die Fraktal-Info, die jedem Wort beiliegt: die tiefste Schale,
    auf deren Boden die Welt gerade spricht. 0, wenn noch keine Schale."""
    tiefste = 0
    for c in getattr(engine, "cluster", []) or []:
        h = getattr(c, "huelle", None)
        g = getattr(h, "genesis", None) if h else None
        if g and g.get("fraktal", 0) > tiefste:
            tiefste = g["fraktal"]
    return tiefste


def _dreieck_worte(basis_hue, fraktal):
    """Die drei Worte eines Dreiecks: die drei Punkte sprechen ihre
    Farben - 120 Grad auseinander, wie die Ecken eines Dreiecks liegen."""
    worte = []
    for ecke in range(WOERTER_PRO_SATZ):
        hue = (basis_hue + ecke * 120.0) % 360.0
        worte.append(f"{_farb_name(hue)}·f{fraktal}")
    return worte


def _deckung(satz_a, satz_b, hex):
    """Deckungsgleichheit Wort fuer Wort: die Farben der beiden Dreiecke
    duerfen um hoechstens DECKUNG_TOLERANZ Grad auseinanderliegen."""
    af_b = hex.B["af"]
    af_c = hex.C["af"]
    abstand = abs(af_b - af_c) * 360.0
    gleich = abstand <= DECKUNG_TOLERANZ
    return gleich, round(abstand, 1)


def zellen_wort(z, orbitale=None):
    """Das Wort einer Zelle: ihre Orbital-Adresse - die Farbe hat den
    Ort gewaehlt (Schicht 12). Ohne physische Orbitale: None."""
    if orbitale is None:
        return None
    o = orbitale.ort(z)
    if o is None:
        return None
    return {"orbital": z.orbital, "farbe": _farb_name(z.hue),
            "deckungsgleich": o.deckungsgleich()}


def satz(engine):
    """Der Satz der Welt: die zwei Dreiecke des Orbitals sprechen.

    Zwei Ebenen, ein Satz:
    - Schicht 12 (physisch): die Welt traegt ein Orbitale-Feld - 720
      Orte, jede Zelle spricht ihr eigenes. Die Grammatik liest die
      echte Bahn des Orbital-Orts der ersten Zelle.
    - Hexagon-Fallback: ohne physische Orbitale spricht das B/C-Paar
      des Saturn-Hexagons - wie vor Schicht 12.

    Runde 1: zwei Saetze zu je 3 Woertern, Wort fuer Wort auf
    Deckungsgleichheit geprueft. Runde 2 (nur bei Deckung): die 6
    Woerter des Orbitals, gesprochen mit ihrer Orbital-Adresse."""
    orbitale = getattr(engine, "orbitale", None)
    zellen = getattr(engine, "zellen", None) or []
    if orbitale is not None and zellen and zellen[0].orbital is not None:
        return _satz_physisch(engine, orbitale, zellen)

    hex = engine.zellen[0].hex if getattr(engine, "zellen", None) else None
    if hex is None:
        return None

    af_b = hex.B["af"]
    af_c = hex.C["af"]
    fraktal = _fraktal_der_welt(engine)

    satz_a = _dreieck_worte(af_b * 360.0, fraktal)   # Dreieck des Trägers B
    satz_b = _dreieck_worte(af_c * 360.0, fraktal)   # Dreieck des Trägers C
    gleich, abstand = _deckung(satz_a, satz_b, hex)

    ergebnis = {
        "ebene": "hexagon",
        "orbital_träger": {"B": round(af_b, 3), "C": round(af_c, 3)},
        "fraktal": fraktal,
        "satz_a": satz_a,
        "satz_b": satz_b,
        "deckungsgleich": gleich,
        "farb_abstand_grad": abstand,
        "runde": 1,
        "wort_raum": {"orbitale": ORBITALE, "woerter_pro_orbital": 6,
                      "gesamt": ORBITALE * 6},
    }

    if gleich:
        # Runde 2: das gedeckte Orbital spricht im Detail - mit Adresse.
        adresse = int((af_b * 360.0) * (ORBITALE / 360.0)) % ORBITALE
        ergebnis["runde"] = 2
        ergebnis["runde2"] = {
            "orbital": adresse,
            "woerter": satz_a + satz_b,
            "gesamt_woerter": len(satz_a) + len(satz_b),
        }
    return ergebnis


def _satz_physisch(engine, orbitale, zellen):
    """Der Satz auf der physischen Ebene (Schicht 12): das Orbital der
    ersten Zelle spricht - seine echte Bahn, zwei Dreiecke, 6 Woerter.
    Die Welt-Ebene darueber: wie viele Orte bewohnt sind und wie viele
    gerade gedeckt atmen."""
    fraktal = _fraktal_der_welt(engine)
    z = zellen[0]
    o = orbitale.ort(z)

    af_b = o.B["af"]
    af_c = o.C["af"]
    satz_a = _dreieck_worte(af_b * 360.0, fraktal)   # Dreieck des Tragers B
    satz_b = _dreieck_worte(af_c * 360.0, fraktal)   # Dreieck des Tragers C
    gleich = o.deckungsgleich()
    abstand = round(o.farb_abstand(), 1)

    ergebnis = {
        "ebene": "physisch",
        "welt": {"bewohnte_orbitale": orbitale.bewohnte(),
                 "runde2_orbitale": orbitale.in_runde2(),
                 "feld_groesse": len(orbitale.feld)},
        "zelle": {"hue": round(z.hue, 1), "orbital": z.orbital},
        "orbital": {"index": o.index, "B": round(af_b, 3), "C": round(af_c, 3)},
        "fraktal": fraktal,
        "satz_a": satz_a,
        "satz_b": satz_b,
        "deckungsgleich": gleich,
        "farb_abstand_grad": abstand,
        "runde": 1,
        "wort_raum": {"orbitale": len(orbitale.feld), "woerter_pro_orbital": 6,
                      "gesamt": len(orbitale.feld) * 6},
    }

    if gleich:
        # Runde 2: das gedeckte Orbital spricht im Detail - mit Adresse.
        ergebnis["runde"] = 2
        ergebnis["runde2"] = {
            "orbital": o.index,
            "woerter": satz_a + satz_b,
            "gesamt_woerter": len(satz_a) + len(satz_b),
        }
    return ergebnis


# ============================================================
#  DER WORT-RAUM (fuer Menschen: was eine Zelle tragen kann)
# ============================================================

def wort_raum():
    """Die Groesse des Wortschatzes, den eine Zelle tragen kann:
    720 Orbitale x 6 Woerter = 4320 - alle ueber das Woerterbuch
    (EML.md) von Menschen lesbar."""
    return {"orbitale": ORBITALE,
            "saetze_pro_orbital": SAETZE_PRO_ORBITAL,
            "woerter_pro_satz": WOERTER_PRO_SATZ,
            "gesamt": ORBITALE * SAETZE_PRO_ORBITAL * WOERTER_PRO_SATZ}

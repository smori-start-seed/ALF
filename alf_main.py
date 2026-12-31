# alf_main.py

import os
import sys
import time

# ============================================================
#  WEG ZUR WELT - das echte Colorverse (kein Schnappschuss)
#  Reihenfolge: eingecheckte Kopie, Nachbar-Klon, Arbeitskopie
# ============================================================

_HIER = os.path.dirname(os.path.abspath(__file__))
for _kandidat in (
    os.path.join(_HIER, "Colorverse"),
    os.path.join(_HIER, "..", "Colorverse"),
    os.path.join(_HIER, "..", "github__smori-start-seed__Colorverse"),
):
    if os.path.exists(os.path.join(_kandidat, "engine.py")):
        _welt = os.path.abspath(_kandidat)
        if _welt not in sys.path:
            sys.path.insert(0, _welt)
        print(f"[ALF] Die Welt lebt unter {_welt}")
        break
else:
    raise RuntimeError("[ALF] Kein Colorverse gefunden - Klone es als Nachbar.")

# Der Kern von Urasil spricht flach (from identity import ...)
# - sein Verzeichnis gehoert ebenfalls auf den Weg.
_urasil_kern = os.path.join(_HIER, "Urasil_light", "core")
if os.path.isdir(_urasil_kern) and _urasil_kern not in sys.path:
    sys.path.append(_urasil_kern)

from engine import Engine
from saturings import build_world
from EML import apply
from EML.verben import fuehre
from Urasil_light.core.alf_bridge import UrasilAgent


def alf_loop(steps=500, delay=0.05):
    engine = Engine()
    build_world(engine)

    agent = UrasilAgent()

    for step in range(steps):
        # 1. Welt weiterentwickeln
        engine.step()
        if hasattr(engine, "universe"):
            engine.universe.update()

        # 2. Urasil hoert (resonate - sein Sinnen-Verb)
        meaning = fuehre(engine, "resonate")

        # 3. Urasil entscheiden lassen
        decision = agent.decide(meaning)

        # 4. Entscheidung zuruecksprechen: die groben Worte als Verben,
        #    der feine Korn als Impuls - beides durchs Gate
        if decision.get("inject_noise"):
            gesprochen = fuehre(engine, "spark", decision)
        elif decision.get("calm_noise") or decision.get("decrease_drift"):
            gesprochen = fuehre(engine, "flow", decision)
        else:
            gesprochen = apply(engine, decision)

        # 5. Atmung: Erzaehlung, Puls und Farbe alle 20 Schritte
        if step % 20 == 0:
            lied = fuehre(engine, "song")
            puls = fuehre(engine, "pulse")
            ton = fuehre(engine, "farbe")
            print(f"[STEP {step}] song={lied} pulse={puls} farbe={ton}")
            print(f"           meaning={meaning} decision={decision} gesprochen={gesprochen}")

        time.sleep(delay)


if __name__ == "__main__":
    alf_loop(steps=200, delay=0.05)

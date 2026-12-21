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
from EML import read_world, interpret, apply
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

        # 2. Weltzustand lesen
        world_state = read_world(engine)

        # 3. Bedeutung erzeugen (EML)
        meaning = interpret(world_state)

        # 4. Urasil entscheiden lassen
        decision = agent.decide(meaning)

        # 5. Entscheidung in die Welt zurückspeisen
        apply(engine, decision)

        # 6. (optional) Debug / Logging
        if step % 20 == 0:
            print(f"[STEP {step}] meaning={meaning} decision={decision}")

        time.sleep(delay)


if __name__ == "__main__":
    alf_loop(steps=200, delay=0.05)


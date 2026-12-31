import contextlib
import importlib
import io
import os
import sys
from pathlib import Path
from types import SimpleNamespace


def repository(name, fallback):
    path = Path(os.environ.get(name, fallback)).resolve()
    if not path.is_dir():
        raise SystemExit(f"Repository fehlt: {path}")
    return path


def main():
    alf_root = repository("ALF_ROOT", Path(__file__).resolve().parents[1])
    colorverse_root = repository("COLORVERSE_ROOT", alf_root.parent / "Colorverse")
    urasil_root = repository("URASIL_ROOT", alf_root.parent / "Urasil_light")
    abraxos_root = repository("ABRAXOS_ROOT", alf_root.parent / "Abraxos")

    sys.path.insert(0, str(abraxos_root))
    config = importlib.import_module("config")
    config.WORLD_SIZE = 12
    for root in (colorverse_root, alf_root, urasil_root):
        if str(root) not in sys.path:
            sys.path.append(str(root))

    engine_module = importlib.import_module("engine")
    saturings = importlib.import_module("saturings")
    welt = engine_module.Engine()
    with contextlib.redirect_stdout(io.StringIO()):
        saturings.build_world(welt)

    assert welt.zellen and welt.spheren
    sphere = welt.spheren[0]
    sphere.harmonie_avg = 0.2
    sphere.drift_avg = 0.5
    sphere.energy_avg = 0.1
    welt.universe.modus = "chaotisch"
    welt.harmonie_feld["global_drift"] = 0.4
    for zelle in welt.zellen:
        zelle.energy = 0.8

    eml = importlib.import_module("EML")
    verben = importlib.import_module("EML.verben")
    schema = importlib.import_module("EML.schema")
    with contextlib.redirect_stdout(io.StringIO()):
        bedeutung = verben.fuehre(welt, "resonate")
    assert schema.REQUIRED_MEANING_FIELDS <= bedeutung.keys()
    assert bedeutung["chaos"]
    assert bedeutung["drift_hoch"]
    assert bedeutung["energie_low"]

    core = importlib.import_module("core")
    zyklus_modul = importlib.import_module("core.zyklus")
    interpretation_modul = importlib.import_module("core.interpretation")
    seed_modul = importlib.import_module("core.seed")
    silky_modul = importlib.import_module("core.silky_edge")
    rueckmeldung_modul = importlib.import_module("core.rueckmeldung")
    identitaet = SimpleNamespace(data={
        "zyklus": {"sonne": 0, "mond": 0, "tag": 0},
        "erfahrung": [],
        "reflexion": [],
        "letzte_korrektur": "ok",
    })
    zyklus = zyklus_modul.Zyklus(identitaet.data)
    deutung = interpretation_modul.Interpretation(identitaet, zyklus).verarbeite(str(bedeutung))
    roh = seed_modul.Seed(identitaet, zyklus).generiere(deutung)
    antwort = silky_modul.SilkyEdge(identitaet, zyklus).veredeln(roh, deutung)
    rueckmeldung_modul.Rueckmeldung(identitaet, zyklus).verarbeite(antwort)
    assert isinstance(antwort, str) and antwort.strip()

    decision = {}
    if bedeutung["chaos"]:
        decision.update({"increase_harmony": True, "calm_noise": True})
    if bedeutung["drift_hoch"]:
        decision["decrease_drift"] = True
    if bedeutung["energie_low"]:
        decision["inject_noise"] = True
    assert decision and set(decision) <= schema.ACTION_FIELDS

    operators = importlib.import_module("EML.operators")
    operators.GATE_LEBT = True
    operators.darf = lambda *args, **kwargs: True
    operators._loggen = lambda *args, **kwargs: None
    operators.EML_SCHATTEN = False
    vorher = dict(welt.harmonie_feld)
    with contextlib.redirect_stdout(io.StringIO()):
        wirken = verben.fuehre(welt, "spark", decision)
    assert wirken is True
    assert welt.harmonie_feld != vorher

    keim = importlib.import_module("Keim")
    assert callable(keim.keimen)
    assert Path(engine_module.__file__).resolve().is_relative_to(colorverse_root)
    assert Path(core.__file__).resolve().is_relative_to(urasil_root)
    assert Path(eml.__file__).resolve().is_relative_to(alf_root)
    assert Path(keim.__file__).resolve().is_relative_to(abraxos_root)
    assert hasattr(config, "BOOT_ORDNER")

    print("E2E GRÜN: Abraxos -> Colorverse -> ALF EML -> Urasil_light -> EML-Aktion")
    print(f"Colorverse: {Path(engine_module.__file__).resolve()}")
    print(f"Urasil_light: {Path(core.__file__).resolve()}")
    print(f"ALF: {Path(eml.__file__).resolve()}")
    print(f"Abraxos: {Path(keim.__file__).resolve()}")
    print(f"Decision: {decision}")


if __name__ == "__main__":
    main()

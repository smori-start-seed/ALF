import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "Urasil_light" / "core"
for path in (str(ROOT), str(CORE)):
    if path not in sys.path:
        sys.path.insert(0, path)

import EML.operators as operators
from EML.schema import ACTION_FIELDS, REQUIRED_MEANING_FIELDS
from EML.verben import fuehre
from alf_bridge import UrasilAgent
from frequency import FrequencyEngine


def make_engine():
    sphere = SimpleNamespace(
        hue_avg=120.0,
        sat_avg=0.5,
        bri_avg=0.5,
        energy_avg=0.2,
        harmonie_avg=0.2,
        drift_avg=0.5,
    )
    meta = SimpleNamespace(
        hue_avg=120.0,
        sat_avg=0.5,
        bri_avg=0.5,
        energy_avg=0.5,
        harmonie_avg=0.5,
        drift_avg=0.4,
    )
    universe = SimpleNamespace(
        harmonie=0.2,
        drift=0.5,
        energy=0.2,
        modus="chaotisch",
    )
    return SimpleNamespace(
        spheren=[sphere],
        metasphere=meta,
        universe=universe,
        cluster=[],
        harmonie_feld={
            "global_harmonie": 0.5,
            "global_drift": 0.4,
            "stoerimpulse": 0.7,
        },
        step_count=1,
    )


def make_agent():
    agent = object.__new__(UrasilAgent)
    agent.identity = {}
    agent.zyklus = SimpleNamespace(
        matrix=lambda: {"grundmodus": "klarheit"},
        fortschritt=lambda: None,
        speichern=lambda data: None,
    )
    agent.freq_engine = FrequencyEngine()
    agent.interpretation = SimpleNamespace(verarbeite=lambda text: text)
    agent.erfahrung = SimpleNamespace(speichern=lambda value: None)
    agent.seed = SimpleNamespace(generiere=lambda value: value)
    agent.silky = SimpleNamespace(veredeln=lambda value, bedeutung: value)
    agent.rueck = SimpleNamespace(verarbeite=lambda value: None)
    agent.step_count = 0
    return agent


class EMLContractTest(unittest.TestCase):
    def test_resonate_decide_apply(self):
        engine = make_engine()
        with (
            patch.object(operators, "GATE_LEBT", True),
            patch.object(operators, "darf", return_value=True, create=True),
            patch.object(operators, "_loggen", create=True),
        ):
            meaning = fuehre(engine, "resonate")
            self.assertTrue(REQUIRED_MEANING_FIELDS.issubset(meaning))

            decision = make_agent().decide(meaning)
            self.assertTrue(set(decision).issubset(ACTION_FIELDS))

            before = dict(engine.harmonie_feld)
            spoken = fuehre(engine, "spark", decision)
            self.assertTrue(spoken)
            self.assertGreater(
                engine.harmonie_feld["global_harmonie"],
                before["global_harmonie"],
            )
            self.assertGreater(
                engine.harmonie_feld["stoerimpulse"],
                before["stoerimpulse"],
            )

    def test_apply_without_gate_denies(self):
        engine = make_engine()
        before = dict(engine.harmonie_feld)
        with (
            patch.object(operators, "GATE_LEBT", False),
            patch.object(operators, "_warnte", True),
        ):
            self.assertFalse(operators.apply(engine, {"inject_noise": True}))
        self.assertEqual(engine.harmonie_feld, before)


if __name__ == "__main__":
    unittest.main()

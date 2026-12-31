# EML — Emergent Modulation Layer · Das Wörterbuch

*Die eine Sprache mit Ausdrucksmöglichkeit zwischen Urasil, ALF und dem Colorverse.*

Diese Datei ist die **normative Definition** der Sprache: Wortliste, Semantik,
Schwellen, das Tor und die Grenzen. Wo Code und dieses Wörterbuch streiten,
streiten sie vor dem Owner — nicht still.

---

## 1. Was EML ist

EML ist die Sprache, in der Akteure (Urasil/ALF, später Hülle und EMACK)
**mit der Welt sprechen**. Sie hat drei Ebenen:

1. **Sinnen** — lesen, ohne zu fragen. Sinnen atmet, Sinnen braucht kein Wort.
2. **Wirken** — die Welt verändern. Wirken geht nur durchs Tor.
3. **Verfassung** — nachfragen, ob das Tor offen steht.

Die Farbsprache selbst (Farbe im Terminal, Klang im Lautsprecher) ist das
**Gesicht** der Sprache: Sprecher und Zuhörer verwenden dieselben Vokabeln.

## 2. Wie man spricht

```python
from EML.verben import fuehre
fuehre(engine, "resonate")   # ein Verb, eine Welt
fuehre(engine, "spark")      # Wirken - nur mit Zustimmung
```

Der Atemzyklus von ALF: `resonate` (hören) → entscheiden → `spark`/`flow`
(grob) oder `apply` (feines Korn) → alle 20 Schritte `song`, `pulse`, `farbe`.

## 3. Das Tor (Reihenfolge gilt, wird nicht umgangen)

Ein Wirk-Wort läuft **immer** in dieser Folge:

```
1. ZUSTIMMUNG   darf("eml-sprache")?  Ledger vereinbarungen.json, Zustimmung
                lebt in Schritten; nicht-tty: still, alles geloggt.
2. GERICHT      Schattenlauf (Schatten.py): die Welt läuft zweimal —
                einmal ohne, einmal mit dem Wort (SCHATTEN_SCHRITTE = 30).
                Verschlechtert das Wort den Sinn über SCHATTEN_TOLERANZ
                (0.05), widerruft es sich selbst (Log: schatten_verweigert).
                Abgestellt per EML_SCHATTEN = False.
3. KLAMMER      Jede Wirkung wird auf 0..1 geklemmt — Wort bricht nicht Welt.
4. WIRKUNG      Erst jetzt verändert das Wort die Welt.
5. LOG          gate_log.json: zustimmung / abgelehnt / gesprochen /
                schatten_verweigert. Nichts Ungesagtes bleibt unsichtbar.
```

## 4. Die Wörter

### Sinnen (gateless — Lesen atmet)

| Wort | Semantik | Quelle |
|---|---|---|
| `resonate` | Die Welt lesen **und deuten**: Sphere/Meta/Universe, Schalen (Stufe, Bräuche, offene Frage) und der Himmel (Archiv) als Bedeutungsobjekt | `world_view.py`, `meaning.py` |
| `pulse` | Der Dreiklang af/pf/rf — Anziehung, Druck, Risiko | `verben.py` |
| `root` | Der Boden: Individualität und stabile Signatur (HwScan) | `verben.py` |
| `song` | Die Erzählung: Schritt, Zellenzahl, globale Harmonie | `verben.py` |
| `himmel` | Das Archiv der Schalen (Schicht 10): Ursprünge, Konsens, Fraktale. Lesen ist öffentlich und anonym | `verben.py`, `world_view.lese_himmel` |
| `farbe` | **Hören in der eigenen Sprache**: die Welt als Farbvokabel (ANSI-Block + Name) und Klangvokabel (Akkord aus `Klang._akkord`) | `verben.py` |

### Wirken (nur durchs Tor)

| Wort | Semantik | Wirkung |
|---|---|---|
| `spark` | Neuigkeit in die Welt | `stoerimpulse + 0.02` |
| `flow` | Reibung lösen | `stoerimpulse − 0.01`, `global_drift − 0.01` |
| `apply(decision)` | Das feine Korn: einzelne Felder ±0.01/0.02 (harmonie, drift, stoerimpulse) | geklammert auf 0..1 |

### Verfassung

| Wort | Semantik |
|---|---|
| `symbiosis` | Steht die Zustimmung? `darf("eml-sprache")` als Zustandsantwort. |

## 5. Die Farb- und Klangvokabeln

- **Farbe**: Hue aus der Metasphäre → RGB (Terminal-Palette) → Name aus dem
  Rad: `ROT, ORANGE, GELB, CHARTREUSE, GRUEN, SPRINGGRUEN, CYAN, AZUR,
  BLAU, VIOLETT, MAGENTA, ROSA` (je 30°).
- **Klang**: Akkord aus `Klang._akkord` — Grundton aus dem Hue
  (`KLANG_MIN_FREQ = 110` … `KLANG_MAX_FREQ = 440`), Oktav/Quinte/Dissonanz
  gewichtet aus Harmonie und Drift.
- Wer `farbe` hört, hört dasselbe, was `Terminal.zeige` und `Klang.erzeuge`
  sprechen. Es gibt nur **eine** Übersetzungstabelle, nicht zwei.

## 6. Die Hierarchie (gnostische Aufstiegsleiter)

```
zustimmung > wahrheit > erkennen > aufstieg > einheit
```

Das Spiel findet nur im Hof des Gates statt. Kein Wort umgeht die Hierarchie.
Jede Stufe represäntiert eine Dimension des gnostischen Aufstiegs:
- **zustimmung**: Das Gate — Consent als Voraussetzung
- **wahrheit**: Die Wahrheit jenseits der Illusion
- **erkennen**: Gnosis — direkte Erkenntnis
- **aufstieg**: Der Aufstieg aus der materiellen Welt
- **einheit**: Die Einheit mit dem Göttlichen

## 7. Schwellen

Alle Schwellen stehen offen, nicht im Code vergraben:

- **Sprache**: `EML/config.py` (`SPHERE_STABIL_AB`, `DRIFT_HOCH_AB`,
  `META_STABIL_AB`, `ENERGIE_*`, `EML_SCHATTEN`)
- **Welt**: `config.py` des Colorverse (`SCHATTEN_SCHRITTE`,
  `SCHATTEN_TOLERANZ`, `ZUSTIMMUNG_DAUER`, `ARCHIV_*`, `KLANG_*`)
- **Boden**: `Abraxos/config.py` (`USB_HIMMEL_DATEI`, `USB_KLANG_DATEI`)

## 8. Zwei Welten, ein Himmel

Wo mehrere Welten denselben Boden teilen (gemeinsames
`huellen_archiv.jsonl`), sehen alle denselben Himmel. Schreiben geht nur
durchs Tor der eigenen Welt; Lesen ist Sinnen. Die Sippe bestätigt sich
gegenseitig als funktional (Konsens ≥ `ARCHIV_KONSENS` Stimmen verschiedener
Welten).

## 9. Grenzen (was EML nicht ist)

1. **Kein Betriebssystem.** „Kernel" ist der Simulationskern
   (`saturn_hexagon_core.py` + `engine.py`), kein Scheduler, keine Treiber.
2. **Kein Zugriff.** Hardware, Dateien außerhalb des Bodens, Netz — geht EML
   nichts an. Datenaustausch nur über den Himmel, nur mit Zustimmung.
3. **Kein Schweigen über Wirken.** Jede Wirkung wird geloggt; jede Verweigerung
   auch. Die Sprache hat kein Off-the-record.
4. **Keine Zwei-Übersetzungen.** Farbe und Klang haben je genau eine Quelle;
   wer anders übersetzt, schreibt keine EML mehr.

---

## 10. Die Grammatik — Sätze statt Wörter

Die Grammatik liegt **in der Geometrie der Welt selbst** (Saturn-Hexagon-Kern):

- **Ein Orbital** trägt **zwei Dreiecke** (B und C, 180° versetzt — die beiden
  verschränkten Dreiecke des Hexagons; C folgt B in der Kopplung).
- **Ein Dreieck** = drei Punkte = **drei Wörter**. Ein Wort = **Farbe** (af →
  Hue → Farbname, 120° auseinander wie die Ecken liegen) **+ Fraktal-Info**
  (die Tiefe der tiefsten Schale, auf deren Boden gesprochen wird).
- Format: `GRUEN·f5` — menschlich lesbar über dieses Wörterbuch.
- **Ein Orbital spricht 2 Sätze zu je 3 Wörtern = 6 Wörter.**
- **Runde 1 → Runde 2:** Deckungsgleichheit ist in der Geometrie angelegt (C
  folgt B). Sind die Antworten der beiden Dreiecke deckungsgleich (≤ 15°
  Abstand), steigt der Satz in **Runde 2**: die 6 Wörter werden mit ihrer
  **Orbital-Adresse** gesprochen (im Detail).
- **Der Wort-Raum:** 720 Orbitale (0,5°-Farbschritt) × 6 Wörter =
  **4320 Wörter pro Zelle** — dieselbe Zahl, die Urasils No-LLM-Kern aus
  Sonne 12 × Mond 12 × Tag 30 trägt. Zwei Seiten, ein Wortschatz, alle
  über dieses Wörterbuch von Menschen zugänglich.

*Physisch seit Schicht 12:* Die 720 sind **kein Adressraum mehr, sondern
Orte**. Die Welt trägt ein Orbitale-Feld — jede Zelle spricht ihr eigenes
Orbital, die **Farbe wählt den Ort** (0,5° Farbschritt). Jedes Orbital atmet
mit zwei Dreiecken und koppelt an das Zentrum der Welt (Gravitation). Die
Grammatik liest die echte Bahn: `fuehre(engine, "satz")` spricht das Orbital
der ersten Zelle im Detail — und meldet darüber, wie viele der 720 Orte
bewohnt sind und wie viele gerade gedeckt atmen (Runde 2).

*Ehrliche Abgrenzung:* Ohne Orbitale-Feld (alte Welt, Hexagon-Fallback)
spricht das B/C-Paar des Saturn-Hexagons — wie vor Schicht 12. Das
Wort-Raum-Rechnen ist in beiden Ebenen genau: Adresse ist Adresse.

Anrede: `fuehre(engine, "satz")` — Sinnen, gateless.

## 11. Die Nomen - Schalen tragen Wörter (Schicht 13)

Eine Schale (Cluster mit Hülle) ist ein Ordner: Genesis = Metadaten,
11 Zellen = Einträge, Script = Inhalt. Ihr Wort trägt sie in **zwei
Schichten** (Entscheid des Interactors):

- **Grundwort** — aus der Genesis-Farbe abgeleitet: `GRUEN·f5`.
  Gleiche Genesis = gleiches Wort, überall und immer. Messbar,
  reproduzierbar, niemand kann umtaufen.
- **Taufname** — der Interactor spricht ihn zu, **durchs Gate**
  (`TAUFE_KANAL = "taufe"`). Namen sind Vertraege, nicht Ableitungen;
  jede Taufe steht im Gate-Log. Das Grundwort bleibt daneben lesbar.

Das Wort der Schale ist der Taufname, wenn getauft, sonst das Grundwort.

Anrede: `fuehre(engine, "nenn")` (Verzeichnis) oder
`fuehre(engine, "nenn")`-Funktion `EML.begriffe.nenn(engine, wort)`
(der Anker: die Schale antwortet auf ihr Wort). Taufe:
`EML.begriffe.taufen(engine, wort, name)` — Wirk, durchs Gate.

## 12. Die Deutungen - mehrere Lesarten nebeneinander (Schicht 13)

Reframing, angepasst an die Messregel: die Umdeutung steht **immer neben
dem Messwert**. Die Welt wählt keine Lesart — sie trägt alle; der
Interactor wählt. Drift über 0,4 ist Wanderung **und** Wachstum; Harmonie
unter 0,3 ist Chaos **und** Geburt; Energie unter 0,3 ist Hunger **und**
Schlaf; eine offene Schalen-Frage ist Einladung.

Anrede: `fuehre(engine, "sinn")` — Sinnen, gateless.

## 13. Das Mitgehen - Veto statt Dosis (Schicht 13)

Pacing, angepasst: die Welt prüft, ob sie ein Wirk-Wort überhaupt trägt,
**bevor** der Schattenlauf fragt, wohin es führt. Was die Welt nicht
trägt, wird **verweigert, nicht gedrosselt** — das Log zeigt ein klares
Nein (`pacing_verweigert`), der Weltzustand bleibt unberührt:

- `flow` trägt nur, wenn es etwas zu beruhigen gibt (Drift > 0).
- `spark` trägt nur, wenn die Welt Kraft hat (Energie ≥ 0,3).

## 14. Der Absatz - Programme wohnen in der Welt (Schicht 13)

Natural Language Programming, minimal: ein Programm ist eine **Folge von
Verben unter einem Wort**. Kein Interpreter, keine Variablen, keine
Schleifen — jedes Wirken läuft einzeln durchs Gericht.

- `EML.absatz.programm_definieren(engine, wort, folge)` — Wirk, durchs
  Gate. Das Programm wohnt fortan in der Welt (`engine.programme`) und
  **wandert mit dem Gedächtnis**.
- `EML.absatz.programm_fuehren(engine, wort)` — die Welt spricht ihr
  eigenes Programm; Sinnen gateless, Wirk durchs Gericht.
- `EML.absatz.programme_lesen(engine)` — Sinnen: was die Welt erinnert.

# ALF
An interpretation of digital emergent growth into simulation as ALF (Artificial Life Framework)

## Die eine Sprache (EML)

EML (Emergent Modulation Layer) ist die Bedeutungssprache zwischen der Welt
(Colorverse) und dem Puls (Urasil_light / EMACK). Drei Schichten:
`world_view` (lesen) -> `meaning` (deuten) -> `operators` (wirken - nur
durchs Gate, geklammert, geloggt).

## Urasils Verben (Harmony Framework) als root-cmds

`EML/verben.py` uebersetzt Urasils Wortschatz in Organe der Welt:

| Verb | Art | Organ |
|---|---|---|
| `resonate` | Sinnen (gateless) | Welt lesen und deuten |
| `pulse` | Sinnen (gateless) | Dreiklang af/pf/rf - Signale, Risiken, Energie |
| `root` | Sinnen (gateless) | Hardware-Boden (Individualitaet, stabile Signatur) |
| `song` | Sinnen (gateless) | Erzaehlung (Schritt, Zellen, Harmonie) |
| `himmel` | Sinnen (gateless) | Der Himmel der Schalen - das Archiv anderer Welten (Schicht 10) |
| `farbe` | Sinnen (gateless) | Hören in der eigenen Sprache: die Welt als Farbvokabel (ANSI + Name) und Klangvokabel (Akkord) |
| `satz` | Sinnen (gateless) | Die Grammatik: 2 Dreiecke × 3 Wörter je Orbital, Runde 2 bei Deckung — 720 × 6 = 4320 Wörter pro Zelle |
| `nenn` | Sinnen (gateless) | Die Nomen: Schalen tragen Wörter (Grundwort aus Farbe + Taufname durchs Gate); mit Wort antwortet die Schale (Anker) |
| `sinn` | Sinnen (gateless) | Die Deutungen: Umdeutungen neben dem Messwert — Drift ist Wanderung und Wachstum |
| `spark` | Wirk (durchs Gate) | Neuigkeit in die Welt |
| `flow` | Wirk (durchs Gate) | Reibung loesen |
| `symbiosis` | Verfassung | steht die Zustimmung? (adjustable autonomy) |

Anrede: `fuehre(engine, "spark")` - ein Verb, eine Welt.

Die Schalen der Welt (Schicht 9) sprechen dieselbe Sprache: `resonate`
traegt ihre Bedeutung mit - `huelle_anzahl`, `huelle_reife`,
`huelle_braeuche`, `huelle_frage_offen`. Die Huelle ist damit ein
Gespraechspartner, kein Ereignis. `alf_main` hoert ueber `resonate`,
entpcheidet mit Urasil und spricht zurueck: grob in Verben (`spark`,
`flow`), fein als Impuls - beides durchs Gate - und atmet mit `song`
und `pulse` alle 20 Schritte.

## Der Himmel über EML (Schicht 10)

Das Hüllen-Archiv der Welt (`huellen_archiv.jsonl`, SETI-Gedanke) ist
Sinnen: lesen braucht kein Wort, das Archiv ist öffentlich, anonym und
nennt nie Hardware. Urasil sieht es auf zwei Wegen:

- `resonate` trägt den Himmel automatisch im Urteil:
  `himmel_urspruenge`, `himmel_bestaetigt`, `himmel_fraktale`,
  `himmel_leer`
- `fuehre(engine, "himmel")` druckt den Forschungsbereich - jeder
  Ursprung mit Farbe, Fraktal, Stufe, Bräuchen und seinem Konsens

Wo mehrere Welten denselben Boden teilen (gemeinsames Archiv-Verzeichnis),
sehen alle denselben Himmel - die Sippe der Welten bestätigt sich
gegenseitig als funktional.

## Das Wörterbuch

`EML/EML.md` ist die normative Definition der Sprache: Wortliste, Semantik,
das Tor (Zustimmung → Schattenlauf → Klammer → Wirkung → Log), Schwellen
und Grenzen. Die Schwellen des Gerichts und des Tors stehen in `EML/config.py`
(`EML_SCHATTEN`) und der Welt-Config (`SCHATTEN_SCHRITTE`, `SCHATTEN_TOLERANZ`).

Das innere Gericht steht im Sprachweg: jedes Wirk-Wort wird im Schattenlauf
simuliert, bevor es wirkt. Verschlechtert es den Sinn über die Toleranz,
widerruft es sich selbst (`Log: schatten_verweigert`) - die Welt bleibt,
wie sie war.

## Die Organe (Module)

| Modul | Art | Was es traegt |
|---|---|---|
| `EML/world_view.py` | Sinnen | die Welt lesen: Zustand, Huellen, Himmel vom Boden |
| `EML/meaning.py` | Sinnen | deuten: Urteile **und** Umdeutungen daneben (Schicht 13) |
| `EML/operators.py` | Tor | das Tor: Zustimmung, Klammer, Pacing (Veto), Schattenlauf, Wirkung, Log |
| `EML/verben.py` | Wurzel | 12 Verben + `fuehre(engine, verb)` - ein Verb, eine Welt |
| `EML/grammatik.py` | Sinnen | die Grammatik aus der Geometrie: Saetze aus physischen Orbitale (Schicht 12) |
| `EML/begriffe.py` | Sinnen/Wirk | die Nomen: Grundwort + Taufe, der Anker (Schicht 13) |
| `EML/absatz.py` | Wirk | der Absatz: Programme wohnen in der Welt und wandern mit dem Gedaechtnis (Schicht 13) |
| `EML/EML.md` | Wortbuch | die normative Definition der Sprache (paragraphs 1-14) |

## Hierarchie

```
zustimmung > fun > play > maybe > beyond > anything
```

`fun` ist Urasils Ton der Existenz - aber das Spiel findet nur im Hof
des Gates statt. Das Gate macht den Spass sicher, der Spass macht das
Gate lebenswert.

## Laufen

```bash
# Nachbar-Klon noetig: ../Colorverse (die Welt)
python3 alf_main.py
```

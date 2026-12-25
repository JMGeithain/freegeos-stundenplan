# Stundenplan für FreeGEOS

Stundenplan und Wochenplaner für Schüler und Lehrer, mit Druck.

![Stundenplan](bilder/stundenplan.png)
![Woche](bilder/woche.png)

## Installation

`fertig/STPLAN.GEO` in den Ordner `WORLD` kopieren und **Stundenplan** öffnen.
`STPLANEC.GEO` ist die Fehlerprüf-Version für ein EC-System.
Zum Ausprobieren `KLASSE_7.000` (Schüler) und `HERR_SOM.000` (Lehrer, mit
A/B-Woche) nach `DOCUMENT` kopieren.

## Die drei Ansichten

| Ansicht | Inhalt |
|---|---|
| **Stundenplan** (Strg+1) | Fächer mit Lehrer oder Klasse und Raum, links die Fachleiste mit den Wochenstunden |
| **Woche** (Strg+2) | Kalenderwoche mit Datum und Einträgen: Hausaufgabe, Arbeit/Test, Unterrichtsthema, Termin, Ausfall |
| **Aufgaben** (Strg+3) | Offenes zum Abhaken, Überfälliges rot |

- *Plan → Plan einrichten*: Schüler oder Lehrer, Titel, Schuljahr, bis Freitag
  oder Samstag, 1 bis 12 Stunden, A/B-Wochen
- *Plan → Fächer*: bis zu 28 Fächer mit Kürzel, Lehrer/Klasse, Raum und Farbe.
  Lehrer legen je Klasse ein Fach an (Mathematik 7b, Mathematik 9a).
- *Plan → Stundenzeiten*: einzeln oder aus Beginn, Dauer und Pausen berechnen

## Schrift

Am Bildschirm steht alles in **Berkeley**, der Systemschrift der Menüs, und nur
in ihren echten Größen (9, 10, 12, 14, 18 Punkt). Je größer das Fenster, desto
größer die Schrift. Gedruckt wird mit der Umrissschrift URW Sans.

## Bedienung

**Maus:** Fach in der Leiste anklicken, dann die Stunden im Plan. Mit
*Auswählen* öffnet ein Doppelklick die Stunde (z. B. für einen anderen Raum),
Doppelklick auf ein Fach öffnet den Fachdialog.

**Tastatur:** Pfeiltasten wählen. Ein Buchstabe setzt das erste Fach mit diesem
Anfang, noch einmal getippt das nächste. Eingabetaste öffnet, Entf löscht, Leertaste setzt
das gewählte Fach bzw. den Haken, Bild auf/ab blättert, Strg+B wechselt
zwischen Woche A und B, Strg+Z macht den letzten Schritt am Plan rückgängig.

**Hausaufgaben:** In der Woche die Stunde wählen, Eingabetaste, Text eingeben. *Zur
nächsten Stunde des Fachs* trägt die Aufgabe dort ein, wo sie fällig ist.

Einträge lassen sich nicht mit Strg+Z zurückholen, darum fragt Entf nach.

## Drucken

*Datei → Drucken* (Strg+P), immer A4 quer:

| Auswahl | Ergebnis |
|---|---|
| Stundenplan | eine Seite, bei A/B-Wochen zwei |
| Woche mit Einträgen | die angezeigte Kalenderwoche |
| Woche zum Ausfüllen | mit Schreiblinien |
| Aufgabenliste | mit Kästchen zum Abhaken |
| Vier kleine Pläne | A6 zum Ausschneiden für Federmappe und Hefter |

Farben und Uhrzeiten lassen sich abschalten. Im Druckdialog unter *Optionen*
A4 einstellen, sonst bietet GEOS eine Verkleinerung an.

![Druck](bilder/druck-plan.png)
![Zum Ausfüllen](bilder/druck-ausfuellen.png)
![Vier kleine](bilder/druck-klein.png)

## Quelltext

| Datei | Inhalt |
|---|---|
| `stplan.goc` | Typen, Klassen, Fenster, Zustand, Nachrichten – hier anfangen |
| `smenue.goh`, `sdialog.goh` | Menüs, Druckdialog, Dialoge |
| `sdaten.goh` | Datum, Fächer, Einträge, Dokumentdatei |
| `sbild.goh` | Tabelle zeichnen, für Bildschirm und Drucker |
| `sseite.goh`, `sdruck.goh` | Bildschirmansichten, Druckseiten |
| `sablauf.goh`, `sfenster.goh` | Maus, Tastatur, Befehle; Dialoge füllen |
| `sicon.goh` | erzeugt von `tools/make_icon.py` |

## Bauen

```
copy Stundenplan %LOCAL_ROOT%\Appl\Stundenplan
cd %LOCAL_ROOT%\Appl\Stundenplan
mkmf
pmake depend
pmake stplanec.geo
pmake stplan.geo
```

Kennung `STPL`, Dokumente `STPD`, Hersteller-ID 16506.

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0

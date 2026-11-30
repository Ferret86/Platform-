# Aschenkind – Game Design Dokument (Entwurf 1)

Arbeitstitel. 2D-Sidescroller, Metroidvania, detaillierte Anime-Pixelart, Godot 4.

## 1. Kernidee

Eine Heldin, acht Elementgestalten, jederzeit per Knopfdruck wechselbar. Jede Gestalt
ändert Bewegung, Kampf und die Art, wie die Welt auf sie reagiert. Kampf und Rätsel
entstehen aus dem Zusammenspiel der Elemente, nicht aus einzelnen Fähigkeiten.

## 2. Story

**Vorgeschichte.** Die Welt Aethra wurde von acht Urgeistern im Gleichgewicht gehalten.
Der Orden der Stillen Flamme wollte ihre Kraft in einem einzigen Gefäß bündeln, um eine
drohende Leere aufzuhalten – so glaubte er. Als Gefäß zog der Orden ein Mädchen auf:
Seraya. Das Ritual zerbrach. Die Geister zersplitterten und fielen über die Welt, jede
Region versank im Übermaß ihres Elements. In Seraya blieb nur ein Funke zurück: Feuer.

**Gegenwart.** Seraya erwacht mit 18 Jahren in den Ruinen des Ordens, ohne Erinnerung an
das Ritual. Der Feuergeist Ignis spricht als Stimme in ihr und drängt sie, die anderen
Geister zu finden. Jeder Geist, den sie aufnimmt, schenkt ihr eine neue Gestalt – sie ist
kein Mensch mit Magie, sondern das unfertige Gefäß.

**Gegenspielerin.** Vesper, das zweite Gefäß des Ordens, das als gescheitert verstoßen
wurde. Sie trägt den Schatten und sammelt die Geistersplitter für sich, weil sie
überzeugt ist, dass Seraya das Ritual vollenden und damit alle Geister auslöschen wird.

**Wendepunkt.** In der Mitte des Spiels erfährt Seraya: Das Ritual löscht die Geister
tatsächlich aus. Der Orden hat die Leere selbst erschaffen, als er die ersten Geister band.
Vesper hat recht – nur ihr Weg, die Kraft selbst zu behalten, führt in dieselbe Katastrophe.

**Enden.**
- *Vollendung:* Seraya schließt das Ritual ab. Die Welt ist ruhig, aber leblos.
- *Befreiung:* Sie gibt alle Geister frei und verliert ihre Kräfte. Die Welt heilt langsam.
- *Wahres Ende* (alle Geister-Erinnerungen gefunden, Vesper verschont): Die beiden Gefäße
  teilen sich die Last. Seraya erwacht als Lichtgestalt, Vesper als ihr Gegenpol.

## 3. Die acht Gestalten

| Gestalt | Erhalt | Bewegung | Kampf | Welt |
|---|---|---|---|---|
| Feuer | Start | Flammen-Dash | schnelle Nahkampf-Kombos, Brennen | Eis schmelzen, Ranken verbrennen, Fackeln |
| Wasser | Region 2 | Schwimmen, durch Gitter fließen | Wasserpeitsche auf mittlere Distanz, Heilung | Feuer löschen, Wasserräder, Pflanzen wachsen lassen |
| Wind | Region 3 | Doppelsprung, Gleiten | Wirbel schleudern Gegner hoch, Luftkombos | Aufwinde, Windräder, Nebel vertreiben |
| Erde | Region 4 | langsam, Wandklettern, Stampfer | schwere Schläge, Block, Rüstung brechen | Säulen erschaffen, Wände einreißen |
| Blitz | Region 5 | Teleport zwischen Leitern | Kettenblitze, sehr schnell, sehr zerbrechlich | Maschinen antreiben, Schalter über Distanz |
| Eis | Region 6 | Rutschen, Eisbrücken über Wasser | Einfrieren, Splitter-Fernkampf | Wasser gefrieren, Gegner als Plattformen |
| Natur | Region 7 | Rankenhaken (Grapple) | Dornenfallen, Gift, beschworene Ranken | Ranken wachsen lassen, Samen pflanzen |
| Schatten | Region 8 | durch Wände im Dunkeln gleiten | Konter, Klon, Lebensraub | unsichtbare Wege, Lichtschranken umgehen |

**Licht** ist keine neunte Standardgestalt, sondern die Erweckung im wahren Ende und im
letzten Kampf.

### Elementreaktionen

Treffer hinterlassen einen Elementstatus. Ein zweites Element löst eine Reaktion aus –
das belohnt den Gestaltwechsel mitten in der Kombo.

| Kombination | Reaktion | Wirkung |
|---|---|---|
| Wasser + Blitz | Überladung | Flächenschaden, betäubt |
| Wasser + Eis | Frost | Gegner eingefroren, nutzbar als Plattform |
| Feuer + Eis | Dampfstoß | Rückstoß, kurze Sichtwolke |
| Feuer + Natur | Flächenbrand | Schaden über Zeit, breitet sich aus |
| Wind + Feuer | Feuersturm | Reichweite und Schaden des Feuers steigen |
| Erde + Blitz | Erdung | Blitz verpufft – defensiv gegen Blitzgegner |
| Natur + Wasser | Wucherung | Ranken wachsen, fesseln Gegner |
| Schatten + jedes | Verfinsterung | nächster Treffer ist kritisch |

### Wechselsystem

- Zwei Gestalten liegen auf Schnellwechsel, alle acht im Radialmenü (Zeitlupe).
- Wechsel im richtigen Moment eines Angriffs = *Resonanzschlag*, ein Übergangsangriff.
- Jede Gestalt hat eigene Ausdauer. Wer nur eine nutzt, brennt sie aus.

## 4. Spielstruktur

Zusammenhängende Welt mit acht Regionen um einen zentralen Knoten (Ordensruine als Hub).
Reihenfolge anfangs geführt, ab Region 4 offen. Geschätzte Spielzeit 12–15 Stunden,
vollständig 20+.

| # | Region | Element | Stimmung |
|---|---|---|---|
| 1 | Aschenhain | Feuer | verbrannter Wald, Glut unter schwarzer Rinde |
| 2 | Versunkene Gärten | Wasser | überflutete Tempelstadt, Lichtstrahlen im Wasser |
| 3 | Himmelsklippen | Wind | schwebende Inseln, Sturmbänder, Windmühlen |
| 4 | Wurzelgrund | Erde | Kristallhöhlen, wandernde Felsriesen |
| 5 | Sturmwerk | Blitz | verlassene Ordensmaschinerie im Dauergewitter |
| 6 | Glasfrost | Eis | gefrorenes Meer, eingeschlossene Wellen |
| 7 | Wuchertal | Natur | überwachsene Stadt, leuchtende Pilze |
| 8 | Dämmerschlund | Schatten | umgekehrte Kathedrale, Licht als Rätselelement |
| 9 | Das Gefäß | alle | Endgebiet, Regionen fließen ineinander |

Jede Region hat: einen Zwischenboss (bewacht die Schlüsselfähigkeit oder einen Abschnitt),
einen Hauptboss (der verdorbene Urgeist), 6–8 eigene Gegnertypen, optionale Prüfungskammern
und versteckte Geister-Erinnerungen (Story, nötig für das wahre Ende).

## 5. Gegner

Gegner werden über **Rollen** gebaut und pro Region elementar eingefärbt. Das ergibt viel
Vielfalt bei überschaubarem Aufwand: 9 Rollen × 8 Regionen plus Sondergegner, Ziel 60+.

| Rolle | Verhalten | Beispiel |
|---|---|---|
| Läufer | stürmt an, einfache Angriffe | Glutwolf, Schlammkriecher |
| Schütze | hält Abstand, Projektile | Aschenschütze, Frostspeier |
| Flieger | Sturzangriffe, weicht aus | Funkenmotte, Sturmrochen |
| Schild | nur von einer Seite oder mit einem Element verwundbar | Kristallwächter |
| Springer | unberechenbare Bögen | Blitzfloh, Pilzhüpfer |
| Beschwörer | ruft Nachschub, hohe Priorität | Rankenhexe |
| Tarner | versteckt in der Umgebung | Schattenlauerer, Eiszapfenmimik |
| Koloss | langsam, großer Schaden, Schwachpunkt | Felsriese |
| Unterstützer | heilt oder schützt andere | Quellgeist |

Regeln:
- Jeder Gegner hat eine Schwäche und eine Resistenz. Kein Gegner ist gegen alles immun.
- Ab Region 4 treten gemischte Gruppen auf, die verschiedene Gestalten gleichzeitig fordern.
- **Verdorbene Varianten** (Schatten-Aura) wechseln ihre Schwäche im Kampf.
- Ordensritter als menschliche Gegner in allen Regionen: lesen den Gestaltwechsel der
  Spielerin und kontern die zuletzt genutzte Gestalt.

## 6. Zwischenbosse

| Region | Zwischenboss | Mechanik |
|---|---|---|
| 1 | Köhler, der Glutträger | wirft Glutfässer, die man mit dem Dash zurückschlägt |
| 2 | Die Schleusenmeisterin | flutet und leert die Arena, Kampf wechselt zwischen Land und Wasser |
| 3 | Zwillingsfalken | zwei Gegner, müssen kurz nacheinander fallen, sonst belebt einer den anderen |
| 4 | Der Wanderfels | Boss ist die Arena: man klettert auf ihm und zerstört Kristalle |
| 5 | Konduktor-Automat | lädt Bodenplatten auf, Muster merken und mit Erde erden |
| 6 | Die Spiegelläuferin | kopiert die zuletzt genutzte Gestalt der Spielerin |
| 7 | Saatmutter | pflanzt Samen, die zu Gegnern werden, wenn man sie nicht rechtzeitig verbrennt |
| 8 | Vesper (erste Begegnung) | Duell, sie wechselt selbst zwischen Schatten und gestohlenen Elementen |

## 7. Hauptbosse

Jeder Hauptboss ist ein verdorbener Urgeist, hat drei Phasen und prüft eine andere
Fähigkeit. Die dritte Phase verlangt immer eine zuvor erworbene Gestalt.

| Region | Boss | Kernmechanik |
|---|---|---|
| 1 | **Ignis' Schatten** (Feuer) | Tutorial-Boss: Dash durch Flammenwände, Angriffsfenster lesen |
| 2 | **Thalassa** (Wasser) | Arena steigt als Wassersäule; Feuer verdampft ihre Schilde |
| 3 | **Zephira** (Wind) | Kampf im freien Fall zwischen Inseltrümmern, kein fester Boden |
| 4 | **Gaion** (Erde) | bildschirmgroß, mehrere Schwachpunkte, verändert die Arena dauerhaft |
| 5 | **Voltaris** (Blitz) | Tempo-Boss: Angriffe im Takt, Teleport-Verfolgung über Leiter |
| 6 | **Nivalis** (Eis) | friert die Zeit in Zonen ein; eingefrorene Projektile werden Plattformen |
| 7 | **Sylvara** (Natur) | Ausdauerkampf: heilt sich über Wurzeln, die man zuerst kappen muss |
| 8 | **Umbra** (Schatten) | Arena im Dunkeln, nur Lichtquellen zeigen ihre wahre Position |
| 9 | **Vesper, das zweite Gefäß** | wechselt alle acht Gestalten, kontert Wiederholungen |
| 9 | **Die Leere** (Endboss) | nimmt der Spielerin Phase für Phase Gestalten weg; im wahren Ende Erweckung zur Lichtgestalt |

## 8. Fortschritt

- **Gestalten** sind der Hauptfortschritt und öffnen neue Wege.
- **Geistersplitter** (von Gegnern, in Verstecken) schalten pro Gestalt einen kleinen
  Fähigkeitenbaum frei: je 6–8 Knoten, darunter ein Resonanzschlag.
- **Relikte** (max. 3 gleichzeitig) verändern Regeln, z. B. „Wechsel heilt leicht" oder
  „Reaktionen springen auf nahe Gegner über".
- Kein Levelsystem, keine Ausrüstungswerte – Können und Kombinationen zählen.
- Speichern an Geisterquellen, dort auch Schnellreise.

## 9. Grafik und Ton

- Anime-Pixelart, Heldin ca. 160×288 px Basisgröße, flüssige Animationen (8–12 Bilder).
- Pro Region 5–7 Parallax-Ebenen: Himmel, Ferne, Mittelgrund ×2, Spielebene, Vordergrund ×2.
- Eigene Farbpalette je Region; die Heldin wirft je nach Gestalt farbiges Licht in die Szene.
- Lebendige Details: Partikel, bewegte Pflanzen, Tiere im Hintergrund, Wetter.
- Musik je Region mit Ebenen, die beim Gestaltwechsel das Instrument wechseln.

## 10. Umsetzung in Etappen

1. **Heldin festlegen:** Feuer-Sprite auswählen, daraus die sieben anderen Gestalten ableiten.
2. **Prototyp:** Bewegung, Feuer + Wasser, Wechsel, eine Reaktion, ein Testraum.
3. **Vertical Slice:** Aschenhain komplett mit Parallax, 6 Gegnern, Köhler und Ignis' Schatten.
4. **Ausbau:** Regionen 2–8 nacheinander, je eine Gestalt, ein Zwischenboss, ein Hauptboss.
5. **Endgebiet, Enden, Feinschliff.**

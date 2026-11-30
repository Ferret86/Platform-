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

### Dramaturgie – Akte und Wendepunkte

Jede Region beantwortet eine Frage und stellt die nächste. Kein Abschnitt endet ohne neuen
Antrieb, und jeder Urgeist gibt nach dem Kampf eine Erinnerung preis, die das Bild des
Rituals Stück für Stück umdreht.

**Akt 1 – Erwachen (Regionen 1–2, ca. 2 Std.)**
- *Aschenhain:* Seraya erwacht, Ignis führt sie. Ziel klar und einfach: „Finde die anderen,
  dann wird die Welt heil." Am Ende sieht sie Vesper zum ersten Mal – nur als Gestalt, die
  einen Geistersplitter vor ihr wegnimmt.
- *Versunkene Gärten:* Thalassas Erinnerung zeigt Seraya als Kind im Orden, glücklich.
  Erste Unstimmigkeit: Thalassa fürchtet sich vor ihr.
- **Haken:** Warum hat ein Urgeist Angst vor dem Gefäß?

**Akt 2 – Zweifel (Regionen 3–5, ca. 3–4 Std.)**
- *Himmelsklippen:* Vesper stellt Seraya, kämpft nicht, warnt nur: „Frag deinen Funken,
  was aus den Geistern wird." Ignis weicht aus.
- *Wurzelgrund:* Überlebende des Ordens bitten Seraya um Hilfe. Gaions Erinnerung zeigt
  das erste Ritual vor Jahrhunderten – und dass danach die Leere erschien.
- *Sturmwerk:* In der Ordensmaschinerie findet Seraya die Aufzeichnungen. **Wendepunkt:**
  Das Ritual löscht die Geister aus, der Orden wusste es, und Ignis wusste es auch. Er
  hat geschwiegen, weil er die Auslöschung der Leere vorzieht.
- **Haken:** Seraya trägt bereits fünf Geister. Aufhören rettet sie nicht, Weitermachen
  tötet sie. Und Vesper sammelt schneller.

**Akt 3 – Entscheidung (Regionen 6–8, ca. 3–4 Std.)**
- *Glasfrost:* Seraya und Ignis sind zerstritten, die Feuergestalt ist geschwächt
  (spielmechanisch spürbar), bis sie sich im Kampf gegen Nivalis wieder vertrauen.
- *Wuchertal:* Sylvara zeigt einen dritten Weg: Die Geister lassen sich teilen statt
  bündeln – aber dafür braucht es zwei Gefäße.
- *Dämmerschlund:* Vespers Geschichte. Sie wurde verstoßen, weil sie sich weigerte. Duell,
  das Seraya gewinnt und in dem sie entscheidet, ob sie Vesper den Schatten entreißt.
- **Haken:** Der Orden nutzt den Moment und beginnt das Ritual ohne die beiden.

**Akt 4 – Das Gefäß (Endgebiet, ca. 1–2 Std.)**
- Die Regionen brechen ineinander, die Leere tritt offen auf. Vesper kämpft je nach
  Entscheidung gegen oder neben Seraya. Die Enden folgen aus dem, was die Spielerin über
  das Spiel hinweg getan hat, nicht aus einer Auswahl im letzten Raum.

**Regeln gegen Leerlauf**
- Jede Region dauert 60–80 Minuten und bringt nach spätestens 20 Minuten etwas Neues:
  Fähigkeit, Gegnertyp, Zwischenboss oder Story-Moment.
- Story wird im Spiel erzählt (Ignis kommentiert, Erinnerungen sind kurz spielbar),
  keine langen Textwände, Szenen maximal 60–90 Sekunden.
- Rückwege sind nie leer: Neue Gestalten öffnen Abkürzungen und alte Gebiete verändern
  sich nach Story-Ereignissen (z. B. taut der Aschenhain nach Akt 2 wieder auf).
- Hauptweg ca. 9–12 Stunden, mit allen Geheimnissen und Prüfungen 15+.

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

### Nah- und Fernkampf

Jede Gestalt hat einen Nahkampfangriff (Schlag nach vorn, im Seitenprofil) und einen
Fernkampfangriff. Fernkampf kostet Ausdauer der Gestalt und lässt sich aufladen.

| Gestalt | Fernkampf | Aufgeladen |
|---|---|---|
| Feuer | Feuerball, fliegt gerade, setzt in Brand | großer Feuerball, explodiert beim Aufprall |
| Wasser | Wasserstrahl, kurzer Dauerstrahl mit Rückstoß | Flutwelle am Boden entlang |
| Wind | Windsichel, durchdringt mehrere Gegner | Wirbelsturm, der Gegner anhebt |
| Erde | Felsbrocken im Bogen, hoher Schaden | Felsspieße brechen vor ihr aus dem Boden |
| Blitz | Blitzschlag, sofortiger Treffer, springt weiter | Kettenblitz über bis zu fünf Gegner |
| Eis | Eissplitter-Fächer, verlangsamt | Eislanze, friert das Ziel ein |
| Natur | Dornensalve, vergiftet | Samen, aus dem eine Fangranke wächst |
| Schatten | Schattenklinge, kehrt zur Hand zurück | Schattenklon greift aus der Ferne an |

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
Reihenfolge folgt der Story (siehe Dramaturgie); innerhalb der Akte gibt es optionale
Wege und Rückkehr in alte Gebiete. Hauptweg ca. 9–12 Stunden, vollständig 15+.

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

## 8. Fortschritt und Upgrade-Menü

Das Upgrade-Menü („Seelenspiegel") öffnet sich an Geisterquellen, die auch Speicherpunkt
und Schnellreise sind. Es hat vier Reiter:

**1. Gestalten** – ein Fähigkeitenbaum pro Element, drei Äste:
- *Kampf:* neue Angriffe und Kombo-Verlängerungen (z. B. Feuer: Aufwärtshieb, Luft-Dash-Schlag).
- *Bewegung:* Ausbau der Fortbewegung (z. B. Wind: dritter Sprung, längeres Gleiten).
- *Resonanz:* stärkere Reaktionen und der Resonanzschlag beim Gestaltwechsel.

Jeder Baum hat ca. 10 Knoten. Neue Fähigkeiten kosten **Geistersplitter** (von Gegnern und
aus Verstecken). Jede Fähigkeit lässt sich in drei Stufen steigern; die Steigerung kostet
**Elementessenz** der jeweiligen Region, die es vor allem von Zwischenbossen, Prüfungskammern
und seltenen Gegnern gibt.

**2. Gefäß** – allgemeine Werte, die für alle Gestalten gelten: Lebensenergie, Ausdauer,
Anzahl der Heilladungen, Wechselgeschwindigkeit, dritter Schnellwechsel-Platz. Bezahlt wird
mit **Gefäßscherben**, die versteckt in der Welt liegen (Erkundung wird direkt belohnt).

**3. Relikte** – maximal drei gleichzeitig, verändern Regeln statt Zahlen, z. B.
„Gestaltwechsel heilt leicht" oder „Reaktionen springen auf nahe Gegner über". Relikte
lassen sich zweimal aufwerten.

**4. Erinnerungen** – gefundene Geister-Erinnerungen zum Nachlesen, Gegner-Bestiarium mit
Schwächen, Fortschritt zum wahren Ende.

Regeln:
- Schlüsselfähigkeiten für den Weg (Dash, Doppelsprung, Haken …) kommen immer mit der
  Gestalt selbst, nie aus dem Menü – niemand kann sich aussperren.
- Punkte lassen sich an jeder Quelle kostenlos zurücksetzen, Experimentieren ist erwünscht.
- Kein Erfahrungslevel: Stärke kommt aus Entscheidungen im Baum, Erkundung und Können.

## 9. Grafik und Ton

- Anime-Pixelart, Heldin ca. 288×512 px Basisgröße, flüssige Animationen (12–16 Bilder).
- Blickrichtung: Nur im Stehen schaut die Heldin zum Spieler (Dreiviertelansicht). Laufen,
  Springen, Angriff und alle weiteren Aktionen sind im strengen Seitenprofil.
- Pro Region 5–7 Parallax-Ebenen: Himmel, Ferne, Mittelgrund ×2, Spielebene, Vordergrund ×2.
- Eigene Farbpalette je Region; die Heldin wirft je nach Gestalt farbiges Licht in die Szene.
- Lebendige Details: Partikel, bewegte Pflanzen, Tiere im Hintergrund, Wetter.
- Musik je Region mit Ebenen, die beim Gestaltwechsel das Instrument wechseln.

### Elementbewegung an der Figur

Das Element jeder Gestalt verhält sich physikalisch glaubwürdig und reagiert auf ihre Bewegung:

| Gestalt | Verhalten |
|---|---|
| Feuer | steigt immer nach oben, flackert unregelmäßig, zieht bei Bewegung nach, zerfällt in Funken |
| Wasser | fließt nach unten, schwappt mit Verzögerung nach, löst Tropfen, die in Bögen fallen |
| Wind | dreht in Wirbeln, hebt Haare und Stoff an, trägt Blätter und Federn auf Spiralbahnen |
| Erde | schwer und träge: Steine schweben langsam, sacken bei Landung ab, Staub rieselt |
| Blitz | springt ruckartig in Zacken, verzweigt sich, kurze helle Entladungen statt fließender Bewegung |
| Eis | starr: Kristalle klirren und splittern, Frostnebel sinkt, Schneeflocken trudeln |
| Natur | federnd: Ranken und Blätter schwingen nach, Blüten lösen sich und segeln |
| Schatten | zieht wie Rauch in Zeitlupe nach, löst sich an den Rändern auf, sinkt zu Boden |

## 10. Umsetzung in Etappen

1. **Heldin festlegen:** Feuer-Sprite auswählen, daraus die sieben anderen Gestalten ableiten.
2. **Prototyp:** Bewegung, Feuer + Wasser, Wechsel, eine Reaktion, ein Testraum.
3. **Vertical Slice:** Aschenhain komplett mit Parallax, 6 Gegnern, Köhler und Ignis' Schatten.
4. **Ausbau:** Regionen 2–8 nacheinander, je eine Gestalt, ein Zwischenboss, ein Hauptboss.
5. **Endgebiet, Enden, Feinschliff.**

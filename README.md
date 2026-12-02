# PC-394 · Leistung kollektiver Wärmekraftmaschinen nahe Carnot

**Lokale Lösung für zwei ausdrücklich definierte Ressourcenklassen, 2. Dezember 2026.** Eine beschränkte Energie pro Teilchen allein erzwingt im Grenzfall des Carnot-Wirkungsgrads keine verschwindende Leistung pro Teilchen. Entscheidend ist auch, wie schnell die Bäder Wärme übertragen können und wie viel Energie bei einem Kontakt gemeinsam schwanken kann. [Offizielle Aufgabe](https://openrsi.foundation/openrsi-physics/#commons/p/PC-394) · [Katalogtext](https://openrsi.foundation/openrsi-physics/data/commons_founding.json)

## Wann Leistung pro Teilchen möglich ist

Nenne den Abstand zum Carnot-Wirkungsgrad $\delta_N$ und die Kontaktrate je Block $\gamma_N$. Für die beiden unten definierten Klassen ist die größtmögliche Größenordnung der Leistung pro Teilchen

$$
 \frac{P}{N}=\Theta\!\left(\gamma_N\min\{1,m_N\delta_N\}\right).
$$

Die Formel verbindet eine obere Schranke für **alle** Motoren der jeweiligen Klasse mit Beispielen, welche die Größenordnung tatsächlich erreichen. Die festen Faktoren hängen unter anderem von den Badtemperaturen und der Energieeinheit ab. Bleibt der Ausdruck rechts oberhalb einer positiven Konstante, erlaubt die Klasse eine bleibende Leistung pro Teilchen. Geht er gegen null, ist das ausgeschlossen.

- **Markovsche Wärmeübergänge.** Ein Sprung betrifft höchstens eine Wärmemenge der Größenordnung $k_N$, und die Zahl der Übergänge pro Zeit ist höchstens von der Größenordnung $N\gamma_N/k_N$. Hier steht $m_N=k_N$. Für gewöhnliche lokale Kontakte mit beschränkten Raten erhält man zusätzlich eine Schranke über die Energieänderung der lokalen Kopplungsoperatoren. Sie erzwingt bei festen lokalen Ressourcen verschwindende Leistung pro Teilchen. [Schranke und mikroskopische Voraussetzungen](traffic.md)
- **Frische thermische Badblöcke.** Ein Kontakt verwendet einen neuen Gibbs-Block von höchstens $k_N$ Zellen. Hier beschreibt $m_N\le k_N$ eine Schranke für seine thermischen Energiefluktuationen über ein festes Temperaturintervall. Für unabhängige Zellen kann $m_N=1$ genügen. Wenn bei einer Temperatur zwei Phasen mit verschiedenen Energiedichten koexistieren, kann $m_N$ proportional zur Blockgröße sein. Der Beweis deckt beliebige unitäre Kontaktabläufe mit zyklischer Arbeitsmaschine ab. [Definitionen und scharfes Kriterium](fresh-baths.md)

## Ein Motor, der die Schranke erreicht

Die Konstruktion verwendet Zellen mit drei Zuständen auf einem quadratischen Gitter. Energieänderungen an einzelnen Zellen sowie alle lokalen Wechselwirkungen bleiben begrenzt. An der Betriebstemperatur sind zwei Phasen mit deutlich verschiedener Energie besetzt. Eine kleine Temperaturverschiebung verändert ihre Gewichte stark genug, um bei einem gemeinsamen Badkontakt eine Wärmemenge proportional zur Blockgröße zu übertragen. Die Rechnung umfasst isolierte Arbeitshübe und beide Wärmekontakte. Eine Realisierung mit frischen Badschichten benötigt diese Schichten rechtzeitig und bereits im thermischen Zustand. [Motor, Arbeitsbilanz und Zeitbedarf](engine.md)

Ein zweites Modell erlaubt die direkte Rechnung bis 2.048 Zellen. Bei den gewählten Einheiten sinkt der Abstand zu Carnot wie $1/(2k)$. Für 2.048 Zellen ergibt sich eine Leistung pro Zelle von **0,0259790** bei einer Zykluszeit von eins. Der analytische Grenzwert beträgt **0,0259217**. [Rechnung und Zahlen](engine_output.txt)

Bei beschränkter lokaler Steuerungsgeschwindigkeit funktioniert das erste Beispiel mit fester positiver Kontaktrate und festen Rampenzeiten. Für steigende Kontaktraten setzt die angegebene allgemeine Untergrenze auch entsprechend schnelle Arbeitshübe und Badkontakte voraus. Beim expliziten SWAP-Kontakt wächst dafür die benötigte lokale Steuerstärke mit der Kontaktrate. Die Kosten einer konkreten externen Wiederaufbereitung der Badblöcke hängen von ihrer physischen Bereitstellung ab. Frühere Arbeiten leiten bereits Leistungsschranken aus Wärmesprüngen ab und untersuchen Entartung, Phasenübergänge und thermische SWAP-Motoren. [Quellen und Einordnung](literature.md)

## Prüfung selbst ausführen

Öffne im Ordner dieses Repositories ein Terminal und führe diese Zeilen aus. Beide Programme brauchen nur Python 3 und enden mit `PASS`.

```sh
python3 -I verify_engine.py
python3 -I verify_traffic.py
```

Der erste Test prüft die Gibbs-Energien und zählt kleine Ising-Gitter mit exakten ganzzahligen Gewichten durch. Die Prüfgitter haben dieselben periodischen Ränder wie der Beweis. Das kleinste Gitter verwendet die im Beweis angegebene Ausnahme ohne Bindungen. Der zweite Test prüft die Wärme- und Entropieflüsse in einem Vierniveaumodell sowie die enge Annäherung eines Otto-Zyklus an die Leistungsgrenze. [Nachweis der Prüfläufe](log.md) · [Weitere Prüfausgabe](traffic_output.txt)

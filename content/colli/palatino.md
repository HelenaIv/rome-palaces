---
id: palatino
title: Palatine Hill
italian: Palatino
latin: Palatium, Collis Palatinus
group: seven
order: 1
tagline: "Where Rome began, and where the word “palace” comes from"
summary: "The hill of the first huts and of the emperors’ houses: a village of shepherds around 1000 BC, the smartest address of the Republic, then one vast palace that gave its name to every palace since."
glance:
  - { label: "Height", value: "51 metres above sea level" }
  - { label: "First people", value: "A village of huts around 1000 BC" }
  - { label: "Gave us", value: "The word “palace”, from Palatium" }
  - { label: "Built over it", value: "Domitian’s palace, inaugurated AD 92" }
  - { label: "Today", value: "Ruins and the Farnese Gardens, inside the Colosseum park" }
events:
  - { year: -1000, circa: true, label: "A village of huts above the marshes", claim: pal-village, certainty: established, kind: event }
  - { year: -505, label: "Consuls and nobles start to live here", claim: pal-republic, certainty: established, kind: people }
  - { year: -63, label: "Octavian, the future Augustus, is born on the hill", claim: pal-augustus-born, certainty: established, kind: people }
  - { year: -31, label: "Augustus buys the house of the orator Hortensius", claim: pal-hortensius, certainty: established, kind: built }
  - { year: -28, label: "Temple of Apollo dedicated beside Augustus’s house", claim: pal-apollo, certainty: established, kind: built }
  - { year: 64, label: "The Great Fire destroys Nero’s first palace", claim: pal-fire, certainty: established, kind: lost }
  - { year: 92, label: "Domitian’s palace by Rabirius is inaugurated", claim: pal-domitian, certainty: established, kind: built }
  - { year: 203, label: "Septimius Severus dedicates the Septizodium", claim: pal-septizodium, certainty: established, kind: built }
  - { year: 375, label: "The first Christian oratory on the hill", claim: pal-cesareo, certainty: established, kind: built }
  - { year: 1550, circa: true, label: "Cardinal Alessandro Farnese lays out his gardens", claim: pal-farnese, certainty: established, kind: built }
  - { year: 1588, label: "Sixtus V tears down what is left of the Septizodium", claim: pal-septizodium-end, certainty: established, kind: lost }
  - { year: 1861, label: "Napoleon III buys the Farnese Gardens", claim: pal-napoleon, certainty: established, kind: people }
  - { year: 1870, label: "The Italian state buys the gardens for 650,000 lire", claim: pal-state, certainty: established, kind: event }
  - { year: 1946, label: "Iron Age huts are found in excavations", claim: pal-huts, certainty: established, kind: event }
buildings:
  - { name: "Iron Age huts", maps: "Capanne del Palatino, Roma", years: "c. 10th–7th century BC", status: ruin, claim: pal-huts }
  - { name: "House of Augustus and Temple of Apollo", maps: "Casa di Augusto, Palatino, Roma", years: "from 31 BC; temple 28 BC", status: ruin, claim: pal-apollo }
  - { name: "Domus Tiberiana", maps: "Domus Tiberiana, Roma", years: "1st century AD", status: ruin, claim: pal-tiberiana }
  - { name: "Palace of Domitian: Domus Flavia and Domus Augustana", maps: "Domus Augustana, Palatino, Roma", years: "81–92 AD", status: ruin, claim: pal-domitian }
  - { name: "Septizodium", maps: "Piazza di Porta Capena, Roma", years: "203 to 1588", status: lost, claim: pal-septizodium-end }
  - { name: "Farnese Gardens", years: "16th century", status: standing, claim: pal-farnese }
  - { name: "Villa Mattei, later Villa Mills", maps: "Villa Mills, Palatino, Roma", years: "16th century to 1928", status: lost, claim: pal-mills }
related: []
claims:
  - id: pal-village
    text: "The Palatine rises to 51 metres. Around 1000 BC people were already living on it, in a village of a few hectares surrounded by marshes."
    certainty: established
    citations:
      - { source: itwp-palatino, locator: "Geography and early settlement" }
  - id: pal-huts
    text: "Excavations found the remains of Iron Age huts on the hill; Wikipedia gives excavation years of 1907 and 1948, the Italian article 1946. Post-holes date the huts between the 10th and 7th centuries BC."
    certainty: established
    citations:
      - { source: wp-palatine, locator: "Settlement and early history" }
      - { source: itwp-palatino, locator: "Excavations" }
  - id: pal-legend
    text: "In the legend, the twins Romulus and Remus were found by the she-wolf in the Lupercal cave, and the grown Romulus founded the city on the Palatine."
    certainty: interpretation
    citations:
      - { source: wp-palatine, locator: "Settlement and early history" }
  - id: pal-republic
    text: "Under the Republic the hill was a rich residential district. Recorded residents include the consul Marcus Valerius Maximus in 505 BC, Tiberius Sempronius Gracchus, father of the two famous tribunes, in 177 BC, and Cicero, his brother Quintus, Hortensius and Mark Antony."
    certainty: established
    citations:
      - { source: itwp-palatino, locator: "Republican period" }
  - id: pal-augustus-born
    text: "Octavian was born on the Palatine in 63 BC and decided to make his residence there, buying the house of the orator Hortensius."
    certainty: established
    citations:
      - { source: pcol-palatium, locator: "Augustus" }
  - id: pal-hortensius
    text: "In 31 BC Augustus bought the house of Hortensius and later enlarged it with neighbouring houses, living there without building a true palace."
    certainty: established
    citations:
      - { source: itwp-palatino, locator: "Augustus" }
  - id: pal-apollo
    text: "The Temple of Apollo Palatinus was built on Augustus’s initiative between 36 and 28 BC and dedicated on 9 October 28 BC. It was the first temple to Apollo inside the city’s sacred boundary."
    certainty: established
    citations:
      - { source: wp-apollo-palatinus, locator: "Lead and Construction" }
  - id: pal-tiberiana
    text: "Tiberius built the first palace, the Domus Tiberiana, on the north-west of the hill. Almost nothing of it is visible apart from the ruins behind the Forum, because the Farnese Gardens cover it."
    certainty: established
    citations:
      - { source: er-palatine, locator: "Domus Tiberiana" }
      - { source: wp-palatine, locator: "Tiberius and Domus Tiberiana" }
  - id: pal-fire
    text: "The Great Fire of AD 64 destroyed Nero’s palace, the Domus Transitoria; by AD 69 he had replaced it with the much larger Domus Aurea."
    certainty: established
    citations:
      - { source: wp-palatine, locator: "Nero and the Great Fire" }
  - id: pal-domitian
    text: "Domitian’s palace, designed by the architect Rabirius, was built in 81 to 92 AD as the emperor’s official residence and was used by the emperors after him. Its public wing, the Domus Flavia, held the state rooms; the private Domus Augustana took up more than two-thirds of it."
    certainty: established
    citations:
      - { source: wp-palace-domitian, locator: "History" }
      - { source: er-palatine, locator: "Domitian" }
  - id: pal-septizodium
    text: "The Septizodium, a decorative façade named after the seven planetary gods, was dedicated by Septimius Severus in AD 203 on the corner of the hill facing the Via Appia, so that travellers arriving from the south saw the imperial palace behind a screen of columns."
    certainty: established
    citations:
      - { source: er-palatine, locator: "Septizodium" }
  - id: pal-septizodium-end
    text: "In 1588, under Pope Sixtus V, the remaining façade of the Septizodium was demolished under the direction of Domenico Fontana."
    certainty: established
    citations:
      - { source: ww-septizodium, locator: "Lead" }
  - id: pal-cesareo
    text: "Between 375 and 379 the remains of Saint Caesarius of Terracina were brought to the Domus Augustana with the help of Pope Damasus I, and the oratory of San Cesareo in Palatio was set up there: the first officially established Christian place of worship on the Palatine."
    certainty: established
    citations:
      - { source: itwp-palatino, locator: "Late antiquity and medieval" }
  - id: pal-farnese
    text: "In the 16th century Cardinal Alessandro Farnese acquired most of the hill, and the family laid out the Farnese Gardens, which still cover its north-western face."
    certainty: established
    citations:
      - { source: pcol-palatium, locator: "Domus Tiberiana" }
      - { source: wp-palatine, locator: "Farnese and later owners" }
  - id: pal-napoleon
    text: "In 1861 Francis II of the Two Sicilies, heir to the Farnese through Elisabetta Farnese, was forced to sell the gardens to Napoleon III, who employed the archaeologist Pietro Rosa to dig them."
    certainty: established
    citations:
      - { source: itwp-palatino, locator: "Farnese gardens" }
      - { source: pcol-palatium, locator: "Pietro Rosa" }
  - id: pal-state
    text: "On 2 September 1870, defeated at Sedan, Napoleon III sold the gardens to the Italian state for 650,000 lire. Excavation peaked in the late 19th century, once Rome was the capital of Italy."
    certainty: established
    citations:
      - { source: itwp-palatino, locator: "Farnese gardens; Excavations" }
  - id: pal-mills
    text: "A villa of the Stati Mattei family stood on the summit from the 16th century. Around 1830 the Scot Charles Mills turned it into a neo-Gothic villa; it became a convent at the end of the 19th century and was partly demolished from 1928 to make way for excavations."
    certainty: established
    citations:
      - { source: wp-palatine, locator: "Farnese and later owners" }
      - { source: itwp-palatino, locator: "Villa Mattei / Villa Mills" }
  - id: pal-word
    text: "The hill’s Latin name, Palatium, is the source of the English word “palace” and its cousins in many languages."
    certainty: established
    citations:
      - { source: wp-palatine, locator: "Origin of the word palace" }
  - id: pal-caligula
    text: "Caligula was killed on 24 January AD 41 beneath the palace on the Palatine, in a narrow passage where he had stopped to speak to a troupe of young actors during the games for the Divine Augustus; the Praetorian tribune Cassius Chaerea struck first, and his German guard arrived too late."
    certainty: established
    citations:
      - { source: wp-caligula, locator: "Assassination" }
  - id: pal-phengite
    text: "Suetonius says that as the danger he had been warned of drew near, Domitian had the walls of the colonnades where he walked lined with phengite, a shining stone, so that he could see in its reflection what was happening behind him."
    certainty: established
    citations:
      - { source: suet-domitian, locator: "ch. 14" }
  - id: pal-domitian-death
    text: "Domitian was stabbed to death on 18 September 96 by Stephanus, steward of his niece Flavia Domitilla, who had asked for an audience pretending to reveal a plot; several other conspirators joined in."
    certainty: established
    citations:
      - { source: wp-domitian, locator: "Assassination" }
  - id: pal-bedroom
    text: "Suetonius writes that Augustus lived in the modest house of Hortensius on the Palatine and slept in the same bedroom winter and summer for more than forty years."
    certainty: established
    citations:
      - { source: suet-augustus, locator: "ch. 72" }
sources: [wp-palatine, itwp-palatino, pcol-palatium, wp-palace-domitian, wp-apollo-palatinus, er-palatine, ww-septizodium, wp-caligula, suet-domitian, wp-domitian, suet-augustus]
---
## The hill that gave us the word palace

Stand on the Palatine and you are standing on the reason English has the word **palace**. The hill was called **Palatium**, and so many emperors built here that the name slid from the hill to the houses on it, and then to every royal house in Europe.{{c:pal-word}}

It started far more humbly. Around 1000 BC a few families lived up here in **huts of wood and straw**, a village of a few hectares with marsh all around it.{{c:pal-village}} Archaeologists have found the post-holes of those huts, cut into the rock between the 10th and the 7th centuries BC.{{c:pal-huts}} The Romans told a better story: the she-wolf found **Romulus and Remus** in the Lupercal cave at the foot of the hill, and Romulus grew up to found his city on top of it.{{c:pal-legend}}

{{img:colle-palatino-p07}}

By the late Republic this was the smartest address in Rome. **Cicero** lived here, among consuls, orators and the father of the Gracchi.{{c:pal-republic}}

## Emperors who could not sleep

### Augustus and his one bedroom

**Octavian** was born on the Palatine in 63 BC and never really left.{{c:pal-augustus-born}} When he became master of the world he bought the house of the orator Hortensius and simply added the houses next door.{{c:pal-hortensius}} He made a point of it: Suetonius says he slept in **the same bedroom, winter and summer, for more than forty years**.{{c:pal-bedroom}} Beside the house he built a shining **temple of Apollo**, the first inside the city’s sacred boundary.{{c:pal-apollo}}

{{img:colle-palatino-p03}}

### Caligula in the corridor

His successors had less modest tastes, and less luck. On 24 January AD 41 **Caligula** left the games for the Divine Augustus and stopped in a narrow passage under the palace to chat with a troupe of young actors. The tribune **Cassius Chaerea** stabbed him first. By the time his German bodyguard pushed through, the emperor was dead.{{c:pal-caligula}}

### Domitian and the mirror walls

Then came the palace that gave the hill its reputation. **Domitian** had his architect Rabirius build a vast residence from 81 to 92, with a public half, the Domus Flavia, for state business and a private half, the Domus Augustana, for living.{{c:pal-domitian}} He was terrified of being murdered, and Suetonius gives the most famous detail: he had the walls of his colonnades lined with **phengite, a polished stone that worked like a mirror**, so he could see who was walking behind him.{{c:pal-phengite}} It did not help. On 18 September 96 a steward called **Stephanus** asked for an audience to reveal a plot, and stabbed him.{{c:pal-domitian-death}}

{{img:colle-palatino-p08}}

Later emperors kept adding. Septimius Severus built the **Septizodium**, a three-storey screen of columns on the corner facing the Via Appia, so that anyone arriving from the south saw the imperial palace first.{{c:pal-septizodium}} It stood until 1588, when Sixtus V had Domenico Fontana pull it down for building stone.{{c:pal-septizodium-end}}

## Gardens on top of the ruins

When the emperors left, the hill went quiet. In the 4th century the relics of St Caesarius were brought into the old Domus Augustana and a chapel was set up there, the first Christian place of worship in the imperial palace.{{c:pal-cesareo}}

{{img:colle-palatino-p02}}

In the 16th century **Cardinal Alessandro Farnese** bought most of the hill and covered Tiberius’s palace with terraces, aviaries and stairs: the **Farnese Gardens**, still one of the loveliest places in Rome to sit.{{c:pal-farnese}} They passed by inheritance to the kings of Naples, and in 1861 the last of them had to sell them to **Napoleon III**, who paid an archaeologist to dig.{{c:pal-napoleon}} In 1870, the month he lost his throne at Sedan, he sold them on to Italy for 650,000 lire.{{c:pal-state}}

### Look for

The view over the **Forum and the Colosseum** from the edge of the Farnese Gardens, the painted rooms of the **House of Augustus**, and the sunken garden of Domitian’s palace.

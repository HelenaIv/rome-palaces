---
id: celio
title: Caelian Hill
italian: Celio
latin: Collis Caelius
group: seven
order: 4
tagline: "A long green promontory above the Colosseum, full of early churches"
summary: "Once crowned by the vast temple of the deified Claudius, later a hill of early Christian churches built into Roman houses, and now one of the calmest corners of central Rome, with Villa Celimontana’s park on top."
glance:
  - { label: "Shape", value: "A promontory about 2 km long and 400–500 m wide" }
  - { label: "Crowned by", value: "The temple of the deified Claudius" }
  - { label: "Under a church", value: "Roman houses with their paintings" }
  - { label: "Round church", value: "Santo Stefano Rotondo, 468–483" }
  - { label: "Park", value: "Villa Celimontana, once Villa Mattei" }
events:
  - { year: 54, label: "Agrippina begins a temple to the dead Claudius", claim: cel-claudius, certainty: established, kind: built }
  - { year: 64, label: "Nero cuts the temple back for his Golden House", claim: cel-nero, certainty: established, kind: lost }
  - { year: 69, circa: true, label: "Vespasian rebuilds the temple", claim: cel-vespasian, certainty: established, kind: built }
  - { year: 398, label: "Pammachius builds Santi Giovanni e Paolo over a Roman house", claim: cel-ssgp, certainty: established, kind: built }
  - { year: 468, label: "Santo Stefano Rotondo is built", claim: cel-ssr, certainty: established, kind: built }
  - { year: 1084, label: "The Normans sack the hill’s churches", claim: cel-normans, certainty: established, kind: lost }
  - { year: 1553, label: "Giacomo Mattei buys the vineyard on the summit", claim: cel-mattei, certainty: established, kind: event }
  - { year: 1580, label: "Ciriaco Mattei turns it into a villa", claim: cel-mattei, certainty: established, kind: built }
  - { year: 1582, label: "The city gives Ciriaco an Egyptian obelisk", claim: cel-obelisk, certainty: established, kind: event }
  - { year: 1885, label: "A military hospital is built on the summit", claim: cel-hospital, certainty: established, kind: built }
buildings:
  - { name: "Temple of the Divine Claudius", maps: "Tempio del Divo Claudio, Roma", years: "from AD 54", status: ruin, claim: cel-claudius }
  - { name: "Roman houses under Santi Giovanni e Paolo", maps: "Case Romane del Celio, Roma", years: "1st–4th century", status: ruin, claim: cel-ssgp }
  - { name: "Santi Giovanni e Paolo", years: "398; bell tower 12th century", status: standing, claim: cel-normans }
  - { name: "Santo Stefano Rotondo", years: "468–483", status: standing, claim: cel-ssr }
  - { name: "Villa Celimontana (Villa Mattei)", years: "1580", status: standing, claim: cel-mattei }
  - { name: "Military hospital", years: "1885–1891", status: standing, claim: cel-hospital }
related: []
claims:
  - id: cel-shape
    text: "The Caelian is a long promontory about 2 km long, 400 to 500 m wide and 50 m high in the park near the Temple of Claudius."
    certainty: established
    citations:
      - { source: wp-caelian, locator: "Lead" }
  - id: cel-claudius
    text: "The temple of the Divine Claudius, on the western side of the Caelian, was begun by his widow Agrippina right after the emperor’s death in AD 54, on a vast rectangular platform of 180 by 200 metres, of which notable stretches of wall survive."
    certainty: established
    citations:
      - { source: tr-tempio-claudio, locator: "Tempio di Claudio" }
  - id: cel-nero
    text: "Agrippina’s work was interrupted and partly destroyed by her son Nero, who built a monumental nymphaeum on the east side of the platform as part of the Domus Aurea."
    certainty: established
    citations:
      - { source: tr-tempio-claudio, locator: "Tempio di Claudio" }
  - id: cel-vespasian
    text: "After Nero’s death in AD 68, Vespasian rebuilt the temple of the Divine Claudius, reusing what Agrippina and Nero had built. In the early Middle Ages a convent was set up on the temple’s substructures."
    certainty: established
    citations:
      - { source: tr-tempio-claudio, locator: "Tempio di Claudio" }
  - id: cel-ssgp
    text: "Santi Giovanni e Paolo was built from 398 by the senator Pammachius over the house of two Roman soldiers, John and Paul, martyred under Julian in 362. The Roman houses beneath it keep their original paintings."
    certainty: established
    citations:
      - { source: wp-ssgp, locator: "Lead" }
      - { source: mo-ssgp, locator: "Basilica" }
  - id: cel-normans
    text: "The first church was damaged by Alaric’s Goths in 410, by an earthquake in 442 and sacked by the Normans in 1084. Pope Paschal II (1099–1118) restored it and added the bell tower and the portico."
    certainty: established
    citations:
      - { source: mo-ssgp, locator: "Basilica" }
  - id: cel-ssr
    text: "The round basilica of Santo Stefano Rotondo dates from 468 to 483."
    certainty: established
    citations:
      - { source: mcid-ssr, locator: "Date" }
  - id: cel-mattei
    text: "In 1553 Giacomo Mattei bought the vineyard on the summit for 1,000 gold scudi; Ciriaco Mattei turned it into a villa in 1580 with the architect Giacomo Del Duca. It is now Villa Celimontana, a public park."
    certainty: established
    citations:
      - { source: wp-villa-celimontana, locator: "History" }
  - id: cel-obelisk
    text: "The villa’s Egyptian obelisk was given to Ciriaco Mattei by the Senate of Rome in 1582 and moved to the park in 1587 as the centrepiece of its garden theatre."
    certainty: established
    citations:
      - { source: wp-villa-celimontana, locator: "Obelisk" }
  - id: cel-hospital
    text: "A military hospital was built on the summit of the Caelian between 1885 and 1891, close to the medieval site of Santo Stefano in Formis."
    certainty: established
    citations:
      - { source: wp-celio-rione, locator: "History" }
  - id: cel-santayana
    text: "The philosopher George Santayana lived in a room at the convent of the English Blue Sisters on the Caelian from 1912 until his death."
    certainty: established
    citations:
      - { source: wp-caelian, locator: "History" }
  - id: cel-gregory
    text: "Pope Gregory I turned his family’s villa on the Caelian into a monastery, now San Gregorio Magno al Celio; Augustine of Canterbury was prior there before leading Gregory’s mission to the Anglo-Saxons."
    certainty: established
    citations:
      - { source: wp-san-gregorio, locator: "History" }
  - id: cel-martyrs
    text: "The walls of Santo Stefano Rotondo are painted with 34 scenes of martyrdom, each with an inscription naming the emperor who ordered the execution; under the church is a 2nd-century mithraeum linked to nearby soldiers’ barracks."
    certainty: established
    citations:
      - { source: wp-ssr, locator: "Interior" }
sources: [wp-caelian, tr-tempio-claudio, wp-ssgp, mo-ssgp, mcid-ssr, wp-villa-celimontana, wp-celio-rione, wp-san-gregorio, wp-ssr]
---
## A temple the size of a district

The Caelian is a long green arm reaching from the Colosseum towards the Lateran, **two kilometres long and never more than half a kilometre wide**.{{c:cel-shape}} Today it is the calmest hill in central Rome. In AD 54 it was a building site.

{{img:colle-celio-p06}}

The emperor **Claudius** had just died, and his widow **Agrippina** began a temple to him as a god on a platform of **180 by 200 metres**.{{c:cel-claudius}} Her son **Nero** had other plans for the view. He stopped the work, demolished part of it and turned the slope facing his Golden House into a gigantic **fountain wall**.{{c:cel-nero}} When Nero was gone, Vespasian rebuilt the temple out of what both of them had left.{{c:cel-vespasian}} You can still walk along its walls.

## Churches built inside Roman houses

The Caelian is where you can watch Christian Rome grow out of private houses. In 398 the senator **Pammachius** built Santi Giovanni e Paolo on top of a Roman house where, the story went, two soldiers had been martyred. Go down under the church and the **rooms of that house are still painted**.{{c:cel-ssgp}}

{{img:colle-celio-p04}}

The church survived the Goths, an earthquake and the Normans of 1084, and got its tall bell tower and portico from Paschal II.{{c:cel-normans}} The lane that climbs past it, the **Clivo di Scauro**, is a Roman street still in use, crossed by medieval buttresses.

### Gregory sends a monk to England

Across the lane stands **San Gregorio al Celio**. It was the family house of **Gregory the Great**, who turned it into a monastery before he became pope. Its prior, **Augustine**, left from here to convert the English, and became the first Archbishop of Canterbury.{{c:cel-gregory}}

{{img:colle-celio-p10}}

### The round church and its 34 martyrdoms

Further along is **Santo Stefano Rotondo**, built between 468 and 483 as a great circle of columns.{{c:cel-ssr}} Walk round the outer ring and you meet its famous horror show: **34 painted scenes of martyrdom**, one saint after another put to death, each labelled with the emperor who ordered it. Under the floor lies an older faith, a 2nd-century **temple of Mithras** used by the soldiers of a nearby barracks.{{c:cel-martyrs}}

{{img:colle-celio-p08}}

## A villa on the summit

For most of the Middle Ages the top of the hill was vineyards. In 1553 **Giacomo Mattei** bought one for 1,000 gold scudi, and in 1580 Ciriaco Mattei made it a villa.{{c:cel-mattei}} The city gave him an **Egyptian obelisk** in 1582 as the centrepiece of his garden.{{c:cel-obelisk}} The villa is the public park of **Villa Celimontana** now, full of joggers and children.

{{img:colle-celio-p02}}

The modern city mostly passed the Caelian by: a military hospital on the summit in the 1880s,{{c:cel-hospital}} convents, and the philosopher **George Santayana**, who spent his last decades in a room with the English Blue Sisters.{{c:cel-santayana}}

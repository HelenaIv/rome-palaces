---
id: vaticano
title: Vatican Hill
italian: Colle Vaticano
latin: Mons Vaticanus
group: beyond
order: 10
tagline: "A cemetery beside a racetrack that became the centre of a Church and a state"
summary: "Outside ancient Rome altogether: a field of gardens and tombs where Caligula built a racetrack and Peter was martyred. Constantine built a basilica over the grave, Leo IV walled it in, Julius II started again, and in 1929 the hill became the smallest state in the world."
glance:
  - { label: "Ancient name", value: "Ager Vaticanus, the Vatican Field" }
  - { label: "Racetrack", value: "The circus of Caligula and Nero" }
  - { label: "Survivor", value: "Caligula’s obelisk, brought from Egypt in AD 37" }
  - { label: "Under the basilica", value: "A Roman cemetery and the tomb of Peter" }
  - { label: "Since 1929", value: "Vatican City, an independent state" }
events:
  - { year: 37, label: "Caligula brings an Egyptian obelisk for his circus", claim: vat-obelisk, certainty: established, kind: built }
  - { year: 64, circa: true, label: "Peter is martyred in the circus, by tradition", claim: vat-peter, certainty: interpretation, kind: people }
  - { year: 320, circa: true, label: "Constantine builds a basilica over Peter’s grave", claim: vat-old, certainty: established, kind: built }
  - { year: 848, label: "Leo IV begins walls around St Peter’s", claim: vat-leonine, certainty: established, kind: built }
  - { year: 1506, label: "Work starts on the new St Peter’s on 18 April", claim: vat-new, certainty: established, kind: built }
  - { year: 1586, label: "Sixtus V moves the obelisk to the front of the basilica", claim: vat-obelisk, certainty: established, kind: built }
  - { year: 1626, label: "Urban VIII dedicates the new basilica on 18 November", claim: vat-new, certainty: established, kind: built }
  - { year: 1658, label: "Bernini begins St Peter’s Square", claim: vat-square, certainty: established, kind: built }
  - { year: 1929, label: "The Lateran Treaty creates Vatican City", claim: vat-1929, certainty: established, kind: event }
  - { year: 1940, label: "Excavations under the basilica reveal the necropolis", claim: vat-scavi, certainty: established, kind: event }
buildings:
  - { name: "Circus of Caligula and Nero", maps: "Piazza dei Protomartiri Romani, Roma", years: "1st century; ruins until 1450", status: lost, claim: vat-circus }
  - { name: "Vatican necropolis", maps: "Necropoli Vaticana, Roma", years: "1st–4th century", status: ruin, claim: vat-scavi }
  - { name: "Old St Peter’s", maps: "Basilica di San Pietro, Roma", years: "4th century to 1506", status: lost, claim: vat-old }
  - { name: "Leonine Wall", maps: "Passetto di Borgo, Roma", years: "848–852", status: ruin, claim: vat-leonine }
  - { name: "St Peter’s Basilica", years: "1506–1626", status: standing, claim: vat-new }
  - { name: "St Peter’s Square", years: "1658–1667", status: standing, claim: vat-square }
related: []
claims:
  - id: vat-ager
    text: "The Ager Vaticanus was the plain on the west bank of the Tiber outside the city; the name Vaticanus later came to mean the much smaller area of the Vatican Hill and today’s St Peter’s Square."
    certainty: established
    citations:
      - { source: wp-vatican-hill, locator: "Lead" }
      - { source: wp-circus-nero, locator: "Ager Vaticanus" }
  - id: vat-circus
    text: "Caligula built a circus in the area, later known as the Circus of Nero; it was the traditional site of St Peter’s martyrdom. Most of its ruins survived until 1450, when they were destroyed for the new basilica."
    certainty: established
    citations:
      - { source: wp-circus-nero, locator: "Lead" }
  - id: vat-obelisk
    text: "The red granite obelisk in St Peter’s Square, 25.5 metres tall, was brought to Rome by Caligula in AD 37 and moved to its present place on the orders of Pope Sixtus V in 1586."
    certainty: established
    citations:
      - { source: cia-vatican, locator: "Images" }
  - id: vat-peter
    text: "Roman law forbade burying the dead inside the city walls, so cemeteries grew along the roads outside; the Vatican necropolis lay on the south slope of the hill beside the circus. By tradition Peter was martyred in the circus and buried in that cemetery."
    certainty: interpretation
    citations:
      - { source: wp-vatican-necropolis, locator: "Origins of the necropolis" }
      - { source: wp-circus-nero, locator: "Lead" }
  - id: vat-old
    text: "In the early 4th century Constantine began the first St Peter’s over a cemetery that is the traditional site of Peter’s tomb, excavating part of the necropolis to make a level platform."
    certainty: established
    citations:
      - { source: wp-vatican-hill, locator: "History" }
      - { source: wp-vatican-necropolis, locator: "Origins of the necropolis" }
  - id: vat-leonine
    text: "Pope Leo IV expanded the city walls in 848 to 852 to protect St Peter’s and the Vatican, bringing the hill inside the city limits of Rome."
    certainty: established
    citations:
      - { source: wp-vatican-hill, locator: "History" }
  - id: vat-new
    text: "Planned in the 15th century by Pope Nicholas V and then by Julius II to replace the old basilica, the present St Peter’s was begun over it on 18 April 1506; its architects included Bramante, Michelangelo, Maderno and Bernini, and Pope Urban VIII solemnly dedicated it on 18 November 1626."
    certainty: established
    citations:
      - { source: wp-st-peters, locator: "Lead" }
  - id: vat-square
    text: "Bernini designed St Peter’s Square, built between 1658 and 1667."
    certainty: established
    citations:
      - { source: cia-vatican, locator: "Images" }
  - id: vat-scavi
    text: "Excavations under the basilica in 1940–1949 revealed parts of a Roman necropolis with tombs of the 1st to 4th century, along the Via Cornelia; in it the tomb of Peter was found."
    certainty: established
    citations:
      - { source: wp-vatican-necropolis, locator: "Lead" }
      - { source: vs-through-time, locator: "Vatican City through time" }
  - id: vat-1929
    text: "The Lateran Treaty of 11 February 1929 created Vatican City, an independent state of 44 hectares in the centre of Rome."
    certainty: established
    citations:
      - { source: cia-vatican, locator: "Images" }
  - id: vat-tacitus
    text: "Tacitus writes that after the fire of 64 Nero punished the Christians: covered with the skins of beasts they were torn by dogs, nailed to crosses, or burnt to serve as lights at night, and Nero offered his gardens for the spectacle while he gave a show in the circus."
    certainty: established
    citations:
      - { source: wp-tacitus-jesus, locator: "Annals 15.44" }
  - id: vat-fontana
    text: "Domenico Fontana moved the obelisk 260 metres to the centre of the square in a single day, 10 September 1586, after thirteen months of preparation, using 800 men, 160 horses and 45 winches; the sailor Benedetto Bresca is said to have shouted “Water on the ropes!” to stop them snapping. Its old bronze globe was believed to hold the ashes of Julius Caesar or Trajan."
    certainty: established
    citations:
      - { source: wp-vatican-obelisk, locator: "Relocation" }
sources: [wp-vatican-hill, wp-circus-nero, cia-vatican, wp-st-peters, wp-vatican-necropolis, vs-through-time, wp-tacitus-jesus, wp-vatican-obelisk]
---
## A swamp outside the city

The **Ager Vaticanus** was the low, damp land on the wrong side of the Tiber, outside the walls, with a modest hill behind it.{{c:vat-ager}} It was a place for villas, for gardens and, because Roman law forbade burials inside the city, for **tombs along the roads**.{{c:vat-peter}}


## Nero’s circus

**Caligula** built a private racetrack here, later known as the **Circus of Nero**, and set up an Egyptian obelisk in the middle of it.{{c:vat-circus}}{{c:vat-obelisk}} After the great fire of 64, Nero needed someone to blame. **Tacitus** describes what happened next in a few terrible lines: the Christians were sewn into animal skins and torn apart by dogs, nailed to crosses, or **burned as torches to light the night**, while Nero opened his gardens for the show and gave games in his circus.{{c:vat-tacitus}}

By tradition **St Peter** was among them, crucified in the circus and buried in the cemetery beside it.{{c:vat-peter}}

## A basilica on a grave

In the early 4th century **Constantine** did something extraordinary. He cut into the hillside and filled in a whole cemetery to make a level platform, so that a vast basilica could stand exactly over the grave believed to be Peter’s.{{c:vat-old}} In the 9th century Leo IV walled the area in, and the Vatican became part of the city.{{c:vat-leonine}}

On 18 April 1506 the first stone of the new **St Peter’s** was laid. It took 120 years and almost every great architect of the age, Bramante, Michelangelo, Maderno, Bernini.{{c:vat-new}}

{{img:colle-vaticano-p02}}

## Moving the needle

The obelisk Caligula had brought from Egypt was still standing beside the old basilica in 1586, when Sixtus V decided it should stand in front of the new one. **Domenico Fontana** spent thirteen months preparing, then moved the granite needle 260 metres in a single day, 10 September 1586, with **800 men, 160 horses and 45 winches**. The story goes that a sailor, **Benedetto Bresca**, shouted “**Acqua alle funi!**”, water on the ropes, and saved the day. The bronze ball on top was believed to hold the **ashes of Julius Caesar**.{{c:vat-fontana}}

{{img:colle-vaticano-p03}}

Bernini then wrapped the obelisk in his colonnade, built between 1658 and 1667, two arms reaching out to embrace the world.{{c:vat-square}}

## Under the floor

In the 1940s archaeologists dug under the basilica and found a **street of Roman tombs** from the 1st to the 4th century, along the old Via Cornelia, and among them the grave venerated as Peter’s.{{c:vat-scavi}} Since the Lateran Treaty of 1929 the hill has been the heart of the **smallest state in the world**, 44 hectares.{{c:vat-1929}}

{{img:colle-vaticano-p11}}

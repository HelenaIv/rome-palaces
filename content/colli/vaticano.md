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
  - { name: "Circus of Caligula and Nero", years: "1st century; ruins until 1450", status: lost, claim: vat-circus }
  - { name: "Vatican necropolis", years: "1st–4th century", status: ruin, claim: vat-scavi }
  - { name: "Old St Peter’s", years: "4th century to 1506", status: lost, claim: vat-old }
  - { name: "Leonine Wall", years: "848–852", status: ruin, claim: vat-leonine }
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
sources: [wp-vatican-hill, wp-circus-nero, cia-vatican, wp-st-peters, wp-vatican-necropolis, vs-through-time]
---

## Outside the walls

For most of ancient history the Vatican was not Rome at all. It was the Ager Vaticanus, the field across the Tiber, and the name shrank over the centuries to the low hill where St Peter’s now stands.{{c:vat-ager}} Caligula built a racetrack there, later called Nero’s circus,{{c:vat-circus}} and in AD 37 brought an Egyptian obelisk to Rome for it.{{c:vat-obelisk}}

## A grave by the racetrack

Roman law kept the dead outside the city, so tombs lined the road past the circus. By tradition Peter was killed in the circus and buried among them.{{c:vat-peter}} In the early 4th century Constantine levelled part of the cemetery and built a basilica with the grave at its heart.{{c:vat-old}} Between 848 and 852 Leo IV walled the basilica in, and the hill finally became part of the city.{{c:vat-leonine}}

## Starting again

Julius II decided to replace the old basilica rather than repair it. Work began on 18 April 1506; Bramante, Michelangelo, Maderno, Bernini and others took 120 years to finish it, and Urban VIII dedicated it on 18 November 1626.{{c:vat-new}} The obelisk, still standing beside the old circus, was moved in 1586 to the space in front,{{c:vat-obelisk}} and in 1658 Bernini began wrapping that space in his colonnades.{{c:vat-square}}

## A state of its own

In 1929 the Lateran Treaty turned the hill and its gardens into Vatican City, 44 hectares of independent state.{{c:vat-1929}} Eleven years later archaeologists dug beneath the basilica and found the Roman street of tombs where the story began.{{c:vat-scavi}}

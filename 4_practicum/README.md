# Practicum: hoe koelt lijm af?

[← terug naar het overzicht](../README.md)

**Onderzoeksvraag:** *kunnen we voorspellen hoe een gelegde lijmlaag afkoelt en hoeveel hij krimpt?*

Elke week beantwoord je een deel van die vraag. Je meet aan afkoelende lijm, je maakt een model in **Python**, en je bepaalt de onbekende parameters met de **kleinste-kwadratenmethode**. Wat je vindt, verzamel je in je **lijmpaspoort**. In week 6 komt alles samen.

**Lees eerst de [practicumhandleiding](TW2_DV_Practicumhandleiding_261208.pdf)**. Daarin staan de opzet, de veiligheid, de meetinstructies, de Python-opdrachten en het lijmpaspoort.

## Zo werk je

- Zes practica van 3 uur, één per week. Elk practicum hoort bij de theorie van die week.
- Groepjes van drie: één persoon doseert en bewaakt de veiligheid, één bedient de datalogger, één noteert en fotografeert.
- Elk groepje gebruikt de hele periode dezelfde soort lijmstift.
- We meten niet aan het lijmpistool, maar aan **de lijm**. Het pistool (met instelbare temperatuur) is alleen de bron van hete lijm.
- We lijmen zo veel mogelijk op **depron**, dat bijna geen warmte afvoert. Een thermokoppel leg je tussen twee strookjes depron in de lijm. Trek het eruit als de lijm nog lauw is.

| Tijd | Wat |
|:--|:--|
| 0:00-0:15 | uitleg, opstelling klaarzetten, rollen verdelen |
| 0:15-1:15 | meten |
| 1:15-2:30 | Python-opdrachten met jullie eigen meting |
| 2:30-3:00 | meetnotitie schrijven, lijmpaspoort aanvullen, opruimen |

**Meetnotitie:** na elk practicum lever je per groepje maximaal één A4 in, met jullie Python-bestand:

- de opstelling in twee zinnen en een foto;
- de grafiek van meting en model in één figuur;
- de gevonden parameter(s), met eenheid, en hoe je ze hebt bepaald;
- twee zinnen: waar wijkt het model af van de meting, en waarom?

Elke notitie wordt beoordeeld met *voldaan* of *niet voldaan*. Hoe dat meetelt, staat in de [studiewijzer](../1_studiewijzer/TW2_DV_studiewijzer_261208.pdf).

## De zes practica

| Week | Practicum | Python | Je bepaalt |
|:-:|:--|:--|:--|
| 1 | [P1 Een lijmdruppel koelt af](#p1-een-lijmdruppel-koelt-af) | `curve_fit`, Euler | τ en h |
| 2 | [P2 Een lijmstift in warm water](#p2-een-lijmstift-in-warm-water) | `solve_bvp` | m en h/k |
| 3 | [P3 Een dikke laag op aluminium](#p3-een-dikke-laag-op-aluminium) | reeksoplossing, `brentq` | α (en k) |
| 4 | [P4 Laag op laag](#p4-laag-op-laag) | eigen code: eindige differenties | wachttijd voor goede hechting |
| 5 | [P5 Verschillende ondergronden](#p5-verschillende-ondergronden) | eindige volumes, `least_squares` | k van de ondergrond |
| 6 | [P6 Krimp van een lijmstrip](#p6-krimp-van-een-lijmstrip) | eigen code: eindige elementen | h onder en αL |

### P1 Een lijmdruppel koelt af

- **Doel:** de afkoeling van een druppel lijm op depron meten en beschrijven met de afkoelwet van Newton. Daaruit volgen de tijdconstante τ en de warmteoverdrachtscoëfficiënt h.
- **Theorie:** week 1, DV van de eerste orde, de druppel als één blok, Euler.
- **Startbestand:** [p1_start.py](code/p1_start.py)
- **Voorbeeldmetingen:** [p1_druppels.csv](data/p1_druppels.csv) (overzicht), [r = 3 mm](data/p1_druppel_r3_T150.csv), [r = 5 mm](data/p1_druppel_r5_T150.csv), [r = 7 mm](data/p1_druppel_r7_T150.csv), [r = 5 mm, 120 °C](data/p1_druppel_r5_T120.csv)

### P2 Een lijmstift in warm water

- **Doel:** het stationaire temperatuurprofiel langs een lijmstift meten en vergelijken met de oplossing van een randwaardeprobleem. Daaruit volgt de verhouding h/k.
- **Theorie:** week 2, DV van de tweede orde, de wet van Fourier, de koelribvergelijking.
- **Startbestand:** [p2_start.py](code/p2_start.py)
- **Voorbeeldmetingen:** [profiel](data/p2_profiel.csv), [opwarmen op 10 mm](data/p2_opwarmen_x10.csv)

### P3 Een dikke laag op aluminium

- **Doel:** de temperatuur in een dikke lijmlaag meten terwijl die afkoelt op een koude aluminium plaat. Daaruit volgt de temperatuurvereffeningscoëfficiënt α = k/(ρc).
- **Theorie:** week 3, de warmtevergelijking, begin- en randvoorwaarden, de reeksoplossing.
- **Startbestand:** [p3_start.py](code/p3_start.py)
- **Voorbeeldmetingen:** [lijm A](data/p3_laag_lijmA.csv), [lijm B](data/p3_laag_lijmB.csv)

### P4 Laag op laag

- **Doel:** meten hoe warm de grens tussen twee lagen weer wordt als je een tweede laag lijm aanbrengt, en dat uitrekenen met eindige differenties. Net als bij een 3D-printer: hecht de nieuwe laag nog?
- **Theorie:** week 4, eindige differenties, Euler expliciet en impliciet, stabiliteit; Laplace voor twee lagen als twee blokken.
- **Startbestand:** [p4_start.py](code/p4_start.py)
- **Voorbeeldmetingen:** [tweede laag na 30 s](data/p4_laag_op_laag_t30.csv), [tweede laag na 90 s](data/p4_laag_op_laag_t90.csv)

### P5 Verschillende ondergronden

- **Doel:** meten hoe de ondergrond (multiplex, kurk, depron) de afkoeling bepaalt, en de warmtegeleidingscoëfficiënt k van de ondergrond schatten met een eindige-volumemodel en de kleinste-kwadratenmethode.
- **Theorie:** week 5, eindige volumes, het RC-netwerk, ongelijke cellen en materialen, energiebehoud.
- **Startbestand:** [p5_start.py](code/p5_start.py)
- **Voorbeeldmetingen:** [depron](data/p5_ondergrond_depron.csv), [kurk](data/p5_ondergrond_kurk.csv), [multiplex](data/p5_ondergrond_hout.csv)

### P6 Krimp van een lijmstrip

- **Doel:** de krimp van een afkoelende lijmstrip meten (op depron en op aluminium) en voorspellen met het temperatuurveld uit een eindige-elementenmodel. Daaruit volgt de lineaire uitzettingscoëfficiënt αL, en je ziet waarom een strip kromtrekt.
- **Theorie:** week 6, eindige elementen in 1D, de massamatrix; krimp en kromtrekken.
- **Startbestand:** [p6_start.py](code/p6_start.py)
- **Voorbeeldmetingen:** depron: [temperatuur](data/p6_strip_depron_temperatuur.csv), [lengte](data/p6_strip_depron_lengte.csv); aluminium: [temperatuur](data/p6_strip_alu_temperatuur.csv), [lengte](data/p6_strip_alu_lengte.csv)

## Python en data

- De startbestanden staan in [`code`](https://github.com/NicoBooij/Differentiaalvergelijkingen_toepassing-lijmpistool/tree/main/4_practicum/code), de voorbeeldmetingen in [`data`](https://github.com/NicoBooij/Differentiaalvergelijkingen_toepassing-lijmpistool/tree/main/4_practicum/data). Laat die twee mappen naast elkaar staan: de startbestanden lezen de data uit `../data/`.
- Het makkelijkst: download [alles als zip-bestand](https://github.com/NicoBooij/Differentiaalvergelijkingen_toepassing-lijmpistool/archive/refs/heads/main.zip) en open de map `4_practicum` in VS Code, Spyder of Jupyter. In Google Colab upload je het startbestand en de csv-bestanden en zet je bovenin `DATA = ""`.
- De startbestanden zijn verdeeld in blokken (`# %%`). Voer ze één voor één uit en vul in waar `TODO` staat.
- Zet jullie eigen metingen als csv in de map `data`, met de kolomnamen in de eerste regel (zoals in de voorbeeldbestanden), en verander de bestandsnaam in het startbestand.
- Mislukt een meting, gebruik dan de voorbeeldmeting.

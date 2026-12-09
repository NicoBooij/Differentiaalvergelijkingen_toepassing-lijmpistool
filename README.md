# Differentiaalvergelijkingen: de warmtevergelijking

**Casus: hete lijm die afkoelt.** Module voor tweedejaars studenten bachelor engineering (TW2).

Smeltlijm is een thermoplast, net als het filament van een 3D-printer: je smelt het, legt het neer, en het koelt af en krimpt. In deze module leer je de warmtevergelijking afleiden en oplossen, met de hand en numeriek. Elke week meet je in het practicum aan afkoelende lijm. Met Python fit je een model aan je eigen meting. Zo ben je voorbereid op onderzoek naar de warmte in grote 3D-printers.

## Waar begin je?

1. **[Studiewijzer](1_studiewijzer/TW2_DV_studiewijzer_261208.pdf)**: lees deze eerst. Hier staan de leeruitkomsten, de weekplanning en hoe je de module haalt.
2. **[Lesdocument](2_lesdocument/)**: de theorie per week, met opgaven, uitwerkingen en het formuleblad.
3. **[Practicum](4_practicum/)**: elke week een meting aan lijm, met een Python-startbestand en voorbeeldmetingen.
4. **[Presentaties](3_presentaties/)**: de dia's van de theorielessen.
5. **[Toetsen](5_toetsen/)**: de formatieve toetsen en het oefententamen.

## Weekoverzicht

| Week | Theorie | Practicum | Dia's |
|:-:|:--|:--|:-:|
| 1 | Een lijmdruppel als één blok: DV 1e orde, kleinste kwadraten, Euler | [P1 Een lijmdruppel koelt af](4_practicum/README.md#p1-een-lijmdruppel-koelt-af) | [week 1](3_presentaties/TW2_DV_Presentatie_Week1_261208.pdf) |
| 2 | Warmte langs een lijmstift: DV 2e orde, wet van Fourier, koelrib | [P2 Een lijmstift in warm water](4_practicum/README.md#p2-een-lijmstift-in-warm-water) | [week 2](3_presentaties/TW2_DV_Presentatie_Week2_261208.pdf) |
| 3 | De warmtevergelijking in een lijmlaag: randvoorwaarden, reeksoplossing | [P3 Een dikke laag op aluminium](4_practicum/README.md#p3-een-dikke-laag-op-aluminium) | [week 3](3_presentaties/TW2_DV_Presentatie_Week3_261208.pdf) |
| 4 | Eindige differenties, stabiliteit; Laplace voor twee lagen | [P4 Laag op laag](4_practicum/README.md#p4-laag-op-laag) | [week 4](3_presentaties/TW2_DV_Presentatie_Week4_261208.pdf) |
| 5 | Eindige volumes: lijm op een ondergrond | [P5 Verschillende ondergronden](4_practicum/README.md#p5-verschillende-ondergronden) | [week 5](3_presentaties/TW2_DV_Presentatie_Week5_261208.pdf) |
| 6 | Eindige elementen; krimp en kromtrekken | [P6 Krimp van een lijmstrip](4_practicum/README.md#p6-krimp-van-een-lijmstrip) | [week 6](3_presentaties/TW2_DV_Presentatie_Week6_261208.pdf) |
| 7 | Tentamen | | |

In week 2 tot en met 6 maak je een [formatieve toets](5_toetsen/) over de stof van de week ervoor.

## Alle bestanden

| Onderdeel | Bestand |
|:--|:--|
| Studiewijzer | [TW2_DV_studiewijzer_261208.pdf](1_studiewijzer/TW2_DV_studiewijzer_261208.pdf) |
| Lesdocument (week 1-6) | [TW2_DV_Lessen_261208.pdf](2_lesdocument/TW2_DV_Lessen_261208.pdf) |
| Uitwerkingen van de opgaven | [TW2_DV_Uitwerkingen_261208.pdf](2_lesdocument/TW2_DV_Uitwerkingen_261208.pdf) |
| Formuleblad (ook bij het tentamen) | [TW2_DV_Formuleblad_261208.pdf](2_lesdocument/TW2_DV_Formuleblad_261208.pdf) |
| Practicumhandleiding | [TW2_DV_Practicumhandleiding_261208.pdf](4_practicum/TW2_DV_Practicumhandleiding_261208.pdf) |
| Python-startbestanden | [4_practicum/code](4_practicum/README.md#python-en-data) |
| Voorbeeldmetingen | [4_practicum/data](4_practicum/README.md#python-en-data) |
| Oefententamen | [TW2_DV_Oefententamen_261208.pdf](5_toetsen/oefententamen/TW2_DV_Oefententamen_261208.pdf) |

**Alles in één keer downloaden:** [zip-bestand](https://github.com/NicoBooij/Differentiaalvergelijkingen_toepassing-lijmpistool/archive/refs/heads/main.zip). Dan heb je ook de Python-bestanden en de data in de goede mappen.

## Hulpmiddelen

- Bij het tentamen en de formatieve toetsen: grafische rekenmachine (GRM) en het formuleblad.
- In het practicum: Python (numpy, scipy, matplotlib), in VS Code, Spyder, Jupyter of Google Colab.
- Ter verdieping: J. van Kan, A. Segal, F. Vermolen, *Numerical Methods in Scientific Computing*, 2e druk, TU Delft OPEN Publishing, 2023 (vrij te downloaden).

## Licentie

(c) 2026 Nico Booij. Dit lesmateriaal valt onder [CC BY 4.0](LICENSE.md): je mag het delen en bewerken, als je de maker vermeldt.

Versie 8 december 2026.

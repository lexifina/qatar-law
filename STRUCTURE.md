# Structure

The law of Qatar from Al Meezan (Ministry of Justice), laid out by kind and year as Al Meezan files it
(`legislations/<kind>/<year>/<number>`).

```
<kind>/<year>/<kind>-<year>-<number>/   An act, one file per article (law/2004/law-2004-14/art-079.md is Article 79 of
                                        the Labour Law, Law No. 14 of 2004); a .md file in place of the folder where
                                        the act is one text
constitution/<year>/                    The constitutions: constitution/1972/constitution-1972-0/ (the Amended
                                        Provisional Constitution) and constitution/2004/dustur/ (the permanent
                                        Constitution, with the 2024 amendments)
law/2004/qanun-al-uqubat/               The Penal Code (Law No. 11 of 2004), under its own name
law/2016/himayat-al-bayanat-al-shakhsiya/
                                        Law No. 13 of 2016 on the protection of personal data, under its own name
الأحكام/<court>/                         Judgments (Court of Cassation, Investment and Trade Court, Qatar International Court)
الاتفاقيات-الدولية/<year>/               International agreements
الفتاوى-القانونية/<year>/                Legal opinions
data/                                   Tables, renames.json (each moved folder and its folder now) and
                                        paths.json (the 2026-12-17 moves, for the shared publisher)
tools/                                  on.py (the law on a day) and the builder's scripts
vulnerabilities/, visualisations/       global-law's detectors and charts
```

Kinds: law, decree-law, decree, emiri-decision, emiri-order, cabinet-decision, prime-minister-decision,
ministerial-decision, decision, public-prosecutor-decision, the supreme council's and boards' decisions, and the
smaller kinds Al Meezan uses (announcement, document, articles-of-association, rules, ...).

## Layout changes

- 3 December 2026: 1,711 acts that sat as top-level folders moved under their kind and year (`data/renames.json`).
- 17 December 2026: the last three, which had kept their own names, moved likewise, keeping their names: `dustur/` to
  `constitution/2004/dustur/`, `qanun-al-uqubat/` to `law/2004/qanun-al-uqubat/` and `himayat-al-bayanat-al-shakhsiya/`
  to `law/2016/himayat-al-bayanat-al-shakhsiya/`. The move is one commit of pure renames (`Kind: documentation`);
  commits before it hold them at their old paths. `tools/on.py` reads an act by its old or new path across both moves
  (`python tools/on.py 2015-01-01 qanun-al-uqubat art-333`).

Education fell from one US bachelor's degree in five to one in 23 between 1970-71 and 2021-22; health rose from 3% to 13% and computer science from 0.3% to 5%, and business is the largest field. This dataset gives how many bachelor's degrees US colleges awarded in each field of study each year, from the NCES.

This is a frozen snapshot of the 2023 Digest of Education Statistics, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **The fall of education degrees.** 176,000 bachelor's degrees in education were awarded in 1970-71, 21% of the total; in 2021-22, 89,000, or 4.4%.
- **Business, health and computing rose.** Business degrees grew from 115,000 to 375,000 (19% of all degrees, the largest field), health professions from 25,000 to 264,000 (13%), and computer science from 2,400 to 109,000 (5%).
- **More than twice as many graduates.** US colleges awarded 2.0 million bachelor's degrees in 2021-22, against 840,000 in 1970-71; English degrees fell from 64,000 to 33,000.

## Data

### data/us-bachelors-degrees-by-field.csv

One row per field of study (33 fields including an 'other and not classified' row, plus the total) and academic year (1970-71, every five years to 2005-06, then each year 2012-13 to 2021-22): bachelor's degrees conferred and the field's share of all bachelor's degrees that year.

## Caveats

- **Selected years**: the table skips years before 2012-13.
- **Fields are NCES groupings** of the Classification of Instructional Programs; a few combine related fields (footnotes in the source), and classification changes over the decades shift degrees between fields.
- **50 states and DC**: postsecondary institutions in federal student aid (Title IV) programs, plus the US service academies.
- **2021-22 figures are provisional.**

## Source and licence

Source: US Department of Education, National Center for Education Statistics, Digest of Education Statistics 2023, Table 322.10 (https://nces.ed.gov/programs/digest/d23/tables/dt23_322.10.asp), downloaded 19 December 2026; `archive/tabn322.10.xlsx` is the file as downloaded.

Licence: public domain, a work of the US federal government. Please credit NCES.

## Upkeep

Frozen snapshot of the 2023 Digest edition; a later edition was not published at the time of retrieval. To update, point `scripts/fetch.sh` at the new edition, run `python3 scripts/build.py` (needs openpyxl) and update the figures quoted here.

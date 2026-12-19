# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/us-bachelors-degrees-by-field.csv')))
g=lambda f,y: next(x for x in r if x['field']==f and x['academic_year']==y)
for f in ('Education','Business','Health professions and related programs','Computer and information sciences and support services','English language and literature/letters','Total'):
    print(f, g(f,'1970-71')['degrees'], g(f,'1970-71')['share_pct'], g(f,'2021-22')['degrees'], g(f,'2021-22')['share_pct'])
PY
```

Expected: Education 176,307 (21.00%) -> 89,410 (4.44%, about 1 in 23); Business 115,396 -> 375,418 (18.63%, largest); Health 25,221 (3.00%) -> 263,765 (13.09%); Computer science 2,388 (0.28%) -> 108,503 (5.38%); English 63,914 -> 33,429; Total 839,730 -> 2,015,035. Fields sum to Total in every year.

# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

Je n'ai pas eu accès à un terminal Bloomberg, donc ce document s'appuie sur le jeu de données d'exemple fourni par le prof.

- Source : data/sample/bloomberg_reference_sample.json
- Référence : labs/10_BLOOMBERG_INSTRUCTOR_REFERENCE.md
- Live connectivity : not demonstrated

## Market instruments

| Role | Canonical ticker | Bloomberg identifier |
|---|---|---|
| Instrument | AAPL | AAPL US Equity |
| Benchmark | SP500 | SPX Index |

Dans le fichier d'exemple, la série de l'action a `provider_identifier = AAPL US Equity` et `canonical_ticker = AAPL`. Celle de l'indice a `provider_identifier = SPX Index` et `canonical_ticker = SP500`. Les deux séries ont 21 observations, du 2026-09-01 au 2026-09-30.

## Field mapping

| MarketPulse field | Source field or mapping | Status / notes |
|---|---|---|
| date | observation_date | texte au format AAAA-MM-JJ, gardé tel quel |
| ticker | application mapping | AAPL ou SP500, pris dans canonical_ticker et jamais dans l'identifiant Bloomberg |
| open | open_value | converti en float |
| high | high_value | converti en float |
| low | low_value | converti en float |
| close | close_value | converti en float |
| volume | volume_value | converti en int, vaut 0 pour SPX Index |

Les clés observation_date, open_value, high_value, low_value, close_value et volume_value sont des clés pédagogiques du fichier d'exemple. Ce ne sont pas des mnémoniques Bloomberg LIVE, et aucun nom de champ Bloomberg n'a été inventé ici.

## TD10 handoff

- Access mode : APPROVED_SAMPLE
- Instrument identifier : AAPL US Equity (ticker MarketPulse AAPL)
- Benchmark identifier : SPX Index (ticker MarketPulse SP500)
- Date representation : chaîne AAAA-MM-JJ dans observation_date
- Input structure : un objet JSON avec une liste series. Chaque série contient role, canonical_ticker, provider_identifier et une liste observations
- Missing fields : aucun, les 21 observations de chaque série sont complètes
- Special normalization notes : le volume de SPX Index vaut toujours 0, et certains nombres sont écrits sans décimale (248 au lieu de 248.0), il faut donc les convertir en float
- Expected canonical reference : data/sample/bloomberg_reference_expected.json

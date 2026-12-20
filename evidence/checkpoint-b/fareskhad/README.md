# Checkpoint B - fareskhad

Fares Khaddoudi (@fareskhad), depot fareskhad/esilv-marketpulse. Je refais le module en rattrapage, seul et sans groupe de TD.

## Captures

- 01_pull_request.png : ma PR #14 du TD05 (feat: display market metadata), ouverte depuis la branche feature/display-market-metadata vers main, avec sa description.
- 02_code_review.png : la review de la PR #14 par Lina Abbes (@abbeslina-create), qui a approuve avec un commentaire sur ce qu'elle a verifie.
- 03_yahoo_market_data.png : python src/main.py avec Yahoo Finance via yfinance (TD08), 1 month et Daily, AAPL et SP500 du 2026-11-19 au 2026-12-18.
- 04_instrument_benchmark.png : la comparaison AAPL contre SP500 calculee avec analytics.py (TD07), avec le rendement, la performance relative et la base 100.

## Ce que j'ai fait du TD05 au TD08

- TD05 : branche feature/display-market-metadata et PR #14 qui affiche le marche de chaque actif
- TD06 : Lina a relu et approuve ma PR #14. J'ai relu sa PR #4 dans le depot Russell-9/esilv-marketpulse-g04-groupe20 et je l'ai approuvee avec un commentaire
- TD07 : script de validation (PR #15), comparaison dans main.py avec normalize_price_row et align_series (PR #16), commentaire sans ticker dans analytics.py (PR #17)
- TD08 : src/providers/yahoo_provider.py, SP500 devient ^GSPC seulement pour Yahoo (PR #18)

## Ce que j'ai compris

- Une PR sert a montrer un changement avant de l'ajouter a main. Le reviewer regarde Files changed et dit ce qu'il a verifie, pas seulement "ok".
- analytics.py ne connait aucun ticker. Il recoit des lignes au meme format, quelle que soit la source, donc les memes calculs marchent pour le CSV et pour Yahoo.
- Chez Yahoo le S&P 500 s'appelle ^GSPC. Le provider fait la traduction et le reste du programme continue d'utiliser SP500.

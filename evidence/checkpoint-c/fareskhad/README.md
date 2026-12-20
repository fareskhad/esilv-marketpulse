# Checkpoint C - fareskhad

Fares Khaddoudi (@fareskhad), depot fareskhad/esilv-marketpulse. Je refais le module en rattrapage, seul et sans groupe de TD.

La version finale est le commit 6d075fa sur main (PR #22), avec le dernier tag v0.8.0. Le provider final est Yahoo Finance via yfinance.

## Captures

- 01_final_market_data.png : python src/main.py lance depuis un clone neuf, avec Yahoo Finance, 1 month et Daily. AAPL contre SP500 du 2026-11-19 au 2026-12-18, AAPL fait -3.28 % et SP500 +1.75 %, soit -5.03 points.
- 02_dash_dashboard.png : python src/dashboard.py avec les memes donnees Yahoo. On voit le provider, la periode, les trois indicateurs et les deux courbes en base 100.
- 03_final_pull_request.png : la PR #20 du TD10 (feat: add Bloomberg provider boundary), ouverte et mergee par moi.
- 04_reproducible_run.png : clone neuf dans /tmp/marketpulse-repro, environnement virtuel vide, pip install -r requirements.txt, 13 tests passes puis lancement du programme.

## Ce que j'ai fait du TD09 au TD12

- TD09 : docs/BLOOMBERG_FIELD_MAPPING.md en mode APPROVED_SAMPLE (PR #19)
- TD10 : src/providers/bloomberg_provider.py et build_market_snapshot dans main.py (PR #20, v0.7.0)
- TD11 : src/dashboard.py, qui affiche le snapshot sans refaire de calcul (PR #21, v0.8.0)
- TD12 : provider final Yahoo, README de lancement et test sur un clone neuf (PR #22)

## Limites

- Je n'ai pas de terminal Bloomberg. Le provider Bloomberg lit le fichier d'exemple du prof (APPROVED_SAMPLE), ce n'est pas une connexion LIVE.
- Les donnees Yahoo changent chaque jour. Les chiffres des captures datent du 20/12/2026.
- Je fais les TD seul, donc mes PR n'ont pas ete relues par un autre etudiant avant le merge. Chaque PR a seulement ete validee par la CI (lint et test).

## Ce que j'ai compris

- Le provider est le seul endroit qui connait les identifiants d'une source (^GSPC chez Yahoo, SPX Index chez Bloomberg). Le reste du code utilise AAPL et SP500.
- build_market_snapshot fait les calculs une seule fois. Le terminal et le dashboard affichent ce meme resultat, donc ils donnent toujours les memes chiffres.
- Le projet est reproductible si quelqu'un peut le cloner, installer les dependances avec requirements.txt et le lancer en suivant le README, sans rien faire d'autre.

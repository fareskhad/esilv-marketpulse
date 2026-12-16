# Checkpoint A - fareskhad

Fares Khaddoudi (@fareskhad), depot fareskhad/esilv-marketpulse. Je refais le module en rattrapage, donc je suis seul, sans groupe de TD.

## Captures

- 01_terminal_python.png : pwd, python --version (3.14.2) puis python src/main.py. On voit AAPL et SP500 avec 21 observations, les premieres et dernieres dates et les closes.
- 02_git_status_log.png : git status (working tree clean) et git log avec mes commits du TD02-TD03 et du TD04.
- 03_branch_merge.png : git branch, git branch --merged et git log --graph juste apres le merge de feature/display-observation-dates dans main. La branche n'etait pas encore supprimee.

## Ce que j'ai fait

- TD01 : j'ai pris en main le terminal (pwd, ls, cd, cat, head, grep, wc) et ajoute TEAM.md (PR #10).
- TD02 : main.py affiche le premier et le dernier close en float, avec une seule fonction display_market_summary pour l'action et l'indice.
- TD03 : avant de commit j'ai regarde git status et git diff, puis git diff --staged apres le git add. J'ai verifie le commit avec git log et git show (PR #11).
- TD04 : j'ai cree la branche feature/display-observation-dates pour afficher les dates, compare avec main (git diff main..feature/display-observation-dates) puis merge en local (PR #12).

## Ce que j'ai compris

- Une branche sert a travailler sans toucher main tant que ce n'est pas pret.
- Mon merge local etait un fast-forward. main n'avait pas bouge depuis que j'avais cree la branche, donc git a juste avance main jusqu'a mon commit, sans creer de commit de merge.
- Un conflit arrive quand deux branches changent les memes lignes. Git ne sait pas laquelle garder, alors il met des marqueurs <<<<<<< ======= >>>>>>> dans le fichier. Il faut choisir la bonne version, enlever les marqueurs, faire git add puis finir le merge avec git commit.

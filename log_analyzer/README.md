# Log Analyzer 
un petit projet Python pour analyser des fichiers de logs Apache/Nginx.

## Installation 
clonez le projet
```bash
pip install -r requirements.txt

## Structure 
-logs/ : contient le fichier de logs access.log
-output/ : Rapports générés (CSV, PNG)
-src/ : code source du parser
-main.py : Script principal

## utilisation 
python main.py

## Résultats 
-output/report.csv : rapport des IPs et codes HTTP
-output/report.png : Graphique des requêtes par heure
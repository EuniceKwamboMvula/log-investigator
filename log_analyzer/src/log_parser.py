
import re 
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

#expression régulière pour parser les logs Apache/Nginx classiques
LOG_PATTERN = re.compile(
    r'(?P<ip>\d+\.\d+\.\d+\.\d+)\s-\s-\s'
    r'\[(?P<datetime>[^\]]+)\]\s'
    r'"(?P<method>\w+)\s(?P<url>\S+)\sHTTP/(?P<http_version>[\d.]+)"\s'
    r'(?P<status>\d{3})\s(?P<size>\d+|-)'
    )
def parse_log(file_path):
    """
    Lit un fichier de logs et retourne un DataFrame Pandas.
    """
    records = []
    with open(file_path, 'r', encoding="utf-8") as f:
        for line in f:
            match = LOG_PATTERN.match(line)
            if match:
                data = match.groupdict()
                #convertir la data
                data["datetime"] = datetime.strptime(
                    data["datetime"].split()[0], "%d/%b/%Y:%H:%M:%S"
                    )
                #convertir status et size
                data["status"]= int(data["status"])
                data["size"] = 0 if data["size"] == "_" else int(data["size"])
                records.append(data)
    return pd.DataFrame(records)

def analyze_logs(df, output_dir="output"):
    """
    Analyse les logs et génère un rapprt CSV + graphiques.
    """
    #top 10 IP les plus actives
    top_ips = df["ip"].value_counts().head(10)
    
    #codes HTTP
    status_counts = df["status"].value_counts()
    
    #Activité horaire
    df["hour"] = df["datetime"].dt.hour
    hourly_requests = df.groupby("hour").size()
    
    #Sauvegarder un rapport CSV
    report = pd.DataFrame({
        "Top_IPs": top_ips,
        "Status_Codes": status_counts
        })
    report.to_csv(f"{output_dir}/report.csv", index=True)
    
    #Graphique activité horaire
    plt.figure(figsize=(8, 5))
    hourly_requests.plot(kind="bar")
    plt.title("Nombre de raquêtes par heure")
    plt.xlabel("Heure de la journée")
    plt.ylabel("Nombre de requêtes")
    plt.tight_layout()
    plt.savefig(f"{output_dir}/report.png")
    
    print("Rapport généré dans le dossier output/")
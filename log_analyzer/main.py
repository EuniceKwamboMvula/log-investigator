

from src.log_parser import parse_log, analyze_logs

if __name__ == "__main__":
    log_file = "logs/access.log"
    output_dir = "output"
    
    print("Parsing du fichier de logs ...")
    df=parse_log(log_file)
    
    print("Exemple des 5 premières lignes :")
    print(df.head())
    
    print("Analyse des logs ...")
    analyze_logs(df, output_dir=output_dir)
    
    print("Analyse terminée Avec succès !")
    
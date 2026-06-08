import kagglehub
import pandas as pd
import os

path = kagglehub.dataset_download("hamnamunir/pakistan-education-system-dataset-2022-2025")
df = pd.read_csv(f"{path}/pakistan_education_system.csv")

# --- ETAPA 1: salvar em Parquet particionado por ano ---
output_path = "dados_parquet"

for ano in df['year'].unique():
    df_ano = df[df['year'] == ano]
    
    os.makedirs(f"{output_path}/{ano}", exist_ok=True)
    df_ano.to_parquet(f"{output_path}/{ano}/dados.parquet", index=False)
    
    print(f"Ano {ano}: {len(df_ano)} linhas salvas")

print("\nEstrutura criada:")
for ano in sorted(os.listdir(output_path)):
    tamanho = os.path.getsize(f"{output_path}/{ano}/dados.parquet")
    print(f"  dados_parquet/{ano}/dados.parquet — {tamanho/1024:.1f} KB")
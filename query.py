import duckdb

conn = duckdb.connect()

# --- CONSULTA 1: visão geral por ano ---
print("=== Total de escolas e médias por ano ===")
print(conn.execute("""
    SELECT
        year,
        COUNT(*) as total_escolas,
        ROUND(AVG(total_enrollment), 0) as media_alunos,
        ROUND(AVG(pass_rate_pct), 1) as media_aprovacao_pct,
        ROUND(AVG(dropout_rate_pct), 1) as media_evasao_pct
    FROM read_parquet('dados_parquet/*/dados.parquet')
    GROUP BY year
    ORDER BY year
""").df().to_string(index=False))

# --- CONSULTA 2: comparativo YoY (ano vs ano anterior) ---
print("\n=== Crescimento de matrícula ano a ano ===")
print(conn.execute("""
    WITH por_ano AS (
        SELECT
            year,
            SUM(total_enrollment) as total_alunos
        FROM read_parquet('dados_parquet/*/dados.parquet')
        GROUP BY year
    )
    SELECT
        year,
        total_alunos,
        LAG(total_alunos) OVER (ORDER BY year) as ano_anterior,
        ROUND(
            (total_alunos - LAG(total_alunos) OVER (ORDER BY year)) * 100.0
            / LAG(total_alunos) OVER (ORDER BY year), 1
        ) as crescimento_pct
    FROM por_ano
    ORDER BY year
""").df().to_string(index=False))

# --- CONSULTA 3: comparativo por província ---
print("\n=== Taxa de aprovação por província e ano ===")
print(conn.execute("""
    SELECT
        province,
        ROUND(AVG(CASE WHEN year = 2022 THEN pass_rate_pct END), 1) as aprovacao_2022,
        ROUND(AVG(CASE WHEN year = 2023 THEN pass_rate_pct END), 1) as aprovacao_2023,
        ROUND(AVG(CASE WHEN year = 2024 THEN pass_rate_pct END), 1) as aprovacao_2024,
        ROUND(AVG(CASE WHEN year = 2025 THEN pass_rate_pct END), 1) as aprovacao_2025
    FROM read_parquet('dados_parquet/*/dados.parquet')
    GROUP BY province
    ORDER BY province
""").df().to_string(index=False))
# B3 Risk Intelligence — Power BI Project (PBIP)

Projeto Power BI em formato PBIP com report PBIR e modelo semântico TMSL (`model.bim`).

## Abrir
Abra `B3_Risk_Intelligence.pbip` no Power BI Desktop. O arquivo é um atalho para `B3_Risk_Intelligence.Report`, que referencia `B3_Risk_Intelligence.SemanticModel` por caminho relativo.

## Páginas
1. Visão Executiva
2. Monitor de KRIs
3. Riscos & Controles
4. Stress & Qualidade

## Dados
O modelo incorpora tabelas sintéticas diretamente via Power Query M (`#table`) para não depender de caminhos locais. A base bruta de 18 mil eventos permanece em `../../data/risk_events.csv` e os visuais usam os agregados do case.

## Tema
`B3_Risk_Theme_B3.json` acompanha o projeto para importação pelo Power BI Desktop. Logos oficiais fornecidos pelo usuário estão em `brand/`.

> Case demonstrativo. Não contém dados internos da B3.

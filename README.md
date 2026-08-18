# B3 Risk Intelligence

Projeto demonstrativo de **Risk Analytics / Data Analytics** desenvolvido como case de portfólio para uma posição de **Analista de Dados Sênior — Riscos**.

> **Importante:** todos os dados são sintéticos. Este é um projeto independente, não oficial e não afiliado à B3. Não contém dados internos, confidenciais ou operacionais da companhia.

## Visão do projeto

O case conecta gestão de riscos, analytics e governança em uma única solução, cobrindo:

- KRIs e monitoramento de apetite/tolerância;
- risco inerente e residual;
- eventos de risco, perdas e causa-raiz;
- controles e efetividade;
- planos de mitigação e decision queue;
- Data Quality e lineage;
- stress testing e Monte Carlo;
- Databricks / Lakehouse / Delta;
- SQL, Python, PySpark e DAX;
- Power BI Project (`.pbip`);
- processos AS-IS e TO-BE em BPMN.

## Dashboard interativo

O arquivo [`index.html`](index.html) está na raiz e foi preparado para **GitHub Pages**.

Também existe uma versão totalmente standalone em [`dist/B3_Risk_Intelligence_PRO_STANDALONE.html`](dist/B3_Risk_Intelligence_PRO_STANDALONE.html).

## Processos de Riscos

### AS-IS

![Processo AS-IS](processos/B3_Riscos_AS_IS.png)

### TO-BE

![Processo TO-BE](processos/B3_Riscos_TO_BE.png)

Os arquivos editáveis dos processos estão disponíveis em `.bpmn`, `.drawio` e `.svg` na pasta [`processos/`](processos/).

## Power BI / PBIP

O projeto Power BI está em:

```text
powerbi/B3_Risk_Intelligence_PBIP/
```

Estrutura principal:

```text
B3_Risk_Intelligence_PBIP/
├── B3_Risk_Intelligence.pbip
├── B3_Risk_Intelligence.Report/
├── B3_Risk_Intelligence.SemanticModel/
├── B3_Risk_Theme_B3.json
└── brand/
```

Para abrir no Power BI Desktop, mantenha toda a estrutura da pasta e abra `B3_Risk_Intelligence.pbip`.

## Stack

`SQL` · `Python` · `Pandas` · `NumPy` · `PySpark` · `Databricks` · `Delta Lake` · `Power BI` · `DAX` · `BPMN` · `Data Quality` · `Risk Analytics`

## Componentes

```text
.
├── index.html
├── assets/
├── data/
├── src/
├── sql/
├── notebooks/
├── powerbi/
├── processos/
├── docs/
└── tests/
```

### Dados sintéticos

- 18.000 eventos de risco;
- 14 KRIs;
- 20 meses de histórico;
- 120 riscos;
- 60 controles;
- 75 ações de mitigação;
- 5 cenários de stress.

## Analytics disponíveis

- Decision Queue executiva;
- KRI Detail e forecast;
- matriz de risco 5×5;
- risco residual versus apetite;
- Pareto de causa-raiz;
- aging de eventos;
- efetividade de controles;
- stress testing;
- Monte Carlo com 10.000 simulações;
- Expected Loss, VaR95 e VaR99;
- Data Quality Gate;
- lineage e rastreabilidade;
- Bronze / Silver / Gold / Risk Mart.

## Executar testes

```bash
pip install -r requirements.txt
pytest -q
```

## Publicar no GitHub Pages

Depois de subir os arquivos para a branch principal do repositório:

1. Abra **Settings** no GitHub.
2. Entre em **Pages**.
3. Em **Build and deployment**, selecione **Deploy from a branch**.
4. Escolha a branch principal e a pasta `/ (root)`.
5. Salve.

Como `index.html` já está na raiz, o dashboard será a página inicial do projeto.

## Observação sobre marca

A identidade visual foi construída com base nos materiais de marca fornecidos para o desenvolvimento do case. Os arquivos de marca permanecem apenas como parte contextual deste projeto demonstrativo.

## Disclaimer

Projeto não oficial e não afiliado à B3.


## Composição técnica do repositório

O projeto foi estruturado para que o GitHub reflita a arquitetura real da solução, e não um único build HTML standalone. O `index.html` permanece na raiz para o GitHub Pages, enquanto Python, SQL, JavaScript, Databricks/PySpark, PBIP e BPMN ficam separados por responsabilidade. Artefatos gerados são identificados em `.gitattributes` para não distorcer o gráfico de linguagens do GitHub.

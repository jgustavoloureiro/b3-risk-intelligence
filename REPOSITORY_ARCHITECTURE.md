# Repository Architecture

Este repositório separa **produto analítico**, **motor de risco**, **camada de dados**, **Power BI** e **processos BPMN**.

## Camadas

- `index.html` + `assets/`: interface do case e GitHub Pages.
- `src/`: regras analíticas em Python para risco residual, KRI, qualidade e priorização.
- `notebooks/`: rotinas Databricks/PySpark para ingestão, stress testing, Monte Carlo e event analytics.
- `sql/`: consultas analíticas da camada Gold/Risk Mart.
- `powerbi/`: projeto PBIP, semantic model, DAX e tema B3.
- `processos/`: processos AS-IS e TO-BE em BPMN, Draw.io, SVG e PNG.
- `data/`: dados sintéticos do case.
- `tests/`: testes automatizados do motor analítico.
- `dist/`: build HTML standalone gerado para uso offline.

## GitHub Linguist

O arquivo `dist/B3_Risk_Intelligence_PRO_STANDALONE.html` é um **build gerado** que consolida HTML, CSS, JavaScript e dados em um único arquivo para execução offline. Ele não representa a composição real do código-fonte e, por isso, é marcado como `linguist-generated` em `.gitattributes`.

O mesmo vale para `assets/js/data.js`, que é um artefato gerado a partir das bases sintéticas. A interface continua sendo publicada pelo `index.html` da raiz, mas o gráfico de linguagens do GitHub passa a refletir melhor o trabalho efetivamente desenvolvido no projeto.

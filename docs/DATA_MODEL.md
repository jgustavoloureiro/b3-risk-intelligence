# Modelo analítico

## Fatos
- `FactKRI`: período, KRI, valor, status, exposição, forecast.
- `FactRiskEvent`: evento, severidade, causa-raiz, perda, duração, detecção.
- `FactRisk`: risco inerente/residual, apetite, tendência.
- `FactControlTest`: design, operação, efetividade, resultado.
- `FactMitigationAction`: criticidade, prazo, progresso e redução esperada.
- `FactDQ`: dataset, dimensão, score e threshold.

## Dimensões
Data, Domínio de Risco, Owner, KRI, Controle, Sistema Fonte, Unidade de Negócio e Cenário.

## Princípios
Grão explícito, chaves estáveis, SCD para cadastros relevantes, histórico imutável na Bronze, conformidade na Silver e métricas governadas na Gold.

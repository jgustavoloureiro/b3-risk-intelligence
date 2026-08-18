# Medidas DAX sugeridas — modelo de Riscos

```DAX
KRI Atual =
VAR _Periodo = MAX(FactKRI[Period])
RETURN CALCULATE(MAX(FactKRI[Value]), FactKRI[Period] = _Periodo)

KRIs Fora da Faixa Verde =
CALCULATE(DISTINCTCOUNT(FactKRI[KRI_ID]), FactKRI[Status] <> "Verde")

KRIs Críticos =
CALCULATE(DISTINCTCOUNT(FactKRI[KRI_ID]), FactKRI[Status] = "Vermelho")

Risk Exposure Index =
DIVIDE(
    SUMX(FactKRI, FactKRI[Exposure_Score] * FactKRI[Weight]),
    SUM(FactKRI[Weight])
)

Riscos Fora do Apetite =
CALCULATE(DISTINCTCOUNT(FactRisk[Risk_ID]), FactRisk[Appetite_Status] = "Fora")

Riscos Piorando =
CALCULATE(DISTINCTCOUNT(FactRisk[Risk_ID]), FactRisk[Trend] = "Piorando")

Efetividade Controles % =
AVERAGE(FactControls[Effectiveness])

Controles para Revisão =
CALCULATE(
    DISTINCTCOUNT(FactControls[Control_ID]),
    FactControls[Result] <> "Efetivo"
)

Eventos Críticos =
CALCULATE(COUNTROWS(FactRiskEvent), FactRiskEvent[Severity] = "Crítica")

Perda Estimada R$ =
SUM(FactRiskEvent[Estimated_Loss_BRL])

Aging Médio Eventos =
AVERAGE(FactRiskEvent[Days_Open])

Ações Vencidas =
CALCULATE(DISTINCTCOUNT(FactAction[Action_ID]), FactAction[Overdue] = TRUE())

Ações Críticas Vencidas =
CALCULATE(
    DISTINCTCOUNT(FactAction[Action_ID]),
    FactAction[Criticality] = "Crítica",
    FactAction[Overdue] = TRUE()
)

Redução Esperada Média % =
AVERAGE(FactAction[Expected_Risk_Reduction])

Data Quality Score % =
AVERAGE(FactDQ[Score])
```

## Modelo estrela recomendado

**Dimensões:** `DimDate`, `DimKRI`, `DimRiskDomain`, `DimOwner`, `DimControl`, `DimSourceSystem`, `DimBusinessUnit`, `DimScenario`.

**Fatos:** `FactKRI`, `FactRisk`, `FactRiskEvent`, `FactControls`, `FactAction`, `FactDQ`, `FactStressResult`.

## Segurança e governança

Use RLS por domínio/owner quando houver segregação de acesso, preserve a visão consolidada para fóruns executivos e exponha definição, owner, periodicidade e fonte do KRI em tooltip/drill-through para manter a métrica explicável.

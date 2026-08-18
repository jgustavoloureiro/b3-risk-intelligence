from __future__ import annotations
import numpy as np
import pandas as pd

def residual_score(likelihood:int, impact:int, control_effectiveness:float)->float:
    inherent = likelihood * impact
    reduction = min(max(control_effectiveness,0),100) / 100
    return round(max(1.0, inherent * (1 - 0.72 * reduction)), 2)

def monte_carlo_loss(base_impact_mbrl:float, likelihood:int, control_strength:float, simulations:int=10000, seed:int=42):
    rng=np.random.default_rng(seed)
    sigma=max(0.18, 0.58-(control_strength/100)*0.35)
    mu=np.log(max(base_impact_mbrl,0.1)) - 0.5*sigma*sigma
    losses=rng.lognormal(mu,sigma,simulations) * (0.55 + likelihood*0.12)
    return {
        'expected_loss_mbrl': round(float(losses.mean()),2),
        'var95_mbrl': round(float(np.quantile(losses,.95)),2),
        'var99_mbrl': round(float(np.quantile(losses,.99)),2),
        'max_mbrl': round(float(losses.max()),2),
    }

def root_cause_pareto(events:pd.DataFrame)->pd.DataFrame:
    out=events.groupby('root_cause').agg(events=('event_id','count'),loss_kbrl=('estimated_loss_kbrl','sum')).reset_index()
    out=out.sort_values('events',ascending=False)
    out['pct']=out.events/out.events.sum()*100
    out['cum_pct']=out.pct.cumsum()
    return out

def prioritize_actions(actions:pd.DataFrame)->pd.DataFrame:
    crit={'Crítica':4,'Alta':3,'Média':2,'Baixa':1}
    out=actions.copy()
    out['priority_score']=out.criticality.map(crit).fillna(1)*25 + out.overdue.astype(int)*25 + (100-out.progress)*.25 + out.expected_risk_reduction*.5
    return out.sort_values('priority_score',ascending=False)

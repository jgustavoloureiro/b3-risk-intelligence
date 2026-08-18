from pathlib import Path
import pandas as pd
from risk_engine import calculate_portfolio_score, rolling_early_warning

ROOT=Path(__file__).resolve().parents[1]
kri=pd.read_csv(ROOT/'data'/'kri_timeseries.csv')
print(calculate_portfolio_score(kri).tail())
print(rolling_early_warning(kri).query('early_warning').tail(10)[['period','kri_id','value','z_score']])

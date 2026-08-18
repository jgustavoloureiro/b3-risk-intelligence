from src.advanced_analytics import residual_score, monte_carlo_loss

def test_controls_reduce_residual():
    assert residual_score(5,5,90) < residual_score(5,5,20)

def test_monte_carlo_order():
    x=monte_carlo_loss(20,4,80,2000,7)
    assert x['var99_mbrl'] >= x['var95_mbrl'] >= x['expected_loss_mbrl']

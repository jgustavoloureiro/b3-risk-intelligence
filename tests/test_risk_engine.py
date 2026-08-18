from src.risk_engine import classify_kri, exposure_score

def test_max_kri_status():
    assert classify_kri(3,"max",3,5)=="Verde"
    assert classify_kri(4,"max",3,5)=="Âmbar"
    assert classify_kri(6,"max",3,5)=="Vermelho"

def test_min_kri_status():
    assert classify_kri(99,"min",98,95)=="Verde"
    assert classify_kri(97,"min",98,95)=="Âmbar"
    assert classify_kri(90,"min",98,95)=="Vermelho"

def test_exposure_bounds():
    for v in [0,1,3,5,10,100]:
        assert 0 <= exposure_score(v,"max",3,5) <= 100

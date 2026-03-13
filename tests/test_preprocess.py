import os
from src.preprocess import load_and_clean_csv

def test_preprocess():
    df = load_and_clean_csv(os.path.join(os.path.dirname(__file__), '../data/sample.csv'))
    assert not df.empty
    assert not df.isnull().values.any()

from omnichain.incoterms.engine import IncotermEngine
from omnichain.data.processor import DataProcessor
from omnichain.ai.forecaster import DemandForecaster
import pandas as pd

def test_incoterms():
    info = IncotermEngine.get_responsibilities("EXW")
    assert info["transport_cost"] == "Buyer"

    costs = IncotermEngine.calculate_costs("CIF", 100, 20, 10)
    assert costs["seller_cost"] == 20
    assert costs["buyer_cost"] == 110

def test_data_processor():
    data = [
        {"sku": "A1-1", "weight": 10},
        {"sku": "B2-2", "weight": 20}
    ]
    df = DataProcessor.process_inventory_data(data)
    assert len(df) == 2
    assert "weight_kg" in df.columns
    assert DataProcessor.validate_skus(df) == True

    summary = DataProcessor.summarize_stock(df)
    assert summary["total_weight"] == 30

def test_ai_forecaster():
    forecaster = DemandForecaster()
    history = [10.0, 11.0, 12.0, 13.0]
    assert forecaster.train(history) == True
    predictions = forecaster.predict(2)
    assert len(predictions) == 2
    assert predictions[0] > 13.0

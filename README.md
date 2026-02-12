# OmniChain-AI

OmniChain-AI is a comprehensive supply chain and logistics platform integrating data engineering, Incoterms, digital twins, and AI services.

## Features

- **Supply Chain & Logistics**: Core models for managing products, warehouses, and shipments.
- **Incoterms**: Automated logic for international commercial terms.
- **Data Engineering**: Robust data ingestion and transformation pipelines using Pandas.
- **Digital Twins**: Real-time representation and simulation of supply chain assets.
- **AI Services**: Predictive analytics for demand forecasting and route optimization using Scikit-learn.
- **REST API**: Integrated services via FastAPI.

## Project Structure

- `omnichain/core/`: Domain models and business logic.
- `omnichain/data/`: Data processing and ETL.
- `omnichain/incoterms/`: Incoterm rules and calculations.
- `omnichain/digital_twin/`: Digital twin implementation.
- `omnichain/ai/`: Machine learning models and optimization.
- `omnichain/api/`: API endpoints and web services.

## Getting Started

### Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up PYTHONPATH:
   ```bash
   export PYTHONPATH=$PYTHONPATH:.
   ```

### Running the API

Start the FastAPI server:
```bash
uvicorn omnichain.api.main:app --reload
```
The API will be available at `http://localhost:8000`. You can access the interactive documentation at `http://localhost:8000/docs`.

### Running Tests

Execute the unit tests using pytest:
```bash
pytest tests/
```

## Debugging Guide

### Logging
The application uses Python's standard `logging` module. To see debug logs, ensure your environment is configured to capture INFO or DEBUG levels.

### Common Issues
1. **ModuleNotFoundError**: Ensure you have set the `PYTHONPATH` to the root of the project.
2. **Incompatible Data**: The AI forecasting module requires at least 2 historical data points to train the linear regression model. If fewer are provided, it falls back to a simple moving average.
3. **API Validation Errors**: Pydantic models enforce strict typing. Check the API docs for the expected JSON structure for each endpoint.

### Debugging the AI Model
If the forecast seems off, check the `omnichain/ai/forecaster.py` file. The `DemandForecaster` uses a basic `LinearRegression`. For more complex patterns, consider integrating more advanced models.

## Contributing
1. Create a feature branch.
2. Ensure all tests pass.
3. Submit a pull request with a detailed description of changes.

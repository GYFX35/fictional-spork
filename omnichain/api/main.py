from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
import logging
import os
from typing import List, Dict, Any
from omnichain.core.models import Product, Warehouse, Shipment, Location
from omnichain.incoterms.engine import IncotermEngine
from omnichain.data.processor import DataProcessor
from omnichain.digital_twin.warehouse import WarehouseTwin
from omnichain.ai.forecaster import DemandForecaster, SimpleOptimizer

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI(title="OmniChain-AI API")

# Setup templates and static files
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))
app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")

# Mock database
warehouses = {}
shipments = []

@app.get("/", response_class=HTMLResponse)
def read_root(request: Request):
    logger.info("Root UI accessed")
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/ui/incoterms", response_class=HTMLResponse)
def ui_incoterms(request: Request):
    return templates.TemplateResponse(request=request, name="incoterms.html")

@app.get("/ui/forecast", response_class=HTMLResponse)
def ui_forecast(request: Request):
    return templates.TemplateResponse(request=request, name="forecast.html")

@app.get("/ui/warehouse", response_class=HTMLResponse)
def ui_warehouse(request: Request):
    return templates.TemplateResponse(request=request, name="warehouse.html")

@app.get("/incoterms/{code}")
def get_incoterm_info(code: str):
    info = IncotermEngine.get_responsibilities(code)
    if "error" in info:
        raise HTTPException(status_code=404, detail="Incoterm not found")
    return info

@app.post("/warehouses/", response_model=Warehouse)
def create_warehouse(warehouse: Warehouse):
    warehouses[warehouse.id] = warehouse
    return warehouse

@app.get("/warehouses/{warehouse_id}/twin")
def get_warehouse_twin(warehouse_id: str):
    if warehouse_id not in warehouses:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    twin = WarehouseTwin(warehouses[warehouse_id])
    return twin.get_current_state()

@app.post("/ai/forecast")
def forecast_demand(history: List[float], steps: int = 3):
    forecaster = DemandForecaster()
    if forecaster.train(history):
        predictions = forecaster.predict(steps)
        return {"predictions": predictions}
    else:
        return {"predictions": [SimpleOptimizer.forecast_next(history)] * steps}

@app.post("/data/summarize")
def summarize_data(items: List[Dict[str, Any]]):
    df = DataProcessor.process_inventory_data(items)
    summary = DataProcessor.summarize_stock(df)
    return summary

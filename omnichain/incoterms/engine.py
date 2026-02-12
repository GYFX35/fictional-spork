from enum import Enum
from typing import Dict, Any
import logging

logger = logging.getLogger(__name__)

class IncotermType(str, Enum):
    EXW = "EXW"  # Ex Works
    FOB = "FOB"  # Free On Board
    CIF = "CIF"  # Cost, Insurance and Freight
    DDP = "DDP"  # Delivered Duty Paid

class IncotermEngine:
    @staticmethod
    def get_responsibilities(incoterm: str) -> Dict[str, Any]:
        logger.info(f"Retrieving responsibilities for Incoterm: {incoterm}")
        rules = {
            "EXW": {
                "seller": "Minimal",
                "buyer": "Maximum - handles pickup from seller premises",
                "risk_transfer": "At seller's premises",
                "transport_cost": "Buyer"
            },
            "FOB": {
                "seller": "Deliver to port, load on vessel",
                "buyer": "Main carriage and onward",
                "risk_transfer": "On board the vessel",
                "transport_cost": "Seller to port, Buyer for ocean"
            },
            "CIF": {
                "seller": "Main carriage and insurance",
                "buyer": "Import clearance and onward",
                "risk_transfer": "On board the vessel",
                "transport_cost": "Seller up to destination port"
            },
            "DDP": {
                "seller": "Door-to-door delivery, all duties paid",
                "buyer": "Minimal - unloading only",
                "risk_transfer": "At buyer's premises",
                "transport_cost": "Seller"
            }
        }
        return rules.get(incoterm.upper(), {"error": "Unknown Incoterm"})

    @staticmethod
    def calculate_costs(incoterm: str, base_cost: float, freight: float, duty: float) -> Dict[str, float]:
        logger.info(f"Calculating costs for Incoterm: {incoterm}")
        if incoterm.upper() == "EXW":
            return {"seller_cost": 0, "buyer_cost": base_cost + freight + duty}
        elif incoterm.upper() == "FOB":
            return {"seller_cost": 0, "buyer_cost": base_cost + freight + duty} # Simplified
        elif incoterm.upper() == "CIF":
            return {"seller_cost": freight, "buyer_cost": base_cost + duty}
        elif incoterm.upper() == "DDP":
            return {"seller_cost": freight + duty, "buyer_cost": base_cost}
        return {"error": 0.0}

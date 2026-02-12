from typing import List, Dict
from omnichain.core.models import Warehouse, Product
import logging

logger = logging.getLogger(__name__)

class WarehouseTwin:
    def __init__(self, warehouse: Warehouse):
        self.warehouse = warehouse
        self.state_history: List[Dict] = []

    def update_inventory(self, items: List[Product]):
        logger.info(f"Updating inventory for warehouse {self.warehouse.id}")
        self.warehouse.inventory = items
        self.record_state("inventory_update")

    def record_state(self, event_type: str):
        logger.debug(f"Recording state for event: {event_type}")
        self.state_history.append({
            "event": event_type,
            "stock_level": len(self.warehouse.inventory),
            "utilization": len(self.warehouse.inventory) / self.warehouse.capacity if self.warehouse.capacity > 0 else 0
        })

    def simulate_shipment_arrival(self, incoming_items: List[Product]) -> bool:
        """Simulates whether a shipment can be accommodated."""
        potential_total = len(self.warehouse.inventory) + len(incoming_items)
        if potential_total <= self.warehouse.capacity:
            return True
        return False

    def get_current_state(self) -> Dict:
        return {
            "warehouse_id": self.warehouse.id,
            "current_inventory_count": len(self.warehouse.inventory),
            "capacity": self.warehouse.capacity,
            "utilization": len(self.warehouse.inventory) / self.warehouse.capacity if self.warehouse.capacity > 0 else 0
        }

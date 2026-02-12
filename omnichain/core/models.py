from pydantic import BaseModel
from typing import List, Optional
from enum import Enum

class Location(BaseModel):
    id: str
    name: str
    latitude: float
    longitude: float
    address: Optional[str] = None

class Product(BaseModel):
    id: str
    name: str
    sku: str
    weight: float
    dimensions: str  # e.g., "10x20x30"

class ShipmentStatus(str, Enum):
    PENDING = "pending"
    IN_TRANSIT = "in_transit"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"

class Shipment(BaseModel):
    id: str
    origin: Location
    destination: Location
    items: List[Product]
    status: ShipmentStatus
    incoterm: str

class Warehouse(BaseModel):
    id: str
    location: Location
    capacity: float
    inventory: List[Product] = []

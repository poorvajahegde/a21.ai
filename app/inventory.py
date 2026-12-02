import json
import os
from typing import Dict, List

class InventoryError(Exception):
    pass

class ItemNotFoundError(InventoryError):
    pass

class InvalidQuantityError(InventoryError):
    pass

class ItemAlreadyExistsError(InventoryError):
    pass

class Inventory:
    def __init__(self):
        pass
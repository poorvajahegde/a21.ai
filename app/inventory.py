import json

class InventoryItemNotFound(Exception):
    """Exception raised when an item is not found in inventory."""
    def __init__(self, item_name):
        self.item_name = item_name
        super().__init__(f"Item '{item_name}' not found in inventory.")

class InventoryItemAlreadyExists(Exception):
    """Exception raised when trying to add an item that already exists."""
    def __init__(self, item_name):
        self.item_name = item_name
        super().__init__(f"Item '{item_name}' already exists in inventory.")

class InvalidQuantityError(Exception):
    """Exception raised when an invalid quantity is provided."""
    def __init__(self, quantity):
        self.quantity = quantity
        super().__init__(f"Invalid quantity: {quantity}. Quantity must be a non-negative number.")

class InvalidPriceError(Exception):
    """Exception raised when an invalid price is provided."""
    def __init__(self, price):
        self.price = price
        super().__init__(f"Invalid price: {price}. Price must be a positive number.")

class Inventory:
    def __init__(self):
        self.items = {}
    
    def add_item(self, name, quantity, price):
        """
        Add an item to the inventory.
        
        Args:
            name (str): Name of the item
            quantity (int): Quantity of the item
            price (float): Price per unit of the item
            
        Raises:
            InventoryItemAlreadyExists: If item already exists
            InvalidQuantityError: If quantity is negative
            InvalidPriceError: If price is not positive
        """
        if name in self.items:
            raise InventoryItemAlreadyExists(name)
        
        if not isinstance(quantity, int) or quantity < 0:
            raise InvalidQuantityError(quantity)
            
        if not isinstance(price, (int, float)) or price <= 0:
            raise InvalidPriceError(price)
            
        self.items[name] = {'quantity': quantity, 'price': float(price)}
    
    def remove_item(self, name):
        """
        Remove an item from the inventory.
        
        Args:
            name (str): Name of the item to remove
            
        Raises:
            InventoryItemNotFound: If item doesn't exist
        """
        if name not in self.items:
            raise InventoryItemNotFound(name)
        del self.items[name]
    
    def update_quantity(self, name, quantity):
        """
        Update the quantity of an item.
        
        Args:
            name (str): Name of the item
            quantity (int): New quantity
            
        Raises:
            InventoryItemNotFound: If item doesn't exist
            InvalidQuantityError: If quantity is negative
        """
        if name not in self.items:
            raise InventoryItemNotFound(name)
            
        if not isinstance(quantity, int) or quantity < 0:
            raise InvalidQuantityError(quantity)
            
        self.items[name]['quantity'] = quantity
    
    def total_value(self):
        """
        Calculate the total value of all items in inventory.
        
        Returns:
            float: Total value of inventory
        """
        return sum(item['quantity'] * item['price'] for item in self.items.values())
    
    def low_stock_report(self, threshold=5):
        """
        Generate a report of items with low stock.
        
        Args:
            threshold (int): Minimum quantity threshold for low stock
            
        Returns:
            dict: Dictionary of items with quantities below threshold
        """
        return {name: item for name, item in self.items.items() if item['quantity'] <= threshold}
    
    def save_to_json(self, filename='inventory.json'):
        """
        Save inventory to a JSON file.
        
        Args:
            filename (str): Name of the file to save to
        """
        with open(filename, 'w') as f:
            json.dump(self.items, f, indent=2)
    
    def load_from_json(self, filename='inventory.json'):
        """
        Load inventory from a JSON file.
        
        Args:
            filename (str): Name of the file to load from
            
        Returns:
            bool: True if successful, False if file not found
        """
        try:
            with open(filename, 'r') as f:
                self.items = json.load(f)
            return True
        except FileNotFoundError:
            self.items = {}
            return False

def main():
    """Demo function showing how to use the Inventory class."""
    inventory = Inventory()
    
    # Demo operations
    try:
        print("Adding items to inventory...")
        inventory.add_item('Laptop', 10, 999.99)
        inventory.add_item('Mouse', 50, 25.00)
        inventory.add_item('Keyboard', 30, 75.00)
        print("Items added successfully.")
        
        print("\nCurrent inventory:")
        for name, details in inventory.items.items():
            print(f"- {name}: {details['quantity']} units at ${details['price']} each")
        
        print(f"\nTotal inventory value: ${inventory.total_value():.2f}")
        
        print("\nUpdating mouse quantity...")
        inventory.update_quantity('Mouse', 45)
        print("Mouse quantity updated.")
        
        print("\nLow stock report (threshold=35):")
        low_stock = inventory.low_stock_report(35)
        if low_stock:
            for name, details in low_stock.items():
                print(f"- {name}: {details['quantity']} units")
        else:
            print("No items with low stock.")
        
        print("\nSaving inventory to JSON...")
        inventory.save_to_json('inventory_demo.json')
        print("Inventory saved to 'inventory_demo.json'.")
        
        print("\nCreating new inventory and loading from JSON...")
        new_inventory = Inventory()
        if new_inventory.load_from_json('inventory_demo.json'):
            print("Inventory loaded successfully.")
            print("Loaded inventory:")
            for name, details in new_inventory.items.items():
                print(f"- {name}: {details['quantity']} units at ${details['price']} each")
        else:
            print("Failed to load inventory.")
            
    except (InventoryItemNotFound, InventoryItemAlreadyExists, 
            InvalidQuantityError, InvalidPriceError) as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error: {e}")

if __name__ == '__main__':
    main()
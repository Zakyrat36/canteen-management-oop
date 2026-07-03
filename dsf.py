import sys

class MenuItem:
    """
    Represents a single item available on the menu.
    Includes price, spice level, calories, and health rating.
    """
    def __init__(self, name: str, price: float, spice: int = 0, calories: int = 0, health: int = 0):
        self.name = name
        self._price = price
        self.spice = spice
        self.calories = calories
        self.health = health

    def get_details(self) -> str:
        # Create visual icons: 🌶️ for spice, ⭐ for health
        spice_icons = "🌶️" * self.spice
        health_icons = "⭐" * self.health
        # {:15} ensures the name always takes 15 spaces for alignment
        return f"{self.name:15} (£{self._price:.2f}) | {self.calories:3} kcal | {health_icons:<5} {spice_icons}"

    def get_price(self) -> float:
        return self._price

class Menu:
    """Manages the collection of all available menu items."""
    def __init__(self):
        self.items = []
    
    def load_menu(self):
        self.items = []
        # Standard Items: (Name, Price, Spice, Calories, Health)
        self.items.append(MenuItem("Meatloaf", 3.00, 0, 450, 3))
        self.items.append(MenuItem("Pasta", 5.50, 0, 610, 4))
        self.items.append(MenuItem("Rice", 2.00, 0, 210, 5))
        self.items.append(MenuItem("Pizza", 9.00, 2, 850, 1))
        self.items.append(MenuItem("Pepsi", 1.00, 0, 150, 1))
        
        # Add the Daily Special
        self.items.append(MenuItem("Veggie Burger", 4.30, 1, 320, 5))

    def display(self):
        print("\n" + "="*55)
        print("                CANTEEN MENU")
        print("="*55)
        print(f"{'#':3} {'Item':15} {'Price':8} | {'Energy':8} | {'Rating/Spice'}")
        print("-" * 55)

        for i, item in enumerate(self.items):
            special_tag = " [DAILY SPECIAL]" if item.name == "Veggie Burger" else ""
            print(f"[{i+1:2}] {item.get_details()}{special_tag}")
            
        print("-" * 55)
        print("[view] View Order | [checkout] Pay | [exit] Exit")
        print("=" * 55)

class Order:
    """Manages the customer's current cart and totals."""
    def __init__(self):
        self.cart = []
    
    def add_item(self, item: MenuItem):
        self.cart.append(item)
        print(f"-> Added {item.name} to your order.")

    def calculate_total(self) -> float:
        return sum(item.get_price() for item in self.cart)

    def calculate_calories(self) -> int:
        return sum(item.calories for item in self.cart)
    
    def display_cart(self):
        if not self.cart:
            print("\nYour Order is currently empty.")
            return
    
        print("\n--- Your Current Order ---")
        for item in self.cart:
            print(f"- {item.name:15} @ £{item.get_price():.2f}")
        
        print("-" * 26)
        print(f"Total Price:    £{self.calculate_total():.2f}")
        print(f"Total Calories: {self.calculate_calories()} kcal")
        print("-" * 26)

class CanteenApp:
    def __init__(self):
        self.menu = Menu()
        self.current_order = Order()
        self.menu.load_menu()

    def handle_input(self, user_input: str) -> bool:
        user_input = user_input.strip().lower()

        if user_input == 'exit':
            print("\nGoodbye!")
            return False
        elif user_input == 'view':
            self.current_order.display_cart()
            input("\nPress Enter to return to menu...")
            return True
        elif user_input == 'checkout':
            self.current_order.display_cart()
            total = self.current_order.calculate_total()
            print(f"\n*** TRANSACTION COMPLETE ***")
            print(f"Final Total: £{total:.2f}")
            return False
        
        try:
            choice = int(user_input)
            if 1 <= choice <= len(self.menu.items):
                selected_item = self.menu.items[choice - 1]
                self.current_order.add_item(selected_item)
            else:
                print(f"Error: Select 1 to {len(self.menu.items)}.")
        except ValueError:
            print("Error: Invalid command.")
        return True
    
    def run(self):
        running = True
        while running:
            self.menu.display()
            user_input = input("Selection: ")
            running = self.handle_input(user_input)

if __name__ == '__main__':
    try:
        app = CanteenApp()
        app.run()
    except Exception as e:
        print(f"\n!! CRITICAL ERROR: {e}")
        sys.exit(1)

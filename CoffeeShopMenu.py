class DrinkNode:
    def __init__(self, drinkName):
        self.left: DrinkNode = None
        self.right: DrinkNode = None
        self.drinkName: str = drinkName


class CoffeeShopMenu:
    def __init__(self):
        self.root: DrinkNode = None

    def add(self, drinkName, root=None):
        if self.root is None:
            self.root = DrinkNode(drinkName)
            return

        if root is None:
            root = self.root

        if drinkName > root.drinkName:
            if root.right is None:
                root.right = DrinkNode(drinkName)
            else:
                self.add(drinkName, root.right)

        elif drinkName < root.drinkName:
            if root.left is None:
                root.left = DrinkNode(drinkName)
            else:
                self.add(drinkName, root.left)

    def remove(self, drinkName):
        self.root = self.removeRecursive(self.root, drinkName)

    def removeRecursive(self, root, drinkName):
        if root is None:
            return root

        if drinkName < root.drinkName:
            root.left = self.removeRecursive(root.left, drinkName)
        elif drinkName > root.drinkName:
            root.right = self.removeRecursive(root.right, drinkName)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left

            temp = self.getMinValueNode(root.right)
            root.drinkName = temp.drinkName
            root.right = self.removeRecursive(root.right, temp.drinkName)

        return root

    def getMinValueNode(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def print_menu(self, root=None, is_root_call=True):
        if is_root_call:
            root = self.root

        if root:
            if root.left:
                self.print_menu(root.left, False)

            print(root.drinkName)

            if root.right:
                self.print_menu(root.right, False)

def runMenu(menu_tree):
    while True:
        print("\nCoffee Shop Menu")
        print("1. Add a drink")
        print("2. Remove a drink")
        print("3. View menu (alphabetical order)")
        print("4. Exit")

        choice = input("\nSelect an option (1-4): ")

        if choice == "1":
            drink = input("Enter the name of the drink to add: ").strip()
            if drink:
                menu_tree.add(drink)
                print(f"'{drink}' has been added.")
            else:
                print("Drink name cannot be empty.")

        elif choice == "2":
            drink = input("Enter the name of the drink to remove: ").strip()
            if drink:
                menu_tree.remove(drink)
                print(f"'{drink}' has been removed.")
            else:
                print("Drink name cannot be empty.")

        elif choice == "3":
            print("\nCurrent menu:")
            if menu_tree.root is None:
                print("(The menu is currently empty)")
            else:
                menu_tree.print_menu()

        elif choice == "4":
            print("Closing the application.")
            break

        else:
            print("Invalid choice. Please enter a number between 1 and 4.")


if __name__ == "__main__":
    shop_menu = CoffeeShopMenu()

    shop_menu.add("Latte")
    shop_menu.add("Espresso")
    shop_menu.add("Mocha")

    runMenu(shop_menu)

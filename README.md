Cofee Shop Menu

CoffeeShopMenu is an interactive command-line application designed to manage a coffee shop's beverage list. The project was developed in Python with the main objective of demonstrating, in a practical and integrated way, the application of three fundamental Computer Science concepts: Data Structures (Binary Search Trees), Object-Oriented Programming (OOP), and Recursive Algorithms.

Concepts demonstrated

- Binary Search Tree (BST): The menu data is structured in nodes organized alphabetically. Each node branches left for alphabetically preceding drinks and right for succeeding drinks, keeping the menu naturally sorted.

- Object-Oriented Programming: Clear division of responsibilities through classes. The DrinkNode class acts as the data container for individual beverages, while the CoffeeShopMenu class encapsulates the logic and management of the tree.

- Recursion: Instead of relying entirely on traditional loops, the system navigates the tree to add nodes, remove nodes, and print the menu using self-calling functions, relying on well-defined base cases. 

Code features

The main file CoffeeShopMenu.py has several core orchestrating methods:

1. add(): Recursively evaluates the alphabetical value of a new drink and places it into the correct position within the tree structure.
  
2. remove() & removeRecursive(): Locates a specified drink and deletes it, automatically finding the minimum value node in the right subtree to replace it and maintain the tree's structural integrity.

3. print_menu(): An in-order traversal visualization tool that prints the entire tree structure to the terminal, guaranteeing the drinks are displayed in strict alphabetical order.

4. runMenu(): The main interactive terminal interface that allows the user to continuously add, remove, and view drinks until they choose to exit.

Prerequisites and How to Run

- Python installed on your machine (version 3.x recommended).

- Run the script directly in your terminal: python CoffeeShopMenu.py.

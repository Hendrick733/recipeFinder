import json

# Sample recipe database
recipes = [
    {"name": "Pasta Alfredo", "ingredients": ["pasta", "cream", "cheese", "garlic"]},
    {"name": "Vegetable Stir Fry", "ingredients": ["broccoli", "carrot", "soy sauce", "ginger"]},
    {"name": "Chicken Curry", "ingredients": ["chicken", "curry powder", "onion", "tomato"]},
    {"name": "Garlic Bread", "ingredients": ["bread", "garlic", "butter"]},
]

# Favorites list
favorites = []

def search_recipes(ingredients):
    """Search for recipes that match the given ingredients."""
    matching_recipes = []
    for recipe in recipes:
        if all(item in recipe["ingredients"] for item in ingredients):
            matching_recipes.append(recipe["name"])
    return matching_recipes

def add_to_favorites(recipe_name):
    """Add a recipe to the favorites list."""
    for recipe in recipes:
        if recipe["name"].lower() == recipe_name.lower():
            if recipe_name not in favorites:
                favorites.append(recipe_name)
                print(f"'{recipe_name}' added to favorites!")
            else:
                print(f"'{recipe_name}' is already in favorites.")
            return
    print(f"Recipe '{recipe_name}' not found.")

def view_favorites():
    """View the list of favorite recipes."""
    if favorites:
        print("\nYour Favorite Recipes:")
        for i, recipe in enumerate(favorites, 1):
            print(f"{i}. {recipe}")
    else:
        print("\nNo favorite recipes yet.")

def main():
    """Main function to run the Recipe Finder."""
    while True:
        print("\n--- Recipe Finder ---")
        print("1. Search Recipes")
        print("2. Add Recipe to Favorites")
        print("3. View Favorites")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            ingredients = input("Enter ingredients (comma-separated): ").lower().split(",")
            ingredients = [ingredient.strip() for ingredient in ingredients]
            results = search_recipes(ingredients)
            if results:
                print("\nRecipes you can make:")
                for recipe in results:
                    print(f"- {recipe}")
            else:
                print("\nNo recipes found with the given ingredients.")
        elif choice == "2":
            recipe_name = input("Enter the recipe name to add to favorites: ")
            add_to_favorites(recipe_name)
        elif choice == "3":
            view_favorites()
        elif choice == "4":
            print("Exiting Recipe Finder. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
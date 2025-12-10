import pandas as pd
import random
import os
import sys

# Configuration
FILE_NAME = 'watchlist.xlsx'

def load_data():
    """Loads the Excel sheet and handles errors if file is missing."""
    if not os.path.exists(FILE_NAME):
        print(f"Error: '{FILE_NAME}' not found. Please create it first.")
        sys.exit()
    
    try:
        df = pd.read_excel(FILE_NAME)
        # Normalize text to lowercase to avoid case-sensitivity issues
        df['Type'] = df['Type'].astype(str).str.strip().str.title()
        df['Category'] = df['Category'].astype(str).str.strip().str.title()
        df['Watched'] = df['Watched'].astype(str).str.strip().str.title()
        return df
    except Exception as e:
        print(f"Error reading excel file: {e}")
        sys.exit()

def get_unique_categories(df, content_type):
    """Returns a list of unique categories for the specific content type."""
    subset = df[df['Type'] == content_type]
    return subset['Category'].unique().tolist()

def pick_random(df, content_type, category=None):
    """Filters data and picks a random entry."""
    
    # 1. Filter by Watched status (Only show what you haven't seen)
    unwatched = df[df['Watched'] == 'No']
    
    # 2. Filter by Type (Movie vs Series)
    filtered = unwatched[unwatched['Type'] == content_type]
    
    # 3. Filter by Category (if provided)
    if category:
        filtered = filtered[filtered['Category'] == category]

    if filtered.empty:
        return None
    
    # 4. Pick Random
    choice = filtered.sample(n=1).iloc[0]
    return choice

def main():
    print("---------------------------------------")
    print("  WELCOME TO THE RANDOM MOVIE PICKER  ")
    print("---------------------------------------")

    df = load_data()

    # Step 1: Choose Type
    print("What are you in the mood for?")
    print("1. Movie")
    print("2. Series")
    type_choice = input("Enter 1 or 2: ").strip()

    if type_choice == '1':
        selected_type = 'Movie'
    elif type_choice == '2':
        selected_type = 'Series'
    else:
        print("Invalid choice. Exiting.")
        return

    # Step 2: Choose Category logic
    available_cats = get_unique_categories(df, selected_type)
    
    if not available_cats:
        print(f"No unwatched {selected_type}s found in your Excel sheet!")
        return

    print(f"\nAvailable Categories for {selected_type}s:")
    for idx, cat in enumerate(available_cats, 1):
        print(f"{idx}. {cat}")
    print("0. Surprise Me (Any Category)")

    try:
        cat_input = int(input("\nSelect a category number: "))
        if cat_input == 0:
            selected_category = None # Random category
        elif 1 <= cat_input <= len(available_cats):
            selected_category = available_cats[cat_input - 1]
        else:
            print("Invalid number. Picking random category.")
            selected_category = None
    except ValueError:
        print("Invalid input. Picking random category.")
        selected_category = None

    # Step 3: The Reveal
    print("\n... Rummaging through the database ...")
    result = pick_random(df, selected_type, selected_category)

    if result is not None:
        print("\n" + "#" * 40)
        print(f"🍿  TONIGHT'S PICK:  {result['Title'].upper()}")
        print(f"📂  Category:        {result['Category']}")
        print(f"📺  Type:            {result['Type']}")
        print("#" * 40 + "\n")
    else:
        print(f"\n No movies found for {selected_type} in that category (or you've watched them all!).")

if __name__ == "__main__":
    main()
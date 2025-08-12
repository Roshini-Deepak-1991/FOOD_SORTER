import pandas as pd

# Sample resort recipes & allergy info
documents = [
    {"id": 1, "text": "Club Sandwich recipe uses gluten bread and dairy cheese."},
    {"id": 2, "text": "Nasi Goreng is halal fried rice with eggs and shrimp paste."},
    {"id": 3, "text": "Pad Thai contains peanuts and gluten in sauce."},
    {"id": 4, "text": "Chicken Rice is halal, served with ginger sauce."},
    {"id": 5, "text": "Almond Biscotti contains nuts and dairy, great with coffee."}
]

# Menu items
menu_items = [
    {"name": "Club Sandwich", "type": "Food", "price": 12, "trending": True},
    {"name": "Nasi Goreng", "type": "Food", "price": 10, "trending": True},
    {"name": "Pad Thai", "type": "Food", "price": 9, "trending": False},
    {"name": "Chicken Rice", "type": "Food", "price": 8, "trending": True},
    {"name": "Singapore Sling", "type": "Drink", "price": 16, "trending": True}
]


# Convert menu items to DataFrame for better manipulation
menu_df = pd.DataFrame(menu_items)

# Similarly, if you want recipe documents in DataFrame form
documents_df = pd.DataFrame(documents)

print(menu_df)
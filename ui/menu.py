# import streamlit as st
# import pandas as pd

# def display_menu(menu_items):
#     df = pd.DataFrame(menu_items)
#     st.subheader("🍽 Menu Gallery")
#     for _, row in df.iterrows():
#         st.markdown(f"**{row['name']}** - ${row['price']}")
#         if row["trending"]:
#             st.markdown("🔥 *Trending Now!*")
#         st.write("---")
#     return df


import streamlit as st
import pandas as pd

def display_menu(menu_items):
    # Create a DataFrame from the menu items list/dict
    df = pd.DataFrame(menu_items)
    
    st.subheader("🍽 Menu Gallery")

    # Iterate over DataFrame rows
    for _, row in df.iterrows():
        # Display food image if present
        if "image" in row and row["image"]:
            st.image(row["image"], width=200, caption=row["name"])
        
        # Display name and price
        st.markdown(f"**{row['name']}** - ${row['price']}")

        # Show allergens if available
        allergens = row.get("allergens", [])
        if allergens:
            st.markdown(f"*Allergens:* {', '.join(allergens)}")

        # Show trending tag if True
        if row.get("trending", False):
            st.markdown("🔥 *Trending Now!*")

        st.write("---")

    return df

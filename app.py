# # # import streamlit as st
# # # from data.sample_data import documents, menu_items
# # # # from rag_pipeline import RAGPipeline
# # # # from raglight.rag.simple_rag_api import RAGPipeline
from ui.menu import display_menu
# # # from ui.assistant import ai_assistant_ui

# # # from dotenv import load_dotenv

# # # load_dotenv()


# # st.set_page_config(page_title="TasteWall RAG AI", layout="wide")
# # st.title("🏝️ TasteWall Resort Food Service – AI Enhanced")

# # # Initialize AI pipeline
# # rag_pipeline = RAGPipeline(documents)

# # # Layout
# # col1, col2 = st.columns([3, 2])
# # with col1:
# #     display_menu(menu_items)

# # with col2:
# #     ai_assistant_ui(rag_pipeline)

# import streamlit as st
# from data.sample_data import documents, menu_items
# from RAG.pipeline import RAGPipeline
# from ui.menu import display_menu
# from ui.assistant import ai_assistant_ui

# st.set_page_config(page_title="TasteWall RAG AI", layout="wide")
# st.title("🏝️ TasteWall Resort Food Service – AI Enhanced")

# # Initialize AI pipeline
# rag_pipeline = RAGPipeline(documents)

# # Layout
# col1, col2 = st.columns([3, 2])
# with col1:
#     display_menu(menu_items)

# with col2:
#     ai_assistant_ui(rag_pipeline)


# Trial 2

# import streamlit as st
# from data.sample_data import documents, menu_items
# from RAG.pipeline import RAGPipeline
# from ui.assistant import ai_assistant_ui

# # Your updated display_menu function here or imported from ui/menu.py

# st.set_page_config(page_title="TasteWall RAG AI", layout="wide")
# st.title("🏝️ TasteWall Resort Food Service – AI Enhanced")

# rag_pipeline = RAGPipeline(documents)

# col1, col2 = st.columns([3, 2])
# with col1:
#     display_menu(menu_items)

# with col2:
#     ai_assistant_ui(rag_pipeline)


# Trail 3

import streamlit as st
from data.sample_data import documents, menu_items
from RAG.pipeline import RAGPipeline
from ui.menu import display_menu
from ui.assistant import ai_assistant_ui

# Import flavor pairing and mood recommendation utilities
from ai_flavor_pairing import suggest_flavor_pairings, get_mood_based_recommendation

st.set_page_config(page_title="TasteWall RAG AI", layout="wide")
st.title("🏝️ TasteWall Resort Food Service – AI Enhanced")

# Initialize AI pipeline
rag_pipeline = RAGPipeline(documents)

# Layout with two columns as you had before
col1, col2 = st.columns([3, 2])

with col1:
    display_menu(menu_items)

    # Flavor Pairing & Custom Dish Creation Feature
    st.subheader("🎨 AI-Driven Flavor Pairing & Custom Dish Creation")
    user_ingredients = st.text_input("Enter ingredients separated by commas to get pairing suggestions:")
    if st.button("Suggest Pairings"):
        if user_ingredients.strip():
            ingredients_list = [ing.strip() for ing in user_ingredients.split(",")]
            pairings = suggest_flavor_pairings(ingredients_list)
            if pairings:
                st.markdown("### Suggested Flavor Pairings")
                for ing, pair in pairings:
                    st.write(f"- {ing} pairs well with {pair}")
            else:
                st.info("No pairings found for the given ingredients.")
        else:
            st.warning("Please enter at least one ingredient.")

    # Mood-Based/Event-Based Menu Recommendation.
    st.subheader("😊 Mood-Based Menu Recommendations")
    mood_input = st.text_area("Tell us how you're feeling or about the event/situation:")
    if st.button("Get Menu Recommendation"):
        if mood_input.strip():
            mood, recommendation = get_mood_based_recommendation(mood_input)
            st.markdown(f"**Mood detected:** {mood.capitalize()}")
            st.markdown(f"**Recommendation:** {recommendation}")
        else:
            st.warning("Please enter some text to analyze mood.")

with col2:
    ai_assistant_ui(rag_pipeline)


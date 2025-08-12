import streamlit as st  # Streamlit package for building interactive web apps

def ai_assistant_ui(rag_pipeline):
    # Display a section title in the app
    st.subheader("🤖 Ask the AI Chef")

    # Create a text input box for the user to type their question
    # Returns the text as soon as the user types
    question = st.text_input("Enter your question about menu, recipes, or allergens:")

    # Create a clickable button labeled "Ask AI"
    if st.button("Ask AI"):
        # Check if the user actually typed something
        if question.strip():  # strip() removes spaces to avoid empty queries
            # Show a spinner while the AI is thinking / processing
            with st.spinner("Thinking..."):
                # Call the RAG pipeline to get the answer for the question
                answer = rag_pipeline.ask(question)

                # Show the heading "Answer:" in markdown style
                st.markdown("### Answer:")

                # Display the AI's answer below the heading
                st.write(answer)
        else:
            # If the question is empty, show a warning message
            st.warning("Please enter a question.")

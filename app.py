import streamlit as st
import main #not import main.py i guess

st.title("VuCell (Gene Expression Explorer App)")

search_term = st.text_input("Enter a gene symbol or id (EX: TP53):")
search_button = st.button("Search")
if search_button:
    st.write("You searched for:", search_term)

st.dataframe(main.combined_df)
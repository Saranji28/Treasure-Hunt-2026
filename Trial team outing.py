import streamlit as st
st.title("Treasure Hunt")

Team_Name = st.text_input("Team Name:")
Answer1 = st.text_input("Special word:") 
if st.button("submit"):
    if Team_Name == "Bahubali" and Answer1 == "Pipeline":
        st.success("Riddle #2")
    else:
        st.error("Wrong Answer")

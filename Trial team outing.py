import streamlit as st

Team_Name = "Bahubali"
Answer1 = "Pipeline"

st.title("Treasure Hunt")
while True:
    Team_Name1 = st.text_input("Team Name:")
    Answer11 = st.text_input("Special word:") 
    if st.button("submit"):
        if Team_Name1 == "Bahubali" and Answer11 == "Pipeline":
            st.success("Riddle #2")
            break
        else:
            st.error("Wrong Answer")

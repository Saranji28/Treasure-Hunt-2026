import streamlit as st
Team = "Bahubali"
Answer = "Pipeline"
st.title("Treasure Hunt")

Team_Name = st.text_input("Team Name:")
Answer1 = st.text_input("Special word:") 
if st.button("submit"):
    if Team_Name == Team and Answer1 == Answer:
        st.success("Riddle #2")
    else:
        st.error("Wrong Answer")

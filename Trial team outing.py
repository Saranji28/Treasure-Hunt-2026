import streamlit as st

Team_Name = "Bahubali"
Answer1 = "Pipeline"

while True:
    Team_Name = input("Team Name:")
    Answer1 = input("Special word:")
    if Team_Name == "Bahubali" and Answer1 == "Pipeline":
        st.print("Riddle #2")
        break
    else:
        st.print("Wrong Answer")
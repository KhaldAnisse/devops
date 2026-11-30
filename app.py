"""Application web Streamlit."""
import streamlit as st

from calculs import mention, moyenne

st.set_page_config(page_title="Calcul de moyenne", page_icon="🎓")
st.title("🎓 Calcul de moyenne")
st.write("Saisis tes notes (sur 20), séparées par des virgules.")

saisie = st.text_input("Notes", "12, 15.5, 9, 17, 13")

try:
    notes = [float(x) for x in saisie.split(",") if x.strip()]
    moy = moyenne(notes)
    col1, col2 = st.columns(2)
    col1.metric("Moyenne", f"{moy} / 20")
    col2.metric("Mention", mention(moy))
    st.bar_chart({"Note": notes})
except ValueError as e:
    st.error(f"Saisie invalide : {e}")

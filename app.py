# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import magazyn

st.set_page_config(page_title="System Magazynowy", layout="centered")
st.title("📦 System Zarządzania Magazynem")

if "towary" not in st.session_state:
    st.session_state["towary"] = magazyn.generuj_towary(seed=42)

st.subheader("Wykonaj operację")

with st.form("form_operacji", clear_on_submit=False):
    towar_input = st.text_input("Nazwa towaru")
    ilosc_input = st.number_input("Ilość (sztuki)", min_value=1, step=1, value=1)
    cena_input = st.number_input("Cena za sztukę (zł) - dla nowego towaru lub aktualizacji", min_value=0.0, step=0.10, value=0.0, format="%.2f")
    typ_operacji = st.selectbox("Rodzaj operacji", ["Przyjęcie", "Wydanie"])
    wyslano = st.form_submit_button("Zatwierdź")

if wyslano:
    if not towar_input.strip():
        st.warning("Wprowadź nazwę towaru!")
    else:
        try:
            if typ_operacji == "Przyjęcie":
                st.session_state["towary"] = magazyn.przyjecie(
                    st.session_state["towary"], towar_input, ilosc_input, cena_input
                )
                st.success(f"Pomyślnie przyjęto {ilosc_input} szt. towaru '{towar_input}'.")
            elif typ_operacji == "Wydanie":
                st.session_state["towary"] = magazyn.wydanie(
                    st.session_state["towary"], towar_input, ilosc_input
                )
                st.success(f"Pomyślnie wydano {ilosc_input} szt. towaru '{towar_input}'.")
        except ValueError as e:
            st.error(str(e))

st.subheader("Aktualny stan magazynowy")

szukania_fraza = st.text_input("🔍 Filtruj tabelę (wpisz nazwę)")

dane_do_pokazania = magazyn.wyszukaj_towary(st.session_state["towary"], szukania_fraza).copy()
# Dodajemy kolumnę z całkowitą wartością danego towaru
dane_do_pokazania["wartość (zł)"] = (dane_do_pokazania["liczba"] * dane_do_pokazania["cena"]).round(2)

st.dataframe(dane_do_pokazania, use_container_width=True)

# Instalei o streamlit  > pip install streamlit
# streamlit run app_cep.py  << comando no cmd para rodar o app

import streamlit as st
import pandas as pd

import requests

URL = "https://viacep.com.br/ws/{cep}/json/"

st.title("Buscar CEP")

cep = st.text_input("Busque o seu cep")

if cep != "":

    try:
        resp = requests.get(URL.format(cep=cep))
        data = pd.DataFrame([resp.json()])
        st.dataframe(data, hide_index=True)
    
    except Exception as error:
        st.error("Entre com um CEP válido!")
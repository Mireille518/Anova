import streamlit as st
import pandas as pd
from main import calcul_anova

st.set_page_config(page_title="ANOVA Hiérarchique", layout="wide")

st.title("📊 ANOVA Hiérarchique - Résultats")


# UPLOAD DATA

file = st.file_uploader("Importer un fichier CSV", type=["csv"])

if file is not None:

    # Lecture du CSV
    try:
        data = pd.read_csv(file, sep=None, engine="python", encoding="utf-8")
    except UnicodeDecodeError:
        file.seek(0)
        data = pd.read_csv(file, sep=None, engine="python", encoding="latin1")

    # Nettoyage des noms de colonnes
    data.columns = data.columns.str.strip()


    # AFFICHAGE DES DONNÉES

    st.subheader("📂 Données importées")
    st.dataframe(data)

    # Affiche les colonnes détectées (DEBUG)
    st.subheader("📌 Colonnes détectées")
    st.write(list(data.columns))

    # Colonnes obligatoires
    colonnes_attendues = ["Ferme", "Parcelle", "Rendement"]

    # Vérification
    colonnes_manquantes = [
        c for c in colonnes_attendues if c not in data.columns
    ]

    if colonnes_manquantes:
        st.error(
            f"Les colonnes suivantes sont introuvables : {colonnes_manquantes}"
        )
        st.write("Colonnes disponibles :", list(data.columns))
        st.stop()


    # CALCULS

    result = calcul_anova(data)


    # TABLE ANOVA

    st.subheader("📊 Table ANOVA")

    table = pd.DataFrame({
        "Source": ["Ferme (A)", "Parcelle (B)", "Erreur", "Total"],
        "Somme des carrés": [
            result["SSA"],
            result["SSB"],
            result["SSE"],
            result["SST"]
        ],
        "Degré de liberté": [
            result["dl_A"],
            result["dl_B"],
            result["dl_E"],
            result["dl_T"]
        ],
        "Carrés moyens": [
            result["CMA"],
            result["CMB"],
            result["CME"],
            None
        ],
        "Fisher": [
            result["FA"],
            result["FB"],
            None,
            None
        ]
    })

    st.dataframe(table, use_container_width=True)

    # =========================
    # DETAILS
    # =========================
    st.subheader("🧠 Détails des calculs")

    st.write("Moyenne générale :", result["moyenne_generale"])
    st.write("SSA :", result["SSA"])
    st.write("SSB :", result["SSB"])
    st.write("SSE :", result["SSE"])
    st.write("SST :", result["SST"])

    st.write("F(A) :", result["FA"])
    st.write("F(B) :", result["FB"])

    # =========================
    # INTERPRETATION
    # =========================
    st.subheader("📌 Interprétation")

    if result["FB"] > 1.5:
        st.success("Effet significatif des parcelles dans les fermes.")
    else:
        st.warning("Pas d'effet significatif des parcelles.")
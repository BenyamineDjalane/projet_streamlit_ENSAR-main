import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


st.title("Visualisation de données")
st.write("Cette section permet de visualiser des données à partir de fichiers CSV téléchargés.")

uploaded_file = st.file_uploader("Choisissez un fichier CSV pour la visualisation", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.write("Aperçu des données :")
    st.dataframe(df.head())

    # Choix du type de visualisation
    visualization_type = st.selectbox("Choisissez le type de visualisation", ["Histogramme", "Nuage de points", "Boîte à moustaches"])
    if visualization_type == "Histogramme":
        column = st.selectbox("Choisissez une colonne pour l'histogramme", df.columns)
        plt.figure(figsize=(10, 6))
        sns.histplot(df[column], bins=30)
        st.pyplot(plt)

    elif visualization_type == "Nuage de points":
        x_column = st.selectbox("Choisissez la colonne pour l'axe X", df.columns)
        y_column = st.selectbox("Choisissez la colonne pour l'axe Y", df.columns)
        plt.figure(figsize=(10, 6))
        sns.scatterplot(data=df, x=x_column, y=y_column)
        st.pyplot(plt)
        
    elif visualization_type == "Boîte à moustaches":
        column = st.selectbox("Choisissez une colonne pour la boîte à moustaches", df.columns)
        plt.figure(figsize=(10, 6))
        sns.boxplot(y=df[column])
        st.pyplot(plt)
else:
    st.write("Veuillez télécharger un fichier CSV pour commencer la visualisation.")
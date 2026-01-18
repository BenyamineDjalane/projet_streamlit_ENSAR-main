import streamlit as st
import pandas as pd
import io

st.title("Analyse de fichiers CSV")
st.write("Cette section permet d'analyser des fichiers CSV téléchargés par l'utilisateur.")

uploaded_file = st.file_uploader("Choisissez un fichier CSV", type="csv")

if uploaded_file is not None:
    delimiter_option = st.radio(
        "Délimiteur du fichier CSV",
        ["Détection automatique", "Personnalisé"]
    )
    
    if delimiter_option == "Personnalisé":
        delimiter = st.text_input("Entrez le délimiteur", value=",")
    else:
        delimiter = None
    
    try:
        if delimiter is None:
            df = pd.read_csv(uploaded_file, sep=None, engine='python', encoding='utf-8')
        else:
            df = pd.read_csv(uploaded_file, sep=delimiter, encoding='utf-8')
        
        st.write("Aperçu des données:")
        st.dataframe(df.head())
        
        st.write("Statistiques descriptives:")
        st.write(df.describe())
        
        st.write("Informations sur le dataframe:")
        buffer = io.StringIO()
        df.info(buf=buffer)
        s = buffer.getvalue()
        st.text(s)
    except pd.errors.ParserError as e:
        st.error(f"Erreur de parsing du fichier CSV : {e}")
    except UnicodeDecodeError as e:
        st.error(f"Erreur d'encodage : {e}. Essayez de convertir le fichier en UTF-8.")
    except Exception as e:
        st.error(f"Erreur inattendue : {e}")
        st.info("Essayez de sélectionner 'Personnalisé' et d'entrer le bon délimiteur (ex: ',', ';', '\\t' pour tabulation)")
else:
    st.write("Veuillez télécharger un fichier CSV pour commencer l'analyse.")
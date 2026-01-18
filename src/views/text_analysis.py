import streamlit as st
import string

# Liste de stopwords en français (simplifiée)
french_stopwords = [
    "et", "ou", "mais", "donc", "ni", "car", "de", "la", "le", "les", "un", "une", "des", "du", "au", "aux", "ce", "cet",
    "cette", "ces", "dans", "sur", "par", "pour", "avec", "sans", "sous", "en", "à", "chez", "lui", "elle", "eux", "nous",
    "vous", "ils", "elles", "je", "tu", "il", "elle", "on", "me", "te", "se", "y", "en", "que", "qui", "quoi", "dont"
]

# Listes de mots positifs et négatifs pour l'analyse de sentiment
positive_words = ["bien", "excellent", "positif", "heureux", "satisfait", "génial", "super", "fantastique", "parfait"]
negative_words = ["mauvais", "horrible", "négatif", "triste", "mécontent", "terrible", "nul", "décevant", "problème"]


st.title("Analyse de fichiers texte")
st.write("Cette section permet d'analyser des fichiers texte téléchargés par l'utilisateur ou du texte brut.")

# Importer un fichier texte
uploaded_file = st.file_uploader("Choisissez un fichier texte", type="txt")

if uploaded_file is not None:
    try:
        # Lire le contenu du fichier
        text = uploaded_file.read().decode("utf-8")
        st.write("Contenu du fichier :")
        st.text_area("Aperçu du texte", text, height=300)
        # Analyse de base du texte
        st.write("Statistiques du texte :")
        num_lines = len(text.splitlines())
        num_words = len(text.split())
        num_chars = len(text)
        st.write(f"- Nombre de lignes : {num_lines}")
        st.write(f"- Nombre de mots : {num_words}")
        st.write(f"- Nombre de caractères : {num_chars}")
        # Analyse de sentiment avant nettoyage
        st.subheader("Analyse de sentiment (avant nettoyage)")
        positive_count = sum(1 for word in text.split() if word in positive_words)
        negative_count = sum(1 for word in text.split() if word in negative_words)

        if positive_count > negative_count:
            sentiment = "Positif"
        elif negative_count > positive_count:
            sentiment = "Négatif"
        else:
            sentiment = "Neutre"

        st.write(f"Sentiment détecté : **{sentiment}**")
        st.write(f"- Nombre de mots positifs : {positive_count}")
        st.write(f"- Nombre de mots négatifs : {negative_count}")
        # Nettoyage et prétraitement
        st.subheader("Options de nettoyage et prétraitement")
        lowercase = st.checkbox("Convertir en minuscules")
        remove_punctuation = st.checkbox("Supprimer la ponctuation")
        remove_stopwords = st.checkbox("Supprimer les stopwords")

        if st.button("Appliquer le nettoyage"):
            cleaned_text = text
            # Convertir en minuscules
            if lowercase:
                cleaned_text = cleaned_text.lower()
            # Supprimer la ponctuation
            if remove_punctuation:
                cleaned_text = cleaned_text.translate(str.maketrans('', '', string.punctuation))
            # Supprimer les stopwords
            if remove_stopwords:
                cleaned_text = ' '.join(
                    word for word in cleaned_text.split() if word not in french_stopwords
                )
            # Afficher le texte nettoyé
            st.subheader("Texte après nettoyage")
            st.text_area("Texte nettoyé", cleaned_text, height=300)
            # Statistiques après nettoyage
            st.write("Statistiques après nettoyage :")
            num_lines = len(cleaned_text.splitlines())
            num_words = len(cleaned_text.split())
            num_chars = len(cleaned_text)
            st.write(f"- Nombre de lignes : {num_lines}")
            st.write(f"- Nombre de mots : {num_words}")
            st.write(f"- Nombre de caractères : {num_chars}")
            # Analyse de sentiment après nettoyage
            st.subheader("Analyse de sentiment (après nettoyage)")
            positive_count = sum(1 for word in cleaned_text.split() if word in positive_words)
            negative_count = sum(1 for word in cleaned_text.split() if word in negative_words)

            if positive_count > negative_count:
                sentiment = "Positif"
            elif negative_count > positive_count:
                sentiment = "Négatif"
            else:
                sentiment = "Neutre"
                
            st.write(f"Sentiment détecté : **{sentiment}**")
            st.write(f"- Nombre de mots positifs : {positive_count}")
            st.write(f"- Nombre de mots négatifs : {negative_count}")
    except Exception as e:
        st.error(f"Erreur lors de la lecture du fichier : {e}")
else:
    # Permettre à l'utilisateur d'entrer du texte brut
    st.write("Ou entrez du texte brut ci-dessous :")
    text = st.text_area("Entrez votre texte ici", height=300)
    if text:
        # Analyse de base du texte brut
        st.subheader("Statistiques du texte")
        num_lines = len(text.splitlines())
        num_words = len(text.split())
        num_chars = len(text)
        st.write(f"- Nombre de lignes : {num_lines}")
        st.write(f"- Nombre de mots : {num_words}")
        st.write(f"- Nombre de caractères : {num_chars}")
        # Analyse de sentiment avant nettoyage
        st.subheader("Analyse de sentiment (avant nettoyage)")
        positive_count = sum(1 for word in text.split() if word in positive_words)
        negative_count = sum(1 for word in text.split() if word in negative_words)
        if positive_count > negative_count:
            sentiment = "Positif"
        elif negative_count > positive_count:
            sentiment = "Négatif"
        else:
            sentiment = "Neutre"
        st.write(f"Sentiment détecté : **{sentiment}**")
        st.write(f"- Nombre de mots positifs : {positive_count}")
        st.write(f"- Nombre de mots négatifs : {negative_count}")
        # Nettoyage et prétraitement
        st.subheader("Options de nettoyage et prétraitement")
        lowercase = st.checkbox("Convertir en minuscules")
        remove_punctuation = st.checkbox("Supprimer la ponctuation")
        remove_stopwords = st.checkbox("Supprimer les stopwords")
        if st.button("Appliquer le nettoyage"):
            cleaned_text = text
            # Convertir en minuscules
            if lowercase:
                cleaned_text = cleaned_text.lower()
            # Supprimer la ponctuation
            if remove_punctuation:
                cleaned_text = cleaned_text.translate(str.maketrans('', '', string.punctuation))
            # Supprimer les stopwords
            if remove_stopwords:
                cleaned_text = ' '.join(
                    word for word in cleaned_text.split() if word not in french_stopwords
                )
            # Afficher le texte nettoyé
            st.subheader("Texte après nettoyage")
            st.text_area("Texte nettoyé", cleaned_text, height=300)
            # Statistiques après nettoyage
            st.subheader("Statistiques après nettoyage")
            num_lines = len(cleaned_text.splitlines())
            num_words = len(cleaned_text.split())
            num_chars = len(cleaned_text)
            st.write(f"- Nombre de lignes : {num_lines}")
            st.write(f"- Nombre de mots : {num_words}")
            st.write(f"- Nombre de caractères : {num_chars}")
            # Analyse de sentiment après nettoyage
            st.subheader("Analyse de sentiment (après nettoyage)")
            positive_count = sum(1 for word in cleaned_text.split() if word in positive_words)
            negative_count = sum(1 for word in cleaned_text.split() if word in negative_words)
            if positive_count > negative_count:
                sentiment = "Positif"
            elif negative_count > positive_count:
                sentiment = "Négatif"
            else:
                sentiment = "Neutre"
            st.write(f"Sentiment détecté : **{sentiment}**")
            st.write(f"- Nombre de mots positifs : {positive_count}")
            st.write(f"- Nombre de mots négatifs : {negative_count}")
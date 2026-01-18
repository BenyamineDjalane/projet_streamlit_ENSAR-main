import streamlit as st

##########################
# ----- Page setup ----- #
##########################

accueil_page = st.Page(
    page="views/accueil.py",
    title="Accueil",
    icon="🏠",
    default=True
)

img_analysis_page = st.Page(
    page="views/img_analysis.py",
    title="Analyse d'images",
    icon="🖼️"
)

data_viz_page = st.Page(
    page="views/data_visualization.py",
    title="Visualisation de données",
    icon="📊"
)

csv_analysis_page = st.Page(
    page="views/csv_analysis.py",
    title="Analyse de CSV",
    icon="📁"
)

text_analysis_page = st.Page(
    page="views/text_analysis.py",
    title="Analyse de texte",
    icon="📝"
)

############################
# ------ Navigation ------ #
############################

pg = st.navigation(
    {
        "Accueil": [accueil_page],
        "Analyses": [
            img_analysis_page,
            data_viz_page,
            csv_analysis_page,
            text_analysis_page
        ]
    }
)

st.logo("https://streamlit.io/images/brand/streamlit-mark-color.png")

pg.run()
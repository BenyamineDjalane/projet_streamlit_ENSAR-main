# Data Science Project – ENSAR Poitiers

This repository contains a **Data Science group project for ENSAR Poitiers**. The project brings together multiple functionalities, including:

- CSV data analysis and visualization
- Text analysis
- Image analysis

All features are integrated into an interactive **Streamlit** application.

```
streamlit-app
├── src
│   ├── app.py                  # App streamlit
│   ├── requirements.txt
│   └── views
│       ├── accueil.py 			# Homepage
│       ├── data_visualization.py 	# CSV Visualisation
│       ├── text_analysis.py     	# Text Analysis
│   	├── img_analysis.py     	# Image Analysis
│     	└── csv_analysis.py     	# CSV Analysis
└── README.md
```

## Setup Instructions

1. **Clone the repository**:

   ```
   git clone <repository-url>
   cd streamlit-app
   ```
2. **Install the required packages**:
   It is recommended to create a virtual environment before installing the dependencies.

   ```
   pip install -r requirements.txt
   ```
3. **Run the application**:

   ```
   streamlit run src/app.py
   ```

## Usage

- Navigate through the sidebar to access different functionalities:
  - **Analyse de CSV**: Upload and analyze CSV files.
  - **Visualisation de données**: Create visualizations based on the uploaded data.
  - **Analyse de texte**: Upload text files or enter raw text for analysis.
  - **Analyse d'images** : Upload image

## Dependencies

The project requires the following Python packages:

- Streamlit
- Pandas
- Matplotlib
- Seaborn

Make sure to check the `requirements.txt` file for the specific versions used in this project.

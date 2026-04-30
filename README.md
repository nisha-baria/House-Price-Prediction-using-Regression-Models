# 🏠 House Price Prediction System

This project is an interactive Machine Learning web application built to estimate house prices in various cities of Gujarat. It provides real-time valuations based on property features using a trained regression model.

## ✨ Features
- **Interactive Dashboard:** Built with **Streamlit** for a smooth user experience.
- **Machine Learning Powered:** Uses a Linear Regression model to predict prices.
- **Dynamic Inputs:** Users can adjust Area, Number of Bedrooms, Property Age, and Location.
- **Visual Analytics:** Includes charts to show how different features impact the price.

## 📂 Project Structure
- `data/`: Contains `housing_data.csv` used for model training.
- `notebooks/`: Includes `analysis.ipynb` for Exploratory Data Analysis (EDA) and Model Training.
- `model/`: Stores the trained model file `house_model.pkl`.
- `src/`: Contains the main application logic (`app.py`).
- `README.md`: Project documentation.

## 🛠️ Tech Stack
- **Language:** Python
- **Libraries:** Pandas, Scikit-learn, Numpy, Joblib
- **Frontend:** Streamlit
- **Visualization:** Matplotlib / Seaborn

## 🚀 How to Run
1. Install requirements: `pip install -r requirements.txt`
2. Run the app: `streamlit run src/app.py`

Car Price Prediction & EDA Dashboard

Overview:
This project analyzes used car data from PakWheels.com and builds a Machine Learning model to predict car prices.
It also includes an interactive Streamlit dashboard for:

--Exploring car price trends by city, fuel type, and model year.
--Predicting prices based on car details (mileage, engine size, and model year).

The project showcases Data Cleaning, Exploratory Data Analysis (EDA), Machine Learning, and Dashboard Development.

Features

--EDA Dashboard with interactive filters for city, fuel type, and year.

--Visualizations built with Plotly (trends, price distributions, KPIs).

--Car Price Predictor using a trained ML model.

--End-to-End workflow: Data Cleaning → EDA → Model Training → Deployment.

Tech Stack

--Python (pandas, numpy, scikit-learn, joblib)

--Data Visualization: seaborn, matplotlib, plotly

--Machine Learning: Linear Regression

--Dashboard: Streamlit

--Data Source: PakWheels.com (scraped dataset)

Project Structure
car-price-prediction/
│-- car_price_app.py      # Streamlit dashboard & predictor
│-- car_price_model.pkl   # Trained ML model (saved using joblib)
│-- pak_wheels.csv        # Complete dataset
│-- cleaned_cars.csv      # Cleaned dataset
│-- notebooks.ipynb       # Jupyter notebooks for EDA & model training
│-- README.md             # Project documentation
│-- requirements.txt      # Project required dependencies

🚀 Live Demo  

You can try the project here:  
[Car Price Prediction & EDA Dashboard](https://car-price-prediction-gqbhdxpmew6gj5mref6frd.streamlit.app/)

How to Run

1️⃣ Clone the repository:

git clone https://github.com/aliak09/car-price-prediction.git
cd car-price-prediction


2️⃣ Install dependencies:

pip install -r requirements.txt


3️⃣ Run Streamlit app:

streamlit run car_price_app.py

Example Dashboard

EDA Dashboard:
Explore car price patterns across different cities, fuel types, and years.

Car Price Predictor:
Enter car details → Get estimated price instantly.

Data Source:

The dataset was collected from PakWheels.com, a popular car listing platform in Pakistan.

Contact:

If you like this project, feel free to connect!

Author: M.Ali
Email: aliak9901@gmail.com

This project is a great addition to your Data Science & ML portfolio, as it demonstrates real-world data handling, visualization, machine learning, and deployment skills.

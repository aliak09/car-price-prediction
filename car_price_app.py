import streamlit as st
import joblib
import numpy as np
import pandas as pd
import plotly.express as px

#Streamlit page config
st.set_page_config(page_title="Car Price Analysis & Prdiction", layout="wide")

#load saved model
model=joblib.load("car_price_model.pkl")

#Loading data set 
df_clean=pd.read_csv("cleaned_cars.csv")

#sidebar navigation
st.sidebar.title("Navigation")
app_mode=st.sidebar.selectbox("Choose Page:", ["EDA Dashboard", "Car Price Predictor"])

# -------------------------------
# EDA Dashboard
# -------------------------------

if app_mode == "EDA Dashboard":
    st.title("Car Price EDA Dashboard")
    st.write("Explore Car prices by City, Fuel type and Transmission.")
    st.write("Note: All the Analysis is based on the data collected from used cars section of pakwheels.com")
    
    #Sidebar Filters
    st.sidebar.header("Filters")
    city_filter=st.sidebar.multiselect("Select Cities:", df_clean["City"].unique())
    fuel_filter=st.sidebar.multiselect("Select Fuel Types:", df_clean["Fuel Type"].unique())
    year_filter=st.sidebar.slider("Select Model Year Range:",
                                       int(df_clean["Model"].min()),
                                       int(df_clean["Model"].max()),
                                       (2010,2025))
    
    #Applying filter
    filtered_df= df_clean.copy()
    if city_filter:
        filtered_df=filtered_df[filtered_df["City"].isin(city_filter)]
    if fuel_filter:
        filtered_df=filtered_df[filtered_df["Fuel Type"].isin(fuel_filter)]
    filtered_df= filtered_df[(filtered_df["Model"]>= year_filter[0]) & (filtered_df["Model"]<= year_filter[1])]

    #KPIs
    avg_price = filtered_df["Price in Digits"].mean() if not filtered_df.empty else 0
    max_price = filtered_df["Price in Digits"].max() if not filtered_df.empty else 0
    total_cars = len(filtered_df)

    col1,col2,col3 = st.columns(3)
    col1.metric("Average Price", f"PKR {avg_price:,.0f}")
    col2.metric("Most Expensive Car", f"PKR {max_price:,.0f}")
    col3.metric("Total Cars", total_cars)

    #Charts
    st.subheader("Average Price by City (Top 10)")
    avg_price_city=filtered_df.groupby("City")["Price in Digits"].mean().sort_values(ascending=False).head(10)
    fig1=px.bar(avg_price_city, x=avg_price_city.values, y=avg_price_city.index, orientation= "h", title= "Top 10 Cities by Avg")
    st.plotly_chart(fig1)
    st.write("Smaller cities like **Chiniot and Narowal** surprisingly show the highest average prices, possibly due to luxury car dominance.")
    
    #Price vs Model Year
    st.subheader("Price Trend by Model Year")
    fig2 = px.scatter(filtered_df, x="Model", y="Price in Digits", color="Fuel Type", trendline="ols", title="Price vs Model Year")
    st.plotly_chart(fig2)
    st.write("Newer models (2020+) show a clear trend of increasing prices compared to older models.")

    #Average Price by fuel
    st.subheader("Fuel Type vs Average Price")
    avg_price_fuel = filtered_df.groupby("Fuel Type")["Price in Digits"].mean().sort_values(ascending=False)
    fig3 = px.bar(avg_price_fuel, x=avg_price_fuel.index, y=avg_price_fuel.values, title="Fuel Type vs Avg Price")
    st.plotly_chart(fig3)
    st.write("Diesel and Electric vehicles are priced higher on average, while Petrol cars remain the most affordable.")
    
# -------------------------------
# Car Price Predictor
# -------------------------------
if app_mode =="Car Price Predictor":
    st.title("Car Price Predictor")
    st.write("Enter car details below to predict its estimated price.")

    #Input from user
    mileage=st.number_input("Mileage (KM)",min_value=0, step=1000)
    engine=st.number_input("Engine Size (CC)", min_value=600, step=100)
    model_year=st.number_input("Model Year", min_value=2000, max_value=2025, step=1)

    if st.button("Predict Price"):
        if engine <600 or model_year < 1980:
            st.error("Please enter valid car details.")
        else:
            # Arrange input into 2D array (because sklearn expects [n_samples, n_features])
            features=np.array([[mileage, engine, model_year]])
            prediction=model.predict(features)[0]
            st.success(f"Estimated Price: PKR {prediction:,.0f}")
#Resource
st.markdown("---")
st.caption("Data Source: PakWheels.com")

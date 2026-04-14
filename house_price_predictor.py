# Title: House Price Predictor
# Description: Predict house prices using Linear Regression

import pandas as pd
from sklearn.linear_model import LinearRegression

def main():
    # Sample dataset
    data = {
        "Area": [500, 800, 1000, 1200, 1500],
        "Price": [100000, 150000, 200000, 250000, 300000]
    }

    df = pd.DataFrame(data)

    X = df[["Area"]]
    y = df["Price"]

    # Train model
    model = LinearRegression()
    model.fit(X, y)

    # Predict new value
    new_area = [[1100]]
    predicted_price = model.predict(new_area)

    print("Predicted price for area 1100:", int(predicted_price[0]))

if __name__ == "__main__":
    main()

import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression

""" fits a linear regression model to atmospheric CO2 data over time,
    predicts the CO2 level for the year 2030, and plots the regression line"""
def linear_regression(years_since_1958_list, atmospheric_co2_list):
    clean_years_since_1958_list = []
    clean_atmospheric_co2_list = []

    for i in range (len(years_since_1958_list)):#does not use a row if it includes none instead of a number
        if years_since_1958_list[i] is not None and atmospheric_co2_list[i] is not None:
            clean_years_since_1958_list.append(years_since_1958_list[i])
            clean_atmospheric_co2_list.append(atmospheric_co2_list[i])

    x = np.array(clean_years_since_1958_list)#converst into NumPy arrays
    y = np.array(clean_atmospheric_co2_list)
    x = x.reshape(-1, 1)#reshapes a one-dimensional array into a two-dimensional array

    model = LinearRegression()#creates a linear regression model
    model.fit(x, y)#trains model using x and y

    new_prediction = model.predict([[2030-1958]])#predicts atmospheric CO2 in 2030
    print("The atmospheric CO2 in 2030 is predicted to be", new_prediction[0])
    y_predict = model.predict(x)

    slope=model.coef_[0]
    intercept=model.intercept_
    print(f"y = {slope}x + {intercept}")

    r_squared=model.score(x,y)
    print(f"R² = {r_squared}")

    plt.scatter(x, y, label="data point")
    plt.plot(x, y_predict, color="red", label="Linear regression")
    plt.title("Linear regression of atmospheric CO2 since 1958")
    plt.xlabel("Years since 1958")
    plt.ylabel("Atmospheric CO2 (ppm)")
    plt.legend()
    plt.show()

    return model.coef_[0], model.intercept_, new_prediction[0], y_predict
linear_regression(years_since_1958, atmospheric_co2)





  


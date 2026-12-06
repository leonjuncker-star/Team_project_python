
import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression

""" fits a linear regression model to atmospheric CO2 data over time,
    predicts the CO2 level for the year 2030, and plots the regression line"""
def linear_regression(years_since_1958_list, atmospheric_co2_list):
    clean_years_since_1958_list = []
    clean_atmospheric_co2_list = []

    for i in range (len(years_since_1958_list)):#Does not use a row if it includes none instead of a number because a regression can only use numbers
        if years_since_1958_list[i] is not None and atmospheric_co2_list[i] is not None:
            clean_years_since_1958_list.append(years_since_1958_list[i])
            clean_atmospheric_co2_list.append(atmospheric_co2_list[i])

    linear_years = np.array(clean_years_since_1958_list)#Converts into NumPy arrays
    linear_co2 = np.array(clean_atmospheric_co2_list)
    linear_years = linear_years.reshape(-1, 1)#Reshapes a one-dimensional array into a two-dimensional array

    model = LinearRegression()#Creates a linear regression model
    model.fit(linear_years, linear_co2)#Trains model

    linear_prediction = model.predict([[2030-1958]])#Predicts atmospheric CO2 in 2030
    print("The atmospheric CO2 in 2030 is predicted to be", linear_prediction[0])
    linear_co2_predict = model.predict(linear_years)#Predicts the atmospheric co2 for every year after 1958

    slope=model.coef_[0]
    intercept=model.intercept_
    print(f"y = {slope}x + {intercept}")

    r_squared=model.score(linear_years,linear_co2)
    print(f"R² = {r_squared}")

    plt.scatter(linear_years, linear_co2, label="data point")
    plt.plot(linear_years, linear_co2_predict, color="red", label="Linear regression")
    plt.title("Linear regression of atmospheric CO2 since 1958")
    plt.xlabel("Years since 1958")
    plt.ylabel("Atmospheric CO2 (ppm)")
    plt.legend()
    plt.savefig("Linear_regression_graph.png", dpi=150, bbox_inches="tight")#Saves graph 
    plt.show()

    

    return model.coef_[0], model.intercept_, linear_prediction[0], linear_co2_predict, clean_years_since_1958_list, clean_atmospheric_co2_list
linear_regression(years_since_1958, atmospheric_co2)




  


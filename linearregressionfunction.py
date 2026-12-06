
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

    linear_years = np.array(clean_years_since_1958_list)#converst into NumPy arrays
    linear_co2 = np.array(clean_atmospheric_co2_list)
    linear_years = linear_years.reshape(-1, 1)#reshapes a one-dimensional array into a two-dimensional array

    model = LinearRegression()#creates a linear regression model
    model.fit(linear_years, linear_co2)#trains model

    linear_prediction = model.predict([[2030-1958]])#predicts atmospheric CO2 in 2030
    print("The atmospheric CO2 in 2030 is predicted to be", linear_prediction[0])
    linear_co2_predict = model.predict(linear_years)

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
    plt.show()

    return model.coef_[0], model.intercept_, linear_prediction[0], linear_co2_predict, clean_years_since_1958_list, clean_atmospheric_co2_list
linear_regression(years_since_1958, atmospheric_co2)

linear_regression(years_since_1958,atmospheric_co2)

def save_results(clean_years_since_1958_list,clean_atmospheric_co2_list,linear_co2_predict,polynomial_co2_predict):
    with open("results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Years since 1958","Atmospheric CO2","Linear regression predicted CO2","Polynomial regression predicted CO2"])

        for i in range(len(clean_years_since_1958_list)):
            writer.writerow([clean_years_since_1958_list[i],clean_atmospheric_co2_list[i]],linear_co2_predict[i],polynomial_co2_predict[i])



  


"""Finalised final project file: Atmospheric CO2 concentration analyzer and predictor | @authors: Léon Juncker, Victoria Baptista Da Silva and Vasile Rosu"""
# Importing necessary libraries
import csv
import matplotlib.pyplot as plt #Don't forget to run "pip install matplotlib/seaborn" for all libraries that aren't installed".
import seaborn as sns
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

def dataset_cleaner(dataset_name):
    years_since_1958_list = []
    atmospheric_co2_list = []
    invalid_readings_count = 0
    path = f'data/{dataset_name}' #Document should be within the same directory as PyCharm.
    with open(path, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            try:
                years_since_1958 = (float(row[2]) - 1958)
                atmospheric_co2 = float(row[3])
                if years_since_1958 == "" or years_since_1958 < 0 or years_since_1958 > 100:
                    raise ValueError
                elif atmospheric_co2 == "" or atmospheric_co2 == "not_recorded" or atmospheric_co2 > 500 or atmospheric_co2 < 150: #Atmospheric Co2 has never reached under 150 ppm and never over 500ppm in the last 1 million years.
                    raise ValueError
                else:
                    atmospheric_co2_list.append(atmospheric_co2)
                    years_since_1958_list.append(years_since_1958)
            except ValueError: #Ensures a non-numerical current value doesn't cause the program to crash.
                invalid_readings_count += 1
                continue
    print(f"{invalid_readings_count} invalid or missing readings detected.")
    return years_since_1958_list, atmospheric_co2_list

# years_since_1958, atmospheric_co2 = dataset_cleaner(dataset_name)
# print(dataset_cleaner(dataset_name))

""" Plots 3 types of functions (line, scatter and density) based off the atmospheric CO2 concentration data"""
# @author: Léon Juncker
def plotting_func(years, co2):
    plt.figure(figsize=(10, 10))
    plt.plot(years, co2, marker="none", label="Measured atmospheric PPM") #Data density
    plt.title("Atmospheric CO2 Concentration (in ppm) as a function of years since 1958")
    plt.xlabel("Years since 1958")
    plt.ylabel("Atmospheric CO2 Concentration (in ppm)")
    plt.grid(True)
    plt.legend()
    plt.show()

    plt.figure(figsize=(10, 10))
    plt.scatter(years, co2, marker="o", label="Measured atmospheric PPM")
    plt.title("Atmospheric CO2 Concentration (in ppm) as a function of years since 1958")
    plt.xlabel("Years since 1958")
    plt.ylabel("Atmospheric CO2 Concentration (in ppm)")
    plt.grid(True)
    plt.legend()
    plt.show()

    sns.kdeplot(co2)
    plt.title("Atmospheric CO2 Concentration (in ppm) measurement density")
    plt.xlabel("Atmospheric CO2 (in PPM)")
    plt.ylabel("Density of Atmospheric CO2 Concentration (in PPM) measurement")
    plt.grid(True)
    plt.show()

# plotting_func(years_since_1958,atmospheric_co2)

""" Fits a linear regression to the atmospheric CO2 concentration over time data and predicts the CO2 level from 2017 (end date of dataset) till 2030"""
# @author: Victoria Baptista Da Silva
def linear_regression(years_list, atmospheric_co2_list):
    linear_years = np.array(years_list)#converts into NumPy arrays
    linear_co2 = np.array(atmospheric_co2_list)
    linear_years = linear_years.reshape(-1, 1)#reshapes a one-dimensional array into a two-dimensional array

    model_linear = LinearRegression()#creates a linear regression model
    model_linear.fit(linear_years, linear_co2)#trains model

    linear_prediction_2030 = model_linear.predict([[2030-1958]])#predicts atmospheric CO2 in 2030
    print("The atmospheric CO2 Concentration in 2030 is predicted to be", linear_prediction_2030[0])
    linear_co2_predict = model_linear.predict(linear_years)

    slope=model_linear.coef_[0]
    intercept=model_linear.intercept_
    print(f"y = {slope}x + {intercept}")

    r_squared=model_linear.score(linear_years,linear_co2)
    print(f"R² = {r_squared}")

    plt.scatter(linear_years, linear_co2, label="data point")
    plt.plot(linear_years, linear_co2_predict, color="red", label="Linear regression")
    plt.title("Linear regression of atmospheric CO2 Concentration (in ppm) since 1958")
    plt.xlabel("Years since 1958")
    plt.ylabel("Atmospheric CO2 Concentration (in ppm)")
    plt.grid()
    plt.legend()
    plt.show()

    return model_linear, model_linear.coef_[0], model_linear.intercept_, linear_prediction_2030[0], linear_co2_predict
# linear_regression(years_since_1958, atmospheric_co2) ##Can delete?

# predicted_increase_in_CO2_per_year, modelled_CO2_ppm_in_1958, CO2_ppm_predicted_2030, predicted_CO2_ppm_since1958 = linear_regression(years_since_1958, atmospheric_co2)

""" Saves the cleaned data into its own CSV."""
# @author: Victoria Baptista Da Silva
def save_results(years_list,co2_ppm_list,co2_ppm_predictions_linear, co2_ppm_predict_polynomial):
    with open("results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Years since 1958","Atmospheric CO2","Linear regression predicted CO2","Polynomial regression predicted CO2"])#Writes the header for each column

        for i in range(len(years_list)): #Adds each list as its own column
            writer.writerow([years_list[i],co2_ppm_list[i],co2_ppm_predictions_linear[i], co2_ppm_predict_polynomial[i]])

""" Fits a linear regression to the atmospheric CO2 concentration over time data and predicts the CO2 level from 2017 (end date of dataset) till 2030"""
# @author: Vasile Rosu
def polynomial_regression(years_list, atmospheric_co2_list, degree = 2):
    x = np.array(years_list).reshape(-1, 1) #Reshapes the data into a 2d array of dimensions number of samples x number of features
    y = np.array(atmospheric_co2_list) #Transforms the output list into a np array

    poly = PolynomialFeatures(degree=degree) #Sets the degree for the polynomial regression, here 2.

    x = np.array(years_list).reshape(-1, 1) #Reshapes the data into a 2d array of dimensions number of samples x number of features
    y = np.array(atmospheric_co2_list) #Transforms the output list into a np array

    poly = PolynomialFeatures(degree=degree) #Sets the degree for the polynomial regression, here 2.

    x_poly = poly.fit_transform(x) #Transforms x into an array of shape [X, X^2]
    model_poly = LinearRegression() #Assigns the model type, here it is linear since we already squared the data previously
    model_poly.fit(x_poly, y) #Fits a model to the quadratic data

    target_2030_poly = poly.transform([[2030 - 1958]]) #Reshapes 72 into an array that works with the polynomial (see x_poly)
    poly_prediction_2030 = model_poly.predict(target_2030_poly)[0]
    print("The atmospheric CO2 in 2030 is predicted to be", poly_prediction_2030, "by the polynomial model")

    poly_prediction = model_poly.predict(x_poly)
    slope_2nd_deg_poly = model_poly.coef_[2] #index 0 is the coefficient for the intercept
    slope_1st_deg_poly = model_poly.coef_[1]
    intercept_poly = model_poly.intercept_
    print(f"y = {slope_2nd_deg_poly}x^2 {slope_1st_deg_poly}x + {intercept_poly}")

    r_squared_poly = model_poly.score(x_poly, y)
    print(f"R² = {r_squared_poly}")

    plt.scatter(years_list, atmospheric_co2_list, label="data point")
    plt.plot(years_list, model_poly.predict(x_poly), color="red", label="Polynomial regression")
    plt.title("Polynomial regression of atmospheric CO2 since 1958")
    plt.xlabel("Years since 1958")
    plt.ylabel("Atmospheric CO2 (ppm)")
    plt.grid()
    plt.legend()
    plt.show()
    
    return model_poly, slope_2nd_deg_poly, slope_1st_deg_poly, intercept_poly, poly_prediction_2030, poly_prediction  #Returns a polynomial model

def mean_absolute_error(y_true, y_pred):
    absolute_error = 0 #Initializes the error to 0
    for i in range(len(y_true)): #Takes every item from the true output list
        absolute_error += abs(y_true[i] - y_pred[i]) #Applies the absolute error formula

    mae = absolute_error/len(y_true) #Calculates the mean error
    return mae

def data_split(list1, list2, training_size):
    if len(list1) != len(list2):  # dimensions must match for same size sets
        raise ValueError

    index = int(len(list1) * training_size) #Finds the cutoff index

    training1 = np.array(list1[:index]) #Splits the data into 2 sets
    training2 = np.array(list2[:index])

    validation1 = np.array(list1[index:])
    validation2 = np.array(list2[index:])
    return training1, training2, validation1, validation2

"""Compares two different models, creates a graph and outputs  the mean absolute error"""
def compare_models(linear_model, poly_model, validation_features, true_values, training_features, training_outputs):
    validation_features = validation_features.reshape(-1, 1)

    prediction1 = linear_model.predict(validation_features) #Uses the models to predict the validation output

    poly = PolynomialFeatures(degree=2) #Sets the degree for the polynomial regression, here 2.
    validation_features_poly = poly.fit_transform(validation_features)
    prediction2 = poly_model.predict(validation_features_poly)

    error1 = mean_absolute_error(true_values, prediction1) #Evaluates the quality of the model
    error2 = mean_absolute_error(true_values, prediction2)

    plt.figure(figsize=(10, 10)) #Plots the comparison between models
    plt.scatter(training_features, training_outputs, marker="s", s=4, label="Training data")
    plt.scatter(validation_features, prediction1, marker="o", s=4, label=f"Linear model, error for prediction:{error1:.2f} ppm, error for training:{mean_absolute_error(training_outputs, linear_model.predict(np.array(training_features).reshape(-1,1))):.2f} ppm")
    plt.scatter(validation_features, prediction2, marker="o", s=4, label=f"Polynomial model, error for prediction:{error2:.2f} ppm, error for training:{mean_absolute_error(training_outputs, poly_model.predict(poly.fit_transform(np.array(training_features).reshape(-1,1)))):.2f} ppm")
    plt.scatter(validation_features, true_values, marker="o", s=4, label="Actual data")
    plt.title("Comparison between the two models")
    plt.xlabel("Years since 1958")
    plt.ylabel("CO2 levels (ppm)")
    plt.grid(True)
    plt.legend()
    plt.show()

    return error1, error2

def whole_data(features, linear_model, poly_model):
    x = np.array(features).reshape(-1, 1)
    poly = PolynomialFeatures(degree=2)
    x_poly = poly.fit_transform(x)
    return linear_model.predict(x), poly_model.predict(x_poly)

def main(dataset_name):
    years_since_1958, atmospheric_co2 = dataset_cleaner(dataset_name)
    years_training, co2_training, years_validation, co2_validation = data_split(years_since_1958, atmospheric_co2, 0.8)
    plotting_func(years_since_1958, atmospheric_co2)
    linear_model, predicted_increase_in_co2_ppm, modelled_co2_ppm_in_1958, co2_ppm_predicted_2030_linear, predicted_co2_ppm_linear = linear_regression(years_training, co2_training)
    polynomial_model, slope_2nd_deg_poly, slope_1st_deg_poly, intercept_poly, co2_ppm_predicted_2030_poly, predicted_co2_ppm_poly = polynomial_regression(years_training, co2_training)
    whole_linear, whole_polynomial = whole_data(years_since_1958, linear_model, polynomial_model)
    save_results(years_since_1958, atmospheric_co2, whole_linear, whole_polynomial)
    compare_models(linear_model, polynomial_model, years_validation, co2_validation, years_training, co2_training)

dataset_name = "MaunaLoaCO2.csv" #The file needs to be within the same directory as the PyCharm file.
main(dataset_name)

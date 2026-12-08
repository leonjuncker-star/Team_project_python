"""Finalised final project file: Atmospheric CO2 concentration analyzer and predictor | @authors: Léon Juncker, Victoria Baptista Da Silva and Vasile Rosu"""
# Importing necessary libraries
import csv
import matplotlib.pyplot as plt #Don't forget to run "pip install matplotlib/seaborn" for all libraries that aren't installed".
import seaborn as sns
import numpy as np
from sklearn.linear_model import LinearRegression
dataset_name = "MaunaLoaCO2.csv" #The file needs to be within the same directory as PyCharm.

# FUNCTIONS REQUIRED FOR THE PROGRAM AND THEIR AUTHORS:
# Cleans and processes the dataset
# @author: Léon Juncker
def dataset_cleaner(dataset_name):
    years_since_1958_list = []
    atmospheric_co2_list = []
    invalid_readings_count = 0
    path = f'{dataset_name}' #Document should be within the same directory as PyCharm.
    with open(path, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            try:
                years_since_1958 = (float(row[2]) - 1958)
                atmospheric_co2 = float(row[3])
                if years_since_1958 == "" or years_since_1958 < 0 or years_since_1958 > 100:
                    years_since_1958_list.append(None) #Records "none" to indicate to the reader a value recording was attempted but failed because of an invalid date (simply continuing loses that information)
                    atmospheric_co2_list.append(None)
                    invalid_readings_count += 1
                    print(f"{invalid_readings_count} invalid readings detected.")
                    continue
                elif atmospheric_co2 == "" or atmospheric_co2 == "not_recorded" or atmospheric_co2 > 500 or atmospheric_co2 < 150: #Atmospheric Co2 has never reached under 150 ppm and never over 500ppm in the last 1 million years.
                    raise ValueError
                else:
                    atmospheric_co2_list.append(atmospheric_co2)
                    years_since_1958_list.append(years_since_1958)
            except ValueError: #Ensures a non-numerical current value doesn't cause the program to crash.
                years_since_1958_list.append(years_since_1958)
                atmospheric_co2_list.append(None) #Records "none" to indicate to the reader a value recording was attempted on a valid date but failed because of a faulty reading (simply continuing creates a mismatch between the date and CO2's indexing.)
                invalid_readings_count += 1
                print(f"{invalid_readings_count} invalid readings detected.")
                continue
    return years_since_1958_list, atmospheric_co2_list

# years_since_1958, atmospheric_co2 = dataset_cleaner(dataset_name)
# print(dataset_cleaner(dataset_name))

# Plots 3 types of functions (line, scatter and density) based off the atmospheric CO2 concentration data
# @author: Léon Juncker
def plotting_func(years, co2):
    plt.figure(figsize=(10, 10))
    plt.plot(years, co2, marker="none", label="Measured atmospheric PPM") #Data density
    plt.title("Atmospheric CO2 PPM as a function of years since 1958")
    plt.xlabel("Years since 1958")
    plt.ylabel("Atmospheric CO2 PPM")
    plt.grid(True)
    plt.legend()
    plt.show()

    plt.figure(figsize=(10, 10))
    plt.scatter(years, co2, marker="o", label="Measured atmospheric PPM")
    plt.title("Atmospheric CO2 PPM as a function of years since 1958")
    plt.xlabel("Years since 1958")
    plt.ylabel("Atmospheric CO2 PPM")
    plt.grid(True)
    plt.legend()
    plt.show()

    sns.kdeplot(co2)
    plt.title("Atmospheric CO2 (in PPM) frequency ")
    plt.xlabel("Atmospheric CO2 (in PPM)")
    plt.ylabel("Frequency of atmospheric CO2 (in PPM) measurement")
    plt.grid(True)
    plt.show()

# plotting_func(years_since_1958,atmospheric_co2)

# Fits a linear regression to the atmospheric CO2 concentration over time data and predicts the CO2 level from 2017 (end date of dataset) till 2030
# @author: Victoria Baptista Da Silva
def linear_regression(years_since_1958_list, atmospheric_co2_list):
    clean_years_since_1958_list = []
    clean_atmospheric_co2_list = []

    for i in range(len(years_since_1958_list)):  #Does not use a row if it includes none instead of a number because regressions don't support "none" as a value.
        if years_since_1958_list[i] is not None and atmospheric_co2_list[i] is not None:
            clean_years_since_1958_list.append(years_since_1958_list[i])
            clean_atmospheric_co2_list.append(atmospheric_co2_list[i])

    linear_years = np.array(clean_years_since_1958_list)#converts into NumPy arrays
    linear_co2 = np.array(clean_atmospheric_co2_list)
    linear_years = linear_years.reshape(-1, 1)#reshapes a one-dimensional array into a two-dimensional array

    model = LinearRegression()#creates a linear regression model
    model.fit(linear_years, linear_co2)#trains model

    linear_prediction_2030 = model.predict([[2030-1958]])#predicts atmospheric CO2 in 2030
    print("The atmospheric CO2 in 2030 is predicted to be", linear_prediction_2030[0])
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

    return model.coef_[0], model.intercept_, linear_prediction_2030[0], linear_co2_predict
# linear_regression(years_since_1958, atmospheric_co2)

# predicted_increase_in_CO2_per_year, modelled_CO2_ppm_in_1958, CO2_ppm_predicted_2030, predicted_CO2_ppm_since1958 = linear_regression(years_since_1958, atmospheric_co2)

# Saves the cleaned data into its own CSV.
# @author: Victoria Baptista Da Silva
def save_results(years_list,co2_ppm_list,co2_ppm_predictions_linear):#Uses the original cleaned list (from dataset_cleaner) containing "none" for better data interpretation (indicates where a reading failed to be taken instead of just ignoring it)
#readd: polynomial predictions
    with open("results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Years since 1958","Atmospheric CO2","Linear regression predicted CO2","Polynomial regression predicted CO2"])#Writes the header for each column

        for i in range(len(years_list)): #Adds each list as a its own column
            writer.writerow([years_list[i],co2_ppm_list[i],co2_ppm_predictions_linear[i]])
#readd: polynomial_co2_ppm_predict[i]] in the above list

def main(dataset_name):
    years_since_1958, atmospheric_co2 = dataset_cleaner(dataset_name)
    plotting_func(years_since_1958, atmospheric_co2)
    predicted_increase_in_CO2_ppm, modelled_CO2_ppm_in_1958, CO2_ppm_predicted_2030_linear, predicted_CO2_ppm_linear = linear_regression(years_since_1958, atmospheric_co2)
    # readd: polynomial_co2_ppm_predict in the above list
    save_results(years_since_1958, atmospheric_co2, predicted_CO2_ppm_linear)
    #readd: polynomial_co2_ppm_predict in the above list

main(dataset_name)


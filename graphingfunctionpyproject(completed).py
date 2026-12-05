# """Cleans and process the dataset"""
# import csv
# name = "MaunaLoaCO2"
# def dataset_cleaner(name):
#     years_since_1958_list = []
#     atmospheric_co2_list = []
#     invalid_readings_count = 0
#     path = f'data/{name}.csv'
#     with open(path, "r", newline="") as file:
#         reader = csv.reader(file)
#         next(reader)
#         for row in reader:
#             try:
#                 years_since_1958 = (float(row[2]) - 1958)
#                 atmospheric_co2 = float(row[3])
#                 if years_since_1958 == "" or years_since_1958 < 0 or years_since_1958 > 100:
#                     years_since_1958_list.append(None)
#                     atmospheric_co2_list.append(None)
#                     invalid_readings_count += 1
#                     print(f"{invalid_readings_count} invalid readings detected.")
#                     continue
#                 elif atmospheric_co2 == "" or atmospheric_co2 == "not_recorded" or atmospheric_co2 > 500 or atmospheric_co2 < 150: #Atmospheric Co2 has never reached under 150 ppm and never over 500ppm.
#                     raise ValueError
#                 else:
#                     atmospheric_co2_list.append(atmospheric_co2)
#                     years_since_1958_list.append(years_since_1958)
#             except ValueError: #Ensures a non-numerical current value doesn't cause the program to crash.
#                 atmospheric_co2_list.append(None)
#                 years_since_1958_list.append(years_since_1958)
#                 invalid_readings_count += 1
#                 continue
#     return years_since_1958_list, atmospheric_co2_list
#
# years_since_1958, atmospheric_co2 = dataset_cleaner(name)
# print(dataset_cleaner(name))


import matplotlib.pyplot as plt #Don't forget to run "pip install matplotlib/seaborn".
import seaborn as sns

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

plotting_func(years_since_1958,atmospheric_co2)




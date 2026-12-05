"""Cleans and process the dataset"""
import csv
name = input("Please enter the file name: ") #The file needs to be within a "data" folder, within the same directory as PyCharm.
def dataset_cleaner(name):
    years_since_1958_list = []
    atmospheric_co2_list = []
    invalid_readings_count = 0
    path = f'data/{name}.csv'
    with open(path, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            try:
                years_since_1958 = (float(row[2]) - 1958)
                atmospheric_co2 = float(row[3])
                if years_since_1958 == "" or years_since_1958 < 0 or years_since_1958 > 100:
                    years_since_1958_list.append(None)
                    atmospheric_co2_list.append(None)
                    invalid_readings_count += 1
                    print(f"{invalid_readings_count} invalid readings detected.")
                    continue
                elif atmospheric_co2 == "" or atmospheric_co2 == "not_recorded" or atmospheric_co2 > 500 or atmospheric_co2 < 150: #Atmospheric Co2 has never reached under 150 ppm and never over 500ppm.
                    raise ValueError
                else:
                    atmospheric_co2_list.append(atmospheric_co2)
                    years_since_1958_list.append(years_since_1958)
            except ValueError: #Ensures a non-numerical current value doesn't cause the program to crash.
                atmospheric_co2_list.append(None)
                years_since_1958_list.append(years_since_1958)
                invalid_readings_count += 1
                print(f"{invalid_readings_count} invalid readings detected.")
                continue
    return years_since_1958_list, atmospheric_co2_list

years_since_1958, atmospheric_co2 = dataset_cleaner(name)
print(dataset_cleaner(name))


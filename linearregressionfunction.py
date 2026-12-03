def linear_regression():
  import numpy as np
  import matplotlib.pyplot as plt
  from sklearn.linear_model import LinearRegression
  import csv

  decimal_date=[]
  carbon_dioxide_ppm=[]
  
  with open("archive.csv","r",newline="") as file:
    reader=csv.reader(file)
    next(reader)

    for row in reader:
      decimal_date.append(float(row[2]))
      carbon_dioxide_ppm.append(float(row[3]))
      
    x=np.array(decimal_date)
    y=np.array(carbon_dioxide_ppm)
    x=x.reshape(-1,1)
    
    model=LinearRegression()
    model.fit(x,y)
    new_prediction=model.predict(([2030]))
    y_predict=model.predict(x)
    plt.scatter(x,y,label="data point")
    plt.plot(x,y_predict, color="pink",label="Linear regression")
    plt.title("linear regression")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.show()

  


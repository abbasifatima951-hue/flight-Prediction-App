import pandas as pd
import pickle
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

df = pd.read_excel("Data_Train.xlsx")
df.dropna(inplace=True)

df["Journey_Day"] = pd.to_datetime(df["Date_of_Journey"], format="%d/%m/%Y").dt.day
df["Journey_Month"] = pd.to_datetime(df["Date_of_Journey"], format="%d/%m/%Y").dt.month
df.drop(["Date_of_Journey"], axis=1, inplace=True)

df["Dep_Hour"] = pd.to_datetime(df["Dep_Time"]).dt.hour
df["Dep_Min"] = pd.to_datetime(df["Dep_Time"]).dt.minute
df.drop(["Dep_Time"], axis=1, inplace=True)

df["Arrival_Hour"] = pd.to_datetime(df["Arrival_Time"]).dt.hour
df["Arrival_Min"] = pd.to_datetime(df["Arrival_Time"]).dt.minute
df.drop(["Arrival_Time"], axis=1, inplace=True)

duration = list(df["Duration"])
for i in range(len(duration)):
    if len(duration[i].split()) != 2:
        if "h" in duration[i]:
            duration[i] = duration[i] + " 0m"
        else:
            duration[i] = "0h " + duration[i]

df["Duration_Hours"] = [int(d.split()[0][:-1]) for d in duration]
df["Duration_Mins"] = [int(d.split()[1][:-1]) for d in duration]
df.drop(["Duration", "Route", "Additional_Info"], axis=1, inplace=True)

df.replace({"non-stop": 0, "1 stop": 1, "2 stops": 2, "3 stops": 3, "4 stops": 4}, inplace=True)

Airline = pd.get_dummies(df["Airline"], drop_first=True)
Source = pd.get_dummies(df["Source"], drop_first=True)
Destination = pd.get_dummies(df["Destination"], drop_first=True)

df = pd.concat([df, Airline, Source, Destination], axis=1)
df.drop(["Airline", "Source", "Destination"], axis=1, inplace=True)

X = df.drop("Price", axis=1)
y = df["Price"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("Score:", model.score(X_test, y_test))
pickle.dump(model, open("flight_rf.pkl", "wb"))
print("Model saved!")

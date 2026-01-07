import pandas as pd
import pickle
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

# Load data
df = pd.read_csv("transactions.csv")

X = df.drop(columns=["Time"])

# Scale data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train Isolation Forest
model = IsolationForest(
    n_estimators=200,
    contamination=0.01,
    random_state=42
)
model.fit(X_scaled)

y_pred = model.predict(X_scaled)
#print(y_pred)

scores =model.decision_function(X_scaled)

num_anomalies = (y_pred==-1).sum()
print("total_samples:",len(y_pred))

print("anomalies_detected:", num_anomalies)

print("anomaly percentage: ", (num_anomalies/len(y_pred))*100)




# Save model and scaler
pickle.dump(model, open("anomaly_model.pkl", "wb"))
pickle.dump(scaler, open("scaler.pkl", "wb"))

print("Model training completed & saved.")






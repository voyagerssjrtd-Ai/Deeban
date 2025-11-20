import json
import pandas as pd
import matplotlib.pyplot as plt

json_data = '{"January": 12000, "February": 15000, "March": 18000, "April": 14000}'
data = json.loads(json_data)

df = pd.DataFrame(list(data.items()), columns=["Month", "Sales"])

df.plot(kind="bar", x="Month", y="Sales", legend=False, figsize=(8,5))
plt.title("Monthly Sales Report")
plt.ylabel("Sales")
plt.show()

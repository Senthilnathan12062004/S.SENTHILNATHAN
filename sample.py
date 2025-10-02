import pandas as mp
import matplotlib.pyplot as senthil
sps = mp.read_csv('gender_submission.csv')
print(sps)
Total_Pass = sps["Survived"].value_counts()
total = len(sps)
non_survivors = Total_Pass[0]  # Assuming 0 = non-survivors
survivors = Total_Pass[1]
print(f"Total survivors:{survivors}")
print(f"Total Non survivors:{non_survivors}")
per = (survivors / total) * 100
print(f"Percentage of Survivors is: {per:.2f}%")
per = (non_survivors / total) * 100
print(f"Percentage of Non-Survivors is: {per:.2f}%")
Total_Pass.plot(kind='bar', color=["yellow", "pink"])
senthil.xlabel("Status (0 = Non Survived, 1 = survived)")
senthil.ylabel("Number of People")
senthil.title("Survived vs Non Survived")
senthil.xticks(rotation=0)
senthil.show()

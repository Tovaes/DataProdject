import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("/Users/tovasamansky/Desktop/Coding/Data lab/stress.csv")

print("Here is what the dataset looks like:")
print(df.head())
df.columns = [
    "Sleep", "Headaches Per Week", "Academic Performance", "Studyload", "Extracurriculars Per Week", "Stress" ]



stress_by_sleep = df.groupby("Sleep")["Stress"]. mean()


plt.figure(figsize=(8, 5))
plt.plot(stress_by_sleep.index, stress_by_sleep.values, marker="o")

plt.title("Average Stress in regards to sleep")
plt.xlabel("Sleep on a sclae of 1–5")
plt.ylabel("Average Stress per the level of sleep")

plt.grid(True)
plt.tight_layout()
plt.savefig("sleep_line_plot.png")
plt.show()



averages = df.mean()

plt.figure(figsize=(8, 5))
plt.bar(averages.index, averages.values)



plt.title("Average Student Survey Ratings")
plt.xlabel("Category")
plt.ylabel("Average Score of sleep on a sclae of 1–5")

plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("sleep_bar_plot.png")
plt.show()

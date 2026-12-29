import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_results.csv")

print("STUDENT PERFORMANCE ANALYSIS")
print(df)

print("\nDataset information:")
print(df.info())

print("\nStatistical summary:")
print(df.describe())

print("\nTOPPER:")
topper = df.loc[df["average"].idxmax()]
print(topper)

print("\nLOWEST SCORER:")
lowest = df.loc[df["average"].idxmin()]
print(lowest)

print("\nSUBJECT-WISE AVERAGE:")

subject_averages = df[["maths", "science", "python"]].mean()

print(subject_averages)

print("\nBEST PERFORMING SUBJECT:")
print(subject_averages.idxmax())

print("\nLOWEST PERFORMING SUBJECT:")
print(subject_averages.idxmin())

import matplotlib.pyplot as plt

plt.bar(df["name"], df["average"])

for i, value in enumerate(df["average"]):
    plt.text(i, value + 1, round(value, 2), ha="center")

plt.title("student average performance")
plt.xlabel("student")
plt.ylabel("average marks")

plt.savefig("student_performance_chart.png")
plt.show()

subjects = ["maths", "science", "python"]

averages = df[["maths", "science", "python"]].mean()

plt.figure()

plt.bar(subjects, averages)

plt.title("subject-wise average performance")
plt.xlabel("subjects")
plt.ylabel("averages marks")

plt.show()

print("\nPROJECT SUMMARY")
print("----------------------")
print("total students:", len(df))
print("class average:", round(df["average"].mean(), 2))
print("topper:", topper["name"])
print("lowest scorer:", lowest["name"])
print("best subject:", subject_averages.idxmax())
print("weakest subject:", subject_averages.idxmin())

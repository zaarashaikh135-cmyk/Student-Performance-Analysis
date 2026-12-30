
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Read student data
df = pd.read_csv("student_scores.csv")

# Calculate total and average marks
subjects = ["Python", "Java", "SQL"]

df["Total"] = df[subjects].sum(axis=1)
df["Average"] = df[subjects].mean(axis=1)

# Display student results
print("STUDENT PERFORMANCE ANALYSIS")
print(df)

# Find the top performer
topper = df.loc[df["Total"].idxmax()]
print("\nTop Performer:", topper["Name"])

# Calculate subject averages
print("\nSubject-wise Average Marks:")
print(df[subjects].mean())

# Create a bar chart
df[subjects].mean().plot(kind="bar")
plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.tight_layout()
plt.savefig("subject_averages.png")
plt.show()

# Save analysed results
df.to_csv("student_analysis_results.csv", index=False)

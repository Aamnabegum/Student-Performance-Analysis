'''import pandas as pd

df = pd.read_csv("data/students.csv")

print(df.head())'''


'''import pandas as pd

df = pd.read_csv("data/students.csv")

print("\nDATASET SHAPE")
print(df.shape)

print("\nCOLUMN NAMES")
print(df.columns)

print("\nDATA TYPES")
print(df.info())

print("\nSTATISTICS")
print(df.describe())'''

'''import pandas as pd

df = pd.read_csv("data/students.csv")

# Total Score
df["total_score"] = (
    df["math score"]
    + df["reading score"]
    + df["writing score"]
)

# Percentage
df["percentage"] = (df["total_score"] / 300) * 100

print(df.head())

print("\nAverage Percentage")
print(df["percentage"].mean())

print("\nHighest Percentage")
print(df["percentage"].max())

print("\nLowest Percentage")
print(df["percentage"].min())'''

'''import pandas as pd

df = pd.read_csv("data/students.csv")

# Total Score
df["total_score"] = (
    df["math score"]
    + df["reading score"]
    + df["writing score"]
)

# Percentage
df["percentage"] = (df["total_score"] / 300) * 100


# Grade Function
def get_grade(p):

    if p >= 90:
        return "A"

    elif p >= 80:
        return "B"

    elif p >= 70:
        return "C"

    elif p >= 60:
        return "D"

    else:
        return "F"


df["grade"] = df["percentage"].apply(get_grade)

print(df[["percentage", "grade"]].head())

print("\nGrade Distribution")
print(df["grade"].value_counts())


print("\nTop 10 Students")

top_students = df.sort_values(
    by="percentage",
    ascending=False
)

print(
    top_students[
        [
            "gender",
            "math score",
            "reading score",
            "writing score",
            "percentage"
        ]
    ].head(10)
)'''

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/students.csv")

# Total Score
df["total_score"] = (
    df["math score"]
    + df["reading score"]
    + df["writing score"]
)

# Percentage
df["percentage"] = (df["total_score"] / 300) * 100

# Grade Function
def get_grade(p):

    if p >= 90:
        return "A"
    elif p >= 80:
        return "B"
    elif p >= 70:
        return "C"
    elif p >= 60:
        return "D"
    else:
        return "F"

df["grade"] = df["percentage"].apply(get_grade)

# Grade Distribution Chart
grade_counts = df["grade"].value_counts()

plt.figure(figsize=(8,5))
grade_counts.plot(kind="bar")

plt.title("Grade Distribution")
plt.xlabel("Grade")
plt.ylabel("Number of Students")

plt.tight_layout()

plt.savefig("screenshots/grade_distribution.png")

plt.show()

subject_avg = df[
    [
        "math score",
        "reading score",
        "writing score"
    ]
].mean()

plt.figure(figsize=(8,5))
subject_avg.plot(kind="bar")

plt.title("Average Subject Scores")
plt.xlabel("Subjects")
plt.ylabel("Average Score")

plt.tight_layout()

plt.savefig("screenshots/subject_average.png")

plt.show()

print("\n===== INSIGHTS =====")

print("\nAverage Scores")
print(
    df[
        [
            "math score",
            "reading score",
            "writing score"
        ]
    ].mean()
)

print("\nHighest Percentage")
print(df["percentage"].max())

print("\nLowest Percentage")
print(df["percentage"].min())

print("\nGrade Distribution")
print(df["grade"].value_counts())



print("\nAverage Scores by Gender")

gender_analysis = df.groupby("gender")[
    [
        "math score",
        "reading score",
        "writing score"
    ]
].mean()

print(gender_analysis)



print("\nPreparation Course Impact")

prep_analysis = df.groupby(
    "test preparation course"
)[
    [
        "math score",
        "reading score",
        "writing score"
    ]
].mean()

print(prep_analysis)


df.to_csv(
    "dashboard/cleaned_students.csv",
    index=False
)

print("\nCleaned file exported successfully!")
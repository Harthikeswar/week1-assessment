#!/usr/bin/env python
# coding: utf-8

# ## TASK 3 - NumPy, Pandas and Matplotlib

# ##### Create the marks NumPy array (4 students x 3 subjects) of your choice; print shape, student averages (axis=1), subject averages (axis=0), add 5 grace marks by broadcasting and compute weighted scores with np.dot

# In[2]:


import numpy as np
marks = np.array([[78, 85, 90], [60, 70, 65], [92, 88, 95], [55, 62, 58]])
print("Shape:", marks.shape)
print("Student averages:", marks.mean(axis=1))
print("Subject averages:", marks.mean(axis=0))
grace = marks + 5
weights = np.array([0.5, 0.3, 0.2])
print("Weighted Scores:", np.dot(marks, weights)) 


# ##### Create  departments.csv and employees_dirty.csv

# ##### Load employees.csv with Pandas; use info(), describe(), loc, iloc and filtering
# 
# ##### Create departments.csv (department, head, budget) for Sales, HR, IT, Finance and one extra department with no employees; load the employees with 2 missing salaries and 1 duplicate row of your own, then clean them (median fill, drop_duplicates, correct types)

# In[4]:


import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd

data_dir = Path("../data")

df = pd.read_csv(data_dir / "employees.csv")
df.info(); print(df.describe())
print(df.loc[0, "name"], df.iloc[2, 1])
print(df[df["salary"] > 50000])


# In[8]:


data_dir.mkdir(parents=True, exist_ok=True)
dirty = pd.read_csv(data_dir / "employees_dirty.csv")
dirty = dirty.drop_duplicates()
dirty["salary"] = dirty["salary"].fillna(dirty["salary"].median()).astype(int)
dirty["id"] = dirty["id"].astype(int)
dirty.info()
dirty.to_csv(data_dir / "employees_clean.csv", index=False)


# ##### Use groupby().agg() for headcount, average and maximum salary per department andpd.merge (inner, left, outer) with departments.csv; list the department with no employees

# In[10]:


summary = df.groupby("department").agg(
    headcount=("id", "count"),
    avg_salary=("salary", "mean"),
    max_salary=("salary", "max"),
)
print(summary)
print("Headcount:", " | ".join(f"{d} {n}" for d, n in summary["headcount"].items()))

depts = pd.read_csv(data_dir / "departments.csv")
inner = pd.merge(df, depts, on="department", how="inner")
left  = pd.merge(df, depts, on="department", how="left")
outer = pd.merge(df, depts, on="department", how="outer")
print(outer)
print("No employees:", outer[outer["id"].isna()]["department"].tolist())


# ##### Create 4 charts (bar, histogram, scatter, line) with title, axis labels and legend; save as PNG and add one sentence of insight for each

# In[13]:


import textwrap
import matplotlib.pyplot as plt

pics_dir = Path("../reports")
pics_dir.mkdir(parents=True, exist_ok=True)


def save_and_show_with_insight(fig, out_path, insight, wrap_width=72):
    wrapped = textwrap.fill(f"Insight: {insight}", width=wrap_width)
    fig.subplots_adjust(bottom=0.24)
    fig.text(
        0.02,
        0.03,
        wrapped,
        fontsize=9,
        va="bottom",
        ha="left",
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#f4f4f4", edgecolor="#cccccc"),
    )
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.show()
    plt.close(fig)


# 1 Bar
fig, ax = plt.subplots()
summary["avg_salary"].plot.bar(ax=ax, label="Avg salary")
ax.set_title("Average Salary by Department")
ax.set_xlabel("Department")
ax.set_ylabel("Salary")
ax.legend()
save_and_show_with_insight(
    fig,
    pics_dir / "bar.png",
    "IT and Finance have the highest average salaries, while Sales is lowest.",
)

# 2 Histogram
fig, ax = plt.subplots()
ax.hist(df["salary"], bins=5, label="Employees")
ax.set_title("Salary Distribution")
ax.set_xlabel("Salary")
ax.set_ylabel("Count")
ax.legend()
save_and_show_with_insight(
    fig,
    pics_dir / "hist.png",
    "Most employees earn between 45k and 75k, with a few outliers at the top.",
)

# 3 Scatter
fig, ax = plt.subplots()
ax.scatter(df["id"], df["salary"], label="Employee")
ax.set_title("Salary by Employee ID")
ax.set_xlabel("ID")
ax.set_ylabel("Salary")
ax.legend()
save_and_show_with_insight(
    fig,
    pics_dir / "scatter.png",
    "Salary has no clear relationship with employee ID.",
)

# 4 Line
fig, ax = plt.subplots()
s = df.sort_values("salary")
ax.plot(range(len(s)), s["salary"], marker="o", label="Sorted salary")
ax.set_title("Salaries in Ascending Order")
ax.set_xlabel("Rank")
ax.set_ylabel("Salary")
ax.legend()
save_and_show_with_insight(
    fig,
    pics_dir / "line.png",
    "Pay rises steadily with a jump from 68k to 90k at the top end.",
)


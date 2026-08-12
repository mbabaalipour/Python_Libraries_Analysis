import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ========== Defining Data ==========
import numpy as np
np.random.seed(42)
n = 50
df = pd.DataFrame({
    "name": [f"Student_{i}" for i in range(n)],
    "group": np.random.choice(["A", "B"], size=n),
    "score": np.random.normal(15, 3, n).clip(0, 20),
    "age": np.random.randint(18, 30, n)
})

# ========== 1. Bar Plot ==========
plt.figure(figsize=(6, 4))
sns.barplot(data=df, x="group", y="score", estimator="mean", color="skyblue")
plt.title("Average Score by Group", fontweight="bold")
plt.xlabel("Group")
plt.ylabel("Average Score")
plt.tight_layout()
plt.savefig("barplot.png")
plt.show()

# ========== 2. Box Plot ==========
plt.figure(figsize=(6, 4))
sns.boxplot(data=df, x="group", y="score", color="green")
plt.title("Score Distribution by Group", fontweight="bold")
plt.xlabel("Group")
plt.ylabel("Score")
plt.tight_layout()
plt.savefig("boxplot.png")
plt.show()

# ========== 3. Histogram Plot ==========
plt.figure(figsize=(6, 4))
sns.histplot(data=df, x="score", bins=10, kde=True, color="purple")
plt.title("Overall Distribution of Scores", fontweight="bold")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("histogram.png")
plt.show()

# ========== 4. Scatter Plot ==========
plt.figure(figsize=(6, 4))
sns.scatterplot(data=df, x="age", y="score", hue="group", style="group", s=100)
plt.title("Score Based on Age and Group", fontweight="bold")
plt.xlabel("Age")
plt.ylabel("Score")
plt.legend(title="Group")
plt.tight_layout()
plt.savefig("scatter.png")
plt.show()
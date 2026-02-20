# Import libraries
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from scipy.stats import gaussian_kde

# Set seaborn style
sns.set(style="whitegrid")

tips = sns.load_dataset("tips")

print(tips.head())

sns.displot(data=tips, x="tip", kde=True)
plt.title("Distribution of Tips")
plt.show()

sns.jointplot(data=tips, x="tip", y="total_bill")
plt.show()

sns.jointplot(data=tips, x="tip", y="total_bill", kind="reg")
plt.show()

sns.jointplot(data=tips, x="tip", y="total_bill", kind="hist")
plt.show()

sns.pairplot(tips,kind="reg")
plt.show()

sns.pairplot(tips,hue="time")
plt.show()

sns.heatmap(tips.corr(numeric_only=True),annot=True)
plt.show()

sns.boxplot(tips.total_bill)
sns.boxplot(tips.tip)
plt.show()

sns.countplot(x=tips.day)
sns.countplot(x=tips.sex)
plt.show()

tips.sex.value_counts().plot(kind="pie",autopct='%1.1f%%')
tips.sex.value_counts().plot(kind="pie")
plt.show()

sns.countplot(data=tips[tips.time=="Dinner"],x="day")
sns.countplot(data=tips[tips.time=="Lunch"],x="day")
plt.show()

fg=sns.FacetGrid(tips,row="smoker",col="time")
fg.map(sns.histplot,"total_bill")
plt.show()

plt.scatter(tips["tip"],tips["total_bill"])
plt.show()


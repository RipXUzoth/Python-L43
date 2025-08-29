import seaborn as sns, pandas as pd
sns.set(color_codes=True)
weather = pd.read_csv("c:\Users\devdd\Downloads\Weather Dataset - Trial Activity DataSet.csv.csv")
weather.head()
weather.info()
sns.barplot(weather['humidity'], weather['temperature'])
sns.displot(weather['humidity'])
sns.distplot(weather['humidity'], kde=False, rug=True);

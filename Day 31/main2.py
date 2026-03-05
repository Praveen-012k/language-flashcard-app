import pandas
import random


data = pandas.read_csv("./data/french_words.csv")
data_dict = data.to_dict(orient="records")

to = random.choice(data_dict)

print(data_dict.remove({'French': 'vont', 'English': 'will'}))
print(to)

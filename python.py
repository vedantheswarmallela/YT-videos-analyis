import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns
data=pd.read_csv("youtube.csv")
topviewed=data.sort_values(by="views",ascending=False).head(20) #used sort to minimize the viewed videos
print(topviewed[["title","views"]]) #top 20 most viewed videos
channelviews=data.groupby("channel_title")["views"].sum().sort_values(ascending=False).head(20)
print(channelviews) #top 20 channels with most views
countryviews=data.groupby("publish_country")["views"].sum().sort_values(ascending=False).head(20)
print(countryviews) #top 20 countries with most views
totallikes=data.sort_values(by="likes",ascending=False).head(5)
print(totallikes[["title","likes"]]) #top 5 most likes video
engagment=data["likes"]+data["comment_count"]/data["views"]
print(engagment)
#bargraph
plt.figure(figsize=(12,6))
sns.barplot(x="views", y="title", data=topviewed)
plt.title("Top 10 Most Viewed Videos")
plt.xlabel("Views")
plt.ylabel("Video Title")
plt.tight_layout()
plt.show()
#pie chart
country_counts = data["publish_country"].value_counts().head(5)
plt.figure(figsize=(6,6))
plt.pie(country_counts, labels=country_counts.index, autopct="%1.1f%%")
plt.title("Top 5 Publishing Countries")
plt.show()
#histogram
plt.figure(figsize=(10,6))
plt.hist(data["views"], bins=30)
plt.title("Distribution of Video Views")
plt.xlabel("Views")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()
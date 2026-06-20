from bs4 import BeautifulSoup
import requests
import pandas as pd

url = 'https://allafrica.com/ethiopia/'
page = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
soup = BeautifulSoup(page.text, 'html.parser')



top_headlines = []

top = soup.find("div", id="topheadlines")
items = top.find("ul", class_="stories").find_all("li")

for item in items:
    a = item.find("a")
    if a:
        top_headlines.append(a.text.strip())

firstDivTitle = soup.find_all("span", class_="title")

title1 = []
for span in firstDivTitle:
    text = span.text.strip()
    title1.append(text)

#print(title1)
# Use "Ethiopia" as column name
col_name = title1[0]   # "Ethiopia"

all_divs = soup.find_all("div", class_="row no-gutter")
titles = []

for div in all_divs:
    text = div.text.split("\n")  

    for t in text:
        t = t.strip()
        if t:
            titles.append(t)

max_len = max(len(titles), len(top_headlines))

titles += [None] * (max_len - len(titles))
top_headlines += [None] * (max_len - len(top_headlines))

df = pd.DataFrame({
    col_name: titles,
    "Top Headlines": top_headlines
})

print(df)


df.to_csv(r"E:\webScriping\ethiopia_news.csv", index=False)
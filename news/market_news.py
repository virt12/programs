import requests
import json
import time
import csv
import pandas
 
start=250
 
with open('C:/Users/apskaita3/Desktop/number2.txt', "r") as f:

    start= f.readlines()
 
start=int(start[0])
 
start=start + 70


results = {"item": {}}

# Todo load json
for i in range(0,9801): #<----- Just change range here to increase number of requests
    param=1700645496967
    param=param+i
    URL = f"https://api.news.eu.nasdaq.com/news/query.action?displayLanguage=en&lt&lv&et&timeZone=Europe%2FTallinn&dateMask=yyyy-MM-dd%20HH%3Amm%3Ass%20Z&limit=26&countResults=false&showDelisted=false&start={i}&fromDate=1262304000000&releaseMarket=Main%20Market%2C%20Tallinn&releaseMarket=First%20North%20Estonia&releaseMarket=Main%20Market%2C%20Riga&releaseMarket=First%20North%20Latvia&releaseMarket=Main%20Market%2C%20Vilnius&releaseMarket=First%20North%20Lithuania&_queryId=listed&callback=jQuery37000653028806483289_1700645496940&_={param}"
    print(URL)
    resp = requests.get(URL)
    res = resp.text.replace("jQuery37000653028806483289_1700645496940(", "")
    res1 = res.replace(")", "")
    print(res)

    res_json = json.loads(res1)
    data = res_json
    #print(res)


    downloaded_entries = data["results"]["item"]
    new_entries = [d for d in downloaded_entries if d["disclosureId"] not in results["item"]]
    start=str(start)
        
    for entry in new_entries:
            #if entry["market"] == 'Main Market, Helsinki' and entry["published"]>="2021-10-20 06:30:00":
                headline = entry["headline"].strip()
                published = entry["published"]
                cnsCategory=entry['cnsCategory']
                
                market=entry["market"]
                #market="Main Market, Helsinki"
                results["item"][headline] = {"company": entry["company"], "messageUrl": entry["messageUrl"], "published": entry["published"], "category": entry["cnsCategory"], "headline": headline}
                print(entry['market'])
                print(cnsCategory)
                #time.sleep(5)
                print(f"Market: {market}/nDate: {published}/n")
                #print( results["item"][headline] )
                #print(results)
                #print(json.dumps({"item": list(results["item"].values())}, indent = 4))
            
with open("C:/Users/apskaita3/Finansų analizės ir valdymo sprendimai, UAB/Rokas Toomsalu - Power BI analitika/Integracijos/1_Public comapnies analytics/Databasesets/Others/market_news.json", "w") as outfile:    
    json_object = json.dumps({"item": list(results["item"].values())}, indent = 4)
    outfile.write(json_object)


#print(resp.content)
#with open('C:/Users/apskaita3/Desktop/topnewsfeed.xml', 'wb') as f: 
#    f.write(resp.content) 

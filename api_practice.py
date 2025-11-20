import json

import requests

url = requests.get("https://api.coingecko.com/api/v3/coins/bitcoin")

response = url.json()
print(response)
print(response.keys())

print("Bitcoin Price INR: ",response["market_data"])
print("Bitcoin Price usd: ",response["market_data"]["current_price"]["usd"])
print("Bitcoin Price pkr: ",response["market_data"]["current_price"]["pkr"])

print("Bitcoin Data: ",response["market_data"]["current_price"])

bitcoinkeys = response["market_data"]["current_price"]
print("keys:",bitcoinkeys.keys())
print("values:",bitcoinkeys.values())

allkeys = bitcoinkeys.keys()
allvalues = bitcoinkeys.values()

print(type(allkeys))
print(type(allvalues))

for i in allkeys:
    print(i)
for j in allvalues:
    print(j)

for i,j in zip(allkeys,allvalues):
    print(i,":",j)

list1 = [10,20,30]
list2 = [11,22,33]

for i in list1:
    print(i)

for i in list2:
    print(i)

for i,j in zip(list1,list2):
    print(i,j)
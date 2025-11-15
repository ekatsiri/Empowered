import requests
import json
from datetime import date, datetime, timedelta
now = datetime.now()
#print(now)
now = now.strftime('%Y-%m-%d %H:%M:%S') #e.g. 2016-04-18T06:12:25.877Z
print(now)
### post queries ###
endpoint = f"https://dev.api.emp.healthier-app.com/graphql"
headers = {f"devicekey": f"TGNBjGRQzyajd3eP7VLuOsGQJjNtZCTQ"}
query = """query DeviceOwner { DeviceOwner {  id } } """
operationName = "DeviceOwner"
query2 =  """mutation CreateEnvironmental($type: EnvironmentalType!, $value: Float!, $time: DateTime!) {  createEnvironmental(type: $type, value: $value, time: $time) { id }}"""
operationName2 = "CreateEnvironmental"
### requests ###
r = requests.post(endpoint, json={"query": query, "operationName": operationName, "variables":{}}, headers=headers)
r2=requests.post(endpoint, json={"query": query2, "operationName": operationName2, "variables":{ "type": "Humidity",  "value": 25,  "time": now}}, headers=headers)
r3=requests.post(endpoint, json={"query": query2, "operationName": operationName2, "variables":{ "type": "QualityIndex",  "value": 8,  "time": now}}, headers=headers)
#print(r.status_code)
if r.status_code == 200:
    #print(json.dumps(r.json(), indent=2))
    print(r.json());
else:
   raise Exception(f"Query  DeviceOwner failed to run with a {r.status_code}.")
#print(r2.status_code)
if r2.status_code == 200:
    #print(json.dumps(r.json(), indent=2))
    print(r2.json());
else:
   raise Exception(f"Query  CreateEnvironmentalHumidity  failed to run with a {r2.status_code}.")
if r3.status_code == 200:
    #print(json.dumps(r.json(), indent=2))
    print(r3.json());
else:
   raise Exception(f"Query  CreateEnvironmental QualityIndex  failed to run with a {r3.status_code}.")


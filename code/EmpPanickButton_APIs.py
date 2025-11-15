# from sqlite3 import Row
from asyncore import read
from email import header
from email.headerregistry import ContentTypeHeader
from urllib import response
from pydoc import resolve
from httplib2 import Response
#from openpyxl import Workbook
import requests
#from openpyxl import load_workbook
import datetime
from datetime import date, datetime, timedelta
import schedule
import time
import csv
import fileinput
import paramiko
#from datetime import datetime
from datetime import timedelta
from datetime import date
import json


#converts string to correct dateTime
def converter(dateTime):
    wholeDate=dateTime.replace('-','/').replace('T',' ').split('.')[0]
    dateOne=wholeDate.split(' ')[0]
    timeOne=wholeDate.split(' ')[1][:8]
    dm =datetime.datetime.strptime(dateOne,'%Y/%m/%d').strftime('%d/%m/%y')
    tm=datetime.datetime.strptime(timeOne,'%H:%M:%S').strftime('%H:%M:%S')
    completeDate = dateOne+' '+timeOne
    completeDate=datetime.datetime.strptime(completeDate,'%Y/%m/%d %H:%M:%S')
    return(completeDate+ timedelta(hours=3))

#prints the remaining size to be uploaded 
def printTotals(transferred, toBeTransferred):
    print ("Transferred: {0}\tOut of: {1}".format(transferred, toBeTransferred))




#function that makes the connection to influx database, 
#saves the data to a csv file
#uploads files via FTP
def job():
    print("Starting...")
    ### get requests ###
    url='https://162.55.172.244:8086/query?db=tail_emp_mk_1'
    values=[] 
    headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
    }
    params = {
    'db': 'db=tail_emp_mk_1',
    }
    #data = 'q=select "time","T(C)" , /RH/ from PM_hist' 
    #data ='q=select "time","T(C)",/RH/,"PM2.5(ug/m3)", "PM10(ug/m3)", "PM1(ug/m3)" from PM_histo WHERE time >= \'2022-09-01T00:00:00Z\' and time <= \'2022-10-01T00:00:00Z\' order by time desc'
    #data ='q=select "time",/RH/,"CO_OP1", "CO2" from PM_histo WHERE time >= \'2022-11-01T00:00:00Z\' and time <= \'2022-12-01T00:00:00Z\' order by time desc'
    #data ='q=select "mean" from "15min_mean_%RH" WHERE time > now() - 30m order by time desc' 
    #data2 ='q=select "mean" from "15min_mean_co2" WHERE time > now() - 30m order by time desc' 
    data ='q=select "value" from "Scan" WHERE time > now() - 45s order by time desc' 

    #where  time > now() - 180d order by time desc'  # This is the correct query to retrieve data from the DB
    #startTimeDB=time.time()
    #print(startTimeDB)
    now = datetime.now()
    now = now.strftime('%Y-%m-%d %H:%M:%S') #e.g. 2016-04-18T06:12:25.877Z
    print(now)
    # WHERE time >= \'2022-02-28T00:50:00Z\' and time <= \'2022-05-14T06:08:00Z\'
    # "time","T(C)"
    print("Connecting to the Database...")
    response = requests.get(url=url, params=data, headers=headers,verify=False)
    res=response.json()
    #print("length = ", len(res)+len (res['results'][0]))
    reslen=len(res)+len (res['results'][0])
    print("length = ", reslen)
    flag = False
    #print("response = ", res)
    if reslen != 2:
      for columns in res['results'][0]['series'][0]['values']:
        while (flag == False):
         #row = str(converter(columns[0]))+","+str(columns[1])+","+str(columns[2])+","+str(columns[3])+","+str(columns[4])+","+str(columns[5])
         #row = str(converter(columns[0]))+","+str(columns[1])+","+str(columns[2])+","+str(columns[3])
         #row = str(converter(columns[0]))
         row = columns[1]
         #for columns in row['results'][0]['series'][0]['values']:
         c1=row[148]
         c2=row[149]
         c=c1+c2
         #c=str(converter(c1))
         print("****", c)
         print("*row*",row) 
         flag = True
         #writer.writerow([row])
     #f.close()
    ### post requests ###
    #endpoint = f"https://dev.api.emp.healthier-app.com/graphql"
    #headers = {f"devicekey": f"TGNBjGRQzyajd3eP7VLuOsGQJjNtZCTQ"}
    #query2 =  """mutation CreateEnvironmental($type: EnvironmentalType!, $value: Float!, $time: DateTime!) {  createEnvironmental(type: $type, value: $value, time: $time) { id }}"""
    #operationName2 = "CreateEnvironmental"
    #r2=requests.post(endpoint, json={"query": query2, "operationName": operationName2, "variables":{ "type": "Humidity",  "value": row,  "time": now}}, headers=headers)
    #if r2.status_code == 200:
       #print(json.dumps(r.json(), indent=2))
    #   print(r2.json());
    #else:
    #   raise Exception(f"Query  CreateEnvironmentalHumidity  failed to run with a {r2.status_code}.")
   



#Main function 
if __name__ == "__main__":

    #runs the Job for the first time
    job()
    #schedules the  job to run every 1 day
    schedule.every(0.5).minutes.do(job)
    #Enters Infinite loop
    while True:
        try:
            print("Waiting...")
            schedule.run_pending()
            time.sleep(1)
            jobRun=jobRun+1
        except:
            pass
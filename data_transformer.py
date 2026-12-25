import pandas as pd
import itertools
from datetime import datetime
import os
from google.oauth2.credentials import Credentials
import pandas_gbq 
from pandas_gbq import read_gbq
import retentioneering
import data_transformer as dt
import json
from retentioneering.eventstream import Eventstream


#This file downloads the data from big query

def dtransformer(datasetid,projectid,sqlquery):
    DATASET_ID = datasetid
    project_id = projectid
    print('Env setup ')
    print(sqlquery)
    try:
        query = sqlquery
    except:
        print("There is some error in the query")
    # Execute a query and store the results in a DataFrame
    #df=pd.DataFrame()
    df = pandas_gbq.read_gbq(query, project_id=project_id)
    df.rename(columns = {'AppsFlyer_ID':'user_id', 'Event_Name':'event',
                              'Event_Time':'timestamp'}, inplace = True)
    
    type(df)
    #stream1 = Eventstream(df)
    #stream1.to_dataframe()
    return df
    #df.to_csv('out.csv')
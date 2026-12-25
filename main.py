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


os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = 'gcp.json'
print("this line")
# Specify the path to your JSON file
json_file_path = 'bigquery_cred.json'

# Open the file and load the JSON data
with open(json_file_path, 'r') as file:
    data = json.load(file)


print("this ")
dataset_ids = data["DATASET_ID"]
project_ids = data["project_id"]
#print("DATASET_ID:", dataset_id)
#print("project_id:", project_id)

query = """SELECT AppsFlyer_ID,Event_Time,Event_Name FROM `AppsflyerDB.in-app-event-no-test` where Date(Event_Time) BETWEEN '2023-08-10' AND '2023-08-10'"""

asd=dt.dtransformer(dataset_ids,project_ids,query)
print(asd)
from retentioneering.eventstream import Eventstream
stream1 = Eventstream(asd)
stream1.to_dataframe()


stream1.add_start_end_events().transition_graph(targets={"source":"path_start",
                                                         "negative":["path_end","something_wrong_screen_visited"]});
#dt.dtransformer()
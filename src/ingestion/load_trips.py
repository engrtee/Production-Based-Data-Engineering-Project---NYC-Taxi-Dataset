# Step 1 - Connect to the NYC taxi site
# Step 2 - Download the data into a dataframe and count the number of rows in the data frame. Log the result in the data frame
# Step 3 - run the sql database connection and if the table exists, skip, but if not exists, create the table and the schema
# Step 4: - Load the data directly into the database
# Step 5 - Count the number of rows in the database and log  the result in the metadata table
# Step 6 - Later put the number of rows in a metadata table. 
# Step 7 - Add a timestamp to the metadata table to know when the data was ingested.
# Step 8 - Print a message that shows that the data was ingested successfully. this should be logged on the metadata table alongside the timestamp
# Step 9 - Add error handling to catch any possible errors. 
# Step 10: So my metadata should have the ffg, id, timestamp of ingestion, number of rows in dataframe, number of rows in database , check(this should leave error if number of rows in dataframe is not equal to database but if equal to, no), and a message column to log the success or failure of the ingestion process.



import pandas as pd
import urllib.request
import ssl

try:

    df_nyctaxi = pd.read_parquet("https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2025-01.parquet")
    print(df_nyctaxi.count())     
except:
    print("An error occurred while downloading the data")


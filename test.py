#mongo db is a nosql database 
#python -m pip install "pymongo[srv]"
#mongodb+srv://ram:RAm@a171!$A00@cluster0.zpmlbi6.mongodb.net/?appName=Cluster0

#to create a virtual environemnt in python use below command
#python -m venv myenv
#to activate the virtual environment which we created
#go inside the environment folder , inside scripts folder will have actvate script
#.\myenv\scripts\activate
# the use the virtual environemnet is whatever libraries we require it is going to download or installed inside the folder

#whenever we are creating a project we need to create a one single environment it is a standard practice
#if we dont create a virtual environment then will going to load all the bunch of libraries in local which causes burden
#so if we create it virtually it is going to store the bunch of libraries

#to install all the librariries in one go is to create a requirements.txt file add required libary names in it and later
#install it with below command pip install -r .\requirements.txt


#to store apikeys i.e secret information which dont wnat to be exposed store that in .env file
#for that first create .env file

#if we want to push our codebase to git then makesure dont push .env file because it will expose the security details

#to read the env details i.e url details for that import ==> from dotenv import load_dotenv

#to establish the connection use AsyncIOMotorClient()
# after establishing connection get access to db and collection as of below code

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()

username = quote_plus(os.getenv("MONGO_USERNAME"))
password = quote_plus(os.getenv("MONGO_PASSWORD"))
cluster = os.getenv("MONGO_CLUSTER")  # e.g., "cluster0.xxxxx.mongodb.net"
database = os.getenv("MONGO_DB")      # e.g., "euron"

MONGO_URI = f"mongodb+srv://{username}:{password}@{cluster}/{database}?retryWrites=true&w=majority"

client = AsyncIOMotorClient(MONGO_URI)
db = client[database]
euron_collection = db["euron_coll"]

app = FastAPI()

class EuronData(BaseModel):
    name: str
    phone: int
    city: str
    course: str

@app.post("/euron/insert")
async def euron_data_insert_helper(data: EuronData):
    result = await euron_collection.insert_one(data.model_dump())
    return {"inserted_id": str(result.inserted_id)}

#async is nothing but a non-blocking function , if a function need to be executed it wont block other process like waiting in a queue
#for to perform database operation and get the response

#whenever we are craeting a high traffic api i.e accessed by multiple people at a same time then we are going to use async

#motor is nothing but a driver officialy created by mongodb it is a better  driver than pymongo

#in mongodb we can able to see some object id is created
#so when directly calling the method without any help of any helper function then due to that id it is getting failure
#so in helper function what we are doing is just fetching that id and deleting later passing the remaining data from the record
#so for this purpose we are using the helper function

def euron_helper(doc):
    doc["id"] = str(doc["_id"])
    del doc["_id"]
    return doc

@app.get("/euron/getdata")
async def get_euron_data():
    items = []
    cursor = euron_collection.find({}) #{} means to find any parameters not specifically a single parameter
    async for document in cursor:
        items.append(euron_helper(document))
    return items

#now will check how to deploy it in cloud platform i.e, to make it a realtime api
#for this first we need to push the code into repo i.e github
#later we are going to deploy it in cloud platform called render



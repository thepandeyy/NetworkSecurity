from pymongo.mongo_client import MongoClient
from urllib.parse import quote_plus

username = quote_plus("chgdssd237_db_user")
password = quote_plus("Admin@123")   # <-- @ encoded here

uri = f"mongodb+srv://{username}:{password}@cluster0.t8yqhdl.mongodb.net/?appName=Cluster0"

client = MongoClient(uri)

try:
    client.admin.command("ping")
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)

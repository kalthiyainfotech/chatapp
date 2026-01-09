from motor.motor_asyncio import AsyncIOMotorClient


MONGO_URL = "mongodb+srv://dhruvin123:dhruvin123@cluster0.kylmhbk.mongodb.net/?appName=Cluster0"

client = AsyncIOMotorClient(MONGO_URL)

db = client.chat_app
messages_collection = db.messages

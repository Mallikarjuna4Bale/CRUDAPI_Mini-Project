from fastapi import Body, FastAPI
from bson import ObjectId
from bson.errors import InvalidId
from pymongo import MongoClient


app = FastAPI()

class MongoConnection:
    def __init__(self):
        self.client = None

    def connect(self):
        self.client = MongoClient("mongodb://localhost:27017")

    def close(self):
        if self.client:
            self.client.close()

mongo = MongoConnection()

class MongoCRUD:
    def __init__(self, db_name, collection):
        self.db = mongo.client[db_name]
        self.collection = self.db[collection]

    def find_one(self, query):
        return self.collection.find_one(query)
    
    def insert_one(self, data):
        return self.collection.insert_one(data)
    
    def update_one(self, query, update):
        return self.collection.update_one(query, {"$set": update})
    
    def delete_one(self, query):
        return self.collection.delete_one(query)

@app.get("/products/{customer_id}")
def read_product(customer_id: str):
   
    try:
         mongo.connect()
         demo = MongoCRUD("Arjun", "Products")
         found = demo.find_one({"_id": ObjectId(customer_id)})
         if found:
           found["_id"] = str(found["_id"]) 
           return found
         else:
            return {"message": "Product not found."}
    except Exception as e:
        return {"error": str(e)}
    finally:
        mongo.close()

@app.post("/product")
def add_product(product: dict = Body(...)):
    try:
        mongo.connect()
        demo = MongoCRUD("Arjun", "Products")
        print("Product data received:", product)
        result = demo.insert_one(product)
        return {"message": "Product added successfully", "id": str(result.inserted_id)}
    except Exception as e:
        return {"error": str(e)}
    finally:
        mongo.close()
            
@app.put("/products/{customer_id}")
def update_product(customer_id: str, product: dict = Body(...)):
    try:
        mongo.connect()

        try:
            obj_id = ObjectId(customer_id)
        except InvalidId:
            return {"error": "Invalid Customer ID format"}

        demo = MongoCRUD("Arjun", "Products")

        result = demo.update_one({"_id": obj_id}, product)

        if result.modified_count > 0:
            return {"message": "Product updated successfully"}
        else:
            return {"message": "Product not found or no changes made"}

    except Exception as e:
        return {"error": str(e)}

    finally:
        mongo.close()

@app.delete("/products/{customer_id}")
def delete_product(customer_id: str):
    try:
        mongo.connect()

        try:
            obj_id = ObjectId(customer_id)
        except InvalidId:
            return {"error": "Invalid Customer ID format"}

        demo = MongoCRUD("Arjun", "Products")

        result = demo.delete_one({"_id": obj_id})

        if result.deleted_count > 0:
            return {"message": "Product deleted successfully"}
        else:
            return {"message": "Product not found"}

    except Exception as e:
        return {"error": str(e)}

    finally:
        mongo.close()        

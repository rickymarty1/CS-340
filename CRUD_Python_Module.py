# CRUD operations for animal records

from pymongo import MongoClient 
from pymongo.errors import PyMongoError
from bson.errors import InvalidDocument

class AnimalShelter(object): 
    """Handle create read, update and delete requests for animal records.""" 

    def __init__(self, username, password,
                database="aac", collection="animals"):
        # The account is stored in admin, log in here.
        self.client = MongoClient(
            host="localhost",
            port=27017,
            username=username,
            password=password,
            authSource="admin",
            serverSelectionTimeoutMS=5000
        )
        
        self.database = self.client[database]
        self.collection = self.database[collection]
        
        # Check connection works.
        self.client.admin.command("ping")
        
    def create(self, data):
        """Add a record and return True if it worked."""
        if not isinstance(data, dict) or not data:
            return False
            
        try:
            # Copy the data so the original dictionary stays the same.
            result = self.collection.insert_one(data.copy())
            return result.acknowledged
        except (PyMongoError, InvalidDocument, TypeError, ValueError):
            return False
            
    def read(self, query):
        """Find records that match the search."""
        if not isinstance(query, dict):
            return []
                
        try:
            # Put the results from the find() into a list.
            return list(self.collection.find(query))
        except (PyMongoError, InvalidDocument, TypeError, ValueError):
            return []
                                  
    def update(self, query, changes):
        """Update matching records and return how many changes."""
        if not isinstance(query, dict) or not query:
            return 0
        if not isinstance(changes, dict) or not changes:
            return 0
        
        try:
            result = self.collection.update_many(query, changes)
            return result.modified_count
        except (PyMongoError, InvalidDocument, TypeError, ValueError):
            return 0
        
    def delete(self, query):
        """Delete matching records and return how many were removed."""
        if not isinstance(query, dict) or not query:
            return 0
        
        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except (PyMongoError, InvalidDocument, TypeError, ValueError):
            return 0
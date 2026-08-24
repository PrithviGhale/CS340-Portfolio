"""MongoDB CRUD module for the Austin Animal Center animals collection."""

from pymongo import MongoClient
from pymongo.errors import PyMongoError


class AnimalShelter:
    """Provide create, read, update, and delete operations for the AAC collection."""

    def __init__(self, username, password):
        """Connect to the AAC MongoDB database and animals collection."""

        host = "localhost"
        port = 27017
        database_name = "aac"
        collection_name = "animals"

        self.client = MongoClient(
            host=host,
            port=port,
            username=username,
            password=password,
            authSource="admin",
        )

        self.database = self.client[database_name]
        self.collection = self.database[collection_name]

    def create(self, data):
        """Insert one document and return True when successful."""

        if not isinstance(data, dict) or not data:
            return False

        try:
            result = self.collection.insert_one(data)
            return result.acknowledged
        except PyMongoError as error:
            print(f"Create operation failed: {error}")
            return False

    def read(self, query):
        """Return matching documents as a list."""

        if not isinstance(query, dict):
            return []

        try:
            cursor = self.collection.find(query)
            return list(cursor)
        except PyMongoError as error:
            print(f"Read operation failed: {error}")
            return []

    def update(self, query, update_data):
        """Update matching documents and return the number modified."""

        if not isinstance(query, dict) or not query:
            return 0

        if not isinstance(update_data, dict) or not update_data:
            return 0

        try:
            result = self.collection.update_many(
                query,
                {"$set": update_data},
            )
            return result.modified_count
        except PyMongoError as error:
            print(f"Update operation failed: {error}")
            return 0
        
    def delete(self, query):
        """Delete matching documents and return the number removed."""

        if not isinstance(query, dict) or not query:
            return 0

        try:
            result = self.collection.delete_many(query)
            return result.deleted_count
        except PyMongoError as error:
            print(f"Delete operation failed: {error}")
            return 0
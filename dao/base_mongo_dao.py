from typing import Dict, List, Type
import bson
from abc import abstractmethod
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorCollection
from core.exceptions import DocumentNotFound
from connection_manager.mongo_connection_manager import MongoConnectionManager


class BaseMongoDao:

    def __init__(self, connection: MongoConnectionManager):
        self.connection_manager = connection
        self.default_collection = self.get_collection_name()
        self.default_model = self.get_default_model()

    async def get_collection_async(self):
        database = await self.connection_manager.get_database()
        return database[self.default_collection]

    @abstractmethod
    def get_collection_name(self) -> str:
        pass

    @abstractmethod
    def get_default_model(self) -> Type[BaseModel]:
        pass

    def from_bson(self, document: Dict) -> BaseModel:
        document['id'] = str(document.pop('_id'))
        return self.default_model(**document)

    async def get_document_by_id(self, id_key: str):
        database = await self.connection_manager.get_database()
        collection = database[self.default_collection]
        document = await collection.find_one({'_id': bson.ObjectId(id_key)})
        if document is None:
            raise DocumentNotFound
        return self.from_bson(document)

    async def find_documents(self, clause: Dict) -> List[BaseModel]:
        documents = self.collection.find(clause)

    async def delete_document(self, id_key: str) -> int:
        result = await self.collection.delete_many({'_id': bson.ObjectId(id_key)})
        return result

    async def update_document(self, id_key: str, model: BaseModel):
        pass

    async def create_document(self, model: BaseModel):
        pass

    async def get_count_documents(self, clause: Dict) -> int:
        result = await self.collection.find(clause).count()
        return result

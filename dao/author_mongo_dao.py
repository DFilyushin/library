from re import escape
from typing import Type, Iterable

from pydantic import BaseModel

from dto.author import Author
from dao.base_mongo_dao import BaseMongoDao
from dao.interfaces.author import AuthorDAO


class AuthorMongoDao(BaseMongoDao, AuthorDAO):

    def get_collection_name(self) -> str:
        return 'authors'

    def get_default_model(self) -> Type[BaseModel]:
        return Author

    def create(self, card: Author) -> Author:
        pass

    def update(self, card: Author) -> Author:
        pass

    async def get_all(self, limit: int, skip: int) -> Iterable[Author]:
        query = [
            {'$project': {"id": "$_id", "last_name": "$last_name", "first_name": "$first_name",
                          "middle_name": "$middle_name"}},
            {"$sort": {"last_name": 1, "first_name": 1}},
            {"$skip": skip},
            {"$limit": limit}
        ]
        collection = await self.get_collection_async()
        cursor = await collection.aggregate(query)
        documents = await cursor.to_list(length=limit)
        return [self.from_bson(document) for document in documents]

    async def get_by_id(self, author_id: str) -> Author:
        return await self.get_document_by_id(author_id)

    def get_by_last_name(self, last_name: str, limit: int, skipped: int) -> Iterable[Author]:
        pass

    def get_by_names(self, first_name: str, last_name: str, middle_name: str) -> Iterable[Author]:
        pass

    def get_by_start(self, start_text: str, limit: int, skip: int) -> Iterable[Author]:
        pass

    async def find_author(self, text: str, limit: int, skip: int) -> Iterable[Author]:
        query = [
            {
                "$project": {
                    "fullname": {
                        "$concat": [
                            {"$ifNull": ["$last_name", ""]},
                            " ",
                            {"$ifNull": ["$first_name", ""]},
                        ]
                    },
                    "last_name": 1,
                    "first_name": 1,
                    "middle_name": 1,
                }
            },
            {
                "$match": {"fullname": {"$regex": "^" + escape(text), "$options": "i"}}
            },
            {
                "$sort": {"last_name": 1, "first_name": 1, "_id": 1}
            },
            {
                "$skip": skip
            },
            {
                "$limit": limit
            },
        ]
        collection = await self.get_collection_async()
        cursor = await collection.aggregate(query)
        documents = await cursor.to_list(length=limit)
        return [self.from_bson(document) for document in documents]

    def get_count_authors(self):
        pass

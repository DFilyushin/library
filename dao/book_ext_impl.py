from dao.interfaces.book_ext import ExtBook
from dao.book_impl import MongoBookDAO


class MongoExtBookDAO(MongoBookDAO):

    def update_publication_info(self, filename: str, fields: dict) -> bool:
        result = self.collection.update_one({'filename': filename}, {'$set': fields})
        return result.matched_count > 0

    @classmethod
    def from_bson(cls, document) -> ExtBook:
        document['id'] = str(document['filename'])
        return ExtBook(**document)

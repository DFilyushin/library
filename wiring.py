import redis
from pymongo import MongoClient
from settings import get_legacy_settings
from dao.book_impl import MongoBookDAO
from dao.author_impl import MongoAuthorDAO
from dao.genre_impl import MongoGenreDAO
from dao.version_impl import MongoVersionDAO
from dao.language_impl import MongoLanguageDAO
from tools.book_store import BookStore
from dao.stat_impl import MongoStatDAO
from dao.user_impl import MongoUserDAO
from dao.group_impl import MongoGroupDAO
from api_cache import AppCache
from dao.session_impl import RedisSessionDAO
from dao.starred_book_impl import MongoStarredBook
from dao.book_ext_impl import MongoExtBookDAO


class Wiring(object):

    def __init__(self, env=None):
        self.settings = get_legacy_settings(env)

        self.cache_db = AppCache(
            self.settings.REDIS_HOST,
            self.settings.REDIS_PORT,
            self.settings.REDIS_CACHE_DB,
            self.settings.CACHE_DEFAULT_TIMEOUT)
        self.session_db = redis.StrictRedis(
            self.settings.REDIS_HOST,
            self.settings.REDIS_PORT,
            self.settings.REDIS_SESSION_DB
        )
        self.use_sessions = self.settings.USE_SESSIONS
        self.mongo_client = MongoClient(
            host=self.settings.MONGO_HOST,
            port=self.settings.MONGO_PORT)
        self.mongo_database = self.mongo_client[self.settings.MONGO_DATABASE]
        self.book_dao = MongoBookDAO(self.mongo_database)
        self.book_ext_dao = MongoExtBookDAO(self.mongo_database)
        self.author_dao = MongoAuthorDAO(self.mongo_database)
        self.genre_dao = MongoGenreDAO(self.mongo_database)
        self.library_dao = MongoVersionDAO(self.mongo_database)
        self.language_dao = MongoLanguageDAO(self.mongo_database)
        self.book_store = BookStore(self.settings.LIB_ARCHIVE, self.settings.TMP_DIR, self.settings.THUMBNAIL_SIZE)
        self.stat = MongoStatDAO(self.mongo_database)
        self.users = MongoUserDAO(self.mongo_database)
        self.sessions = RedisSessionDAO(self.session_db, self.settings.DEFAULT_SESSION_TTL)
        self.stars = MongoStarredBook(self.mongo_database)
        self.groups = MongoGroupDAO(self.mongo_database)

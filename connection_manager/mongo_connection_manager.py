from pymongo import AsyncMongoClient
from pymongo.asynchronous.database import AsyncDatabase

from connection_manager.interfaces.connection_manager_interface import ConnectionManagerInterface
from core.listener_mixins import StartupListenerMixin, ShutdownListenerMixin
from settings import MongoSettings


class MongoConnectionManager(ConnectionManagerInterface, StartupListenerMixin, ShutdownListenerMixin):

    def __init__(self, setting: MongoSettings) -> None:
        self.database_name = setting.mongo_db
        self._mongodb_uri = setting.mongodb_dsn
        self._connection: AsyncMongoClient | None = None

    async def get_connection_async(self) -> AsyncMongoClient:
        if self._connection is None:
            self._connection = AsyncMongoClient(self._mongodb_uri)
        return self._connection

    async def get_database(self) -> AsyncDatabase:
        connection = await self.get_connection_async()
        return connection[self.database_name]

    async def run_startup(self) -> None:
        self._connection = AsyncMongoClient(self._mongodb_uri)

    async def run_shutdown(self) -> None:
        if self._connection is not None:
            await self._connection.close()
            self._connection = None

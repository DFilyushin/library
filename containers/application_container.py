from injector import singleton, provider
from settings import Settings
from connection_manager.mongo_connection_manager import MongoConnectionManager


class ApplicationContainer:

    @singleton
    @provider
    def provide_settings(self) -> Settings:
        return Settings()

    @singleton
    @provider
    def provide_mongo_connection(self, settings: Settings) -> MongoConnectionManager:
        return MongoConnectionManager(settings)

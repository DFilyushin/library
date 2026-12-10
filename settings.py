import os
from importlib import import_module
from pathlib import Path
from typing import Set
from urllib.parse import quote_plus

from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

base_dir = Path(__file__).parent.absolute()


def get_legacy_settings(env=None):
    if env is None:
        env = os.environ.get('FLASK_ENV', 'dev')
    return import_module({
        'dev': 'dev_settings',
        'prod': 'prod_settings',
        'test': 'test_settings',
    }[env])


class MongoSettings(BaseSettings):
    model_config = SettingsConfigDict(env_file=base_dir / '.env', extra='ignore')

    mongo_host: str
    mongo_port: int
    mongo_db: str
    mongo_user: str = ''
    mongo_pass: str = ''

    @model_validator(mode='before')
    @classmethod
    def use_legacy_mongo_defaults(cls, values):
        legacy_fields = {
            'mongo_host': 'MONGO_HOST',
            'mongo_port': 'MONGO_PORT',
            'mongo_db': 'MONGO_DATABASE',
        }
        missing_fields = legacy_fields.keys() - values.keys()
        if missing_fields:
            legacy = get_legacy_settings()
            for field in missing_fields:
                values[field] = getattr(legacy, legacy_fields[field])
        return values

    @property
    def mongodb_dsn(self) -> str:
        host = self.mongo_host
        if ':' in host and not host.startswith('['):
            host = f'[{host}]'
        if self.mongo_user:
            user = quote_plus(self.mongo_user)
            password = quote_plus(self.mongo_pass)
            return f'mongodb://{user}:{password}@{host}:{self.mongo_port}'
        return f'mongodb://{host}:{self.mongo_port}'


class Settings(MongoSettings):
    title_application: str

    library_index: str
    library_zip: str
    library_coverage: str
    temp_dir: str

    redis_host: str
    redis_port: str
    redis_db: str

    use_sessions: bool

    cache_four_week: int

    result_limit: int
    result_skip: int

    book_format: Set[str]
    book_thumbnail_height: int
    book_thumbnail_weight: int

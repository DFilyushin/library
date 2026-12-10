from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.wsgi import WSGIMiddleware
from handlers.author_handler import router as author_router


def legacy_application(environ, start_response):
    from server import app

    return app(environ, start_response)


class Application(FastAPI):
    def __init__(self):
        super().__init__(title='Library API', lifespan=self.lifespan)
        self.state.author_connection = None
        self.add_middleware(
            CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*']
        )
        self.init_routes()

    def init_routes(self):
        self.include_router(author_router)
        self.mount('/', WSGIMiddleware(legacy_application))

    @asynccontextmanager
    async def lifespan(self, app: FastAPI):
        try:
            yield
        finally:
            connection = app.state.author_connection
            if connection is not None:
                await connection.run_shutdown()
                app.state.author_connection = None

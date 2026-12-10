from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.wsgi import WSGIMiddleware
from handlers.author_handler import router as author_router


def legacy_application(environ, start_response):
    from server import app

    return app(environ, start_response)


class Application(FastAPI):
    def __init__(self):
        super().__init__(title='Library API')
        self.state.author_connection = None
        self.add_event_handler('shutdown', self.close_author_connection)
        self.add_middleware(
            CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*']
        )
        self.init_routes()

    def init_routes(self):
        self.include_router(author_router)
        self.mount('/', WSGIMiddleware(legacy_application))

    async def close_author_connection(self):
        connection = self.state.author_connection
        if connection is not None:
            await connection.run_shutdown()
            self.state.author_connection = None

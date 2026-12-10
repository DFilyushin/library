from bson.errors import InvalidId
from fastapi import APIRouter, Depends, HTTPException, Query, Request

from connection_manager.mongo_connection_manager import MongoConnectionManager
from core.exceptions import DocumentNotFound
from dao.author_mongo_dao import AuthorMongoDao
from settings import MongoSettings

router = APIRouter(
    prefix="/api/v1/authors",
    tags=["authors"]
)


async def get_author_dao(request: Request) -> AuthorMongoDao:
    state = request.app.state
    if state.author_connection is None:
        state.author_connection = MongoConnectionManager(MongoSettings())
    return AuthorMongoDao(state.author_connection)


@router.get('/all', summary='Get all authors')
async def get_all_authors(
    limit: int = Query(100, ge=1),
    skip: int = Query(0, ge=0),
    author_dao: AuthorMongoDao = Depends(get_author_dao),
):
    return await author_dao.get_all(limit, skip)


@router.get('/{author_id}', summary='Get author by author ID')
async def get_author_by_id(author_id: str, author_dao: AuthorMongoDao = Depends(get_author_dao)):
    try:
        return await author_dao.get_by_id(author_id)
    except InvalidId as exc:
        raise HTTPException(status_code=400, detail='Invalid author ID') from exc
    except DocumentNotFound as exc:
        raise HTTPException(status_code=404, detail='Author not found') from exc


@router.get('/start_with/{start_text_fullname}', summary='Find authors by name prefix')
async def get_authors_startwith(
    start_text_fullname: str,
    limit: int = Query(100, ge=1),
    skip: int = Query(0, ge=0),
    author_dao: AuthorMongoDao = Depends(get_author_dao),
):
    return await author_dao.find_author(start_text_fullname, limit, skip)

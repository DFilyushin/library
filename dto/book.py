from typing import Any, Dict, List, Optional, Union

from pydantic import BaseModel, Field, StrictInt, StrictStr, validator


class Book(BaseModel):
    id: Optional[str] = None
    name: Optional[str] = ''
    # MongoDB stores author IDs and can replace them with author documents in a lookup.
    authors: List[Any] = Field(default_factory=list)
    series: Optional[str] = ''
    sernum: Optional[Union[StrictInt, StrictStr]] = ''
    filename: Optional[str] = ''
    deleted: Optional[Union[bool, str]] = None
    lang: Optional[str] = ''
    keywords: List[str] = Field(default_factory=list)
    added: Optional[str] = ''
    genres: List[Union[str, Dict]] = Field(default_factory=list)
    year: Optional[str] = ''
    isbn: Optional[str] = ''
    city: Optional[str] = ''
    pub_name: Optional[str] = ''
    publisher: Optional[str] = ''
    height: Optional[Union[StrictInt, StrictStr]] = ''
    width: Optional[Union[StrictInt, StrictStr]] = ''

    @validator('authors', 'keywords', 'genres', pre=True)
    def normalize_empty_list(cls, value):
        return [] if value is None or value == '' else value

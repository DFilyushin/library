from typing import Any, Dict, List, Optional, Union

from pydantic import BaseModel, Field, StrictInt, StrictStr, field_validator


class Book(BaseModel):
    id: Optional[str] = None
    name: Optional[str] = ''
    # MongoDB stores author IDs and can replace them with author documents in a lookup.
    authors: List[Any] = Field(default_factory=list)
    series: Optional[str] = ''
    sernum: Optional[Union[StrictInt, StrictStr]] = ''
    filename: Optional[str] = ''
    deleted: Optional[Union[bool, str]] = Field(default=None, union_mode='left_to_right')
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

    @field_validator('authors', 'keywords', 'genres', mode='before')
    @classmethod
    def normalize_empty_list(cls, value):
        return [] if value is None or value == '' else value

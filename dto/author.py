from typing import Optional
from pydantic import BaseModel


class Author(BaseModel):
    id: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    middle_name: Optional[str] = None

    @property
    def name(self):
        return '{} {} {}'.format(self.last_name, self.first_name, self.middle_name)

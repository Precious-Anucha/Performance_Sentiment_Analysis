from typing import List, Union

from pydantic import BaseModel


class SentimentRequest(BaseModel):
    comments: Union[List[str], str]
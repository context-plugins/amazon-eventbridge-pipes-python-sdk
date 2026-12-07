from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipe import Pipe, PipeDict


class ListPipesResponse(SdkBaseModel):
    pipes: Optional[list[Pipe]] = Field(default=UNSET, alias="Pipes")
    """The pipes returned by the call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments
    unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400
    InvalidToken error."""


class ListPipesResponseDict(TypedDict):
    pipes: NotRequired[list[PipeDict]]
    next_token: NotRequired[str]

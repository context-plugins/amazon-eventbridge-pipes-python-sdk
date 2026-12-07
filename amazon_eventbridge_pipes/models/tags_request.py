from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """The list of key-value pairs associated with the pipe."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]

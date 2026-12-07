from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Filter(SdkBaseModel):
    pattern: Optional[str] = Field(default=UNSET, alias="Pattern")
    """The event pattern."""


class FilterDict(TypedDict):
    pattern: NotRequired[str]

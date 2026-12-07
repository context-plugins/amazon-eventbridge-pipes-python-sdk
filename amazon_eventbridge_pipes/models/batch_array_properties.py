from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchArrayProperties(SdkBaseModel):
    size: Optional[int] = Field(default=UNSET, alias="Size")
    """The size of the array, if this is an array batch job."""


class BatchArrayPropertiesDict(TypedDict):
    size: NotRequired[int]

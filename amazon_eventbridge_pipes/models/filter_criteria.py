from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class FilterCriteria(SdkBaseModel):
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The event patterns."""


class FilterCriteriaDict(TypedDict):
    filters: NotRequired[list[FilterDict]]

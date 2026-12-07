from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ConflictException(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The ID of the resource that caused the exception."""

    resource_type: str = Field(alias="resourceType")
    """The type of resource that caused the exception."""


class ConflictExceptionDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str

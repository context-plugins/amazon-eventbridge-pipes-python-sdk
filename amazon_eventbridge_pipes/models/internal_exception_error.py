from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InternalExceptionError(SdkBaseModel):
    message: str
    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The number of seconds to wait before retrying the action that caused the exception."""


class InternalExceptionErrorDict(TypedDict):
    message: str
    retry_after_seconds: NotRequired[int]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchEnvironmentVariable(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the key-value pair. For environment variables, this is the name of the environment variable."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the key-value pair. For environment variables, this is the value of the environment variable."""


class BatchEnvironmentVariableDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]

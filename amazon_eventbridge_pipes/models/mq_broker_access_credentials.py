from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MqBrokerAccessCredentials(SdkBaseModel):
    """Exactly one member is set."""

    basic_auth: Optional[str] = Field(default=UNSET, alias="BasicAuth")
    """The ARN of the Secrets Manager secret."""


class MqBrokerAccessCredentialsDict(TypedDict):
    basic_auth: NotRequired[str]

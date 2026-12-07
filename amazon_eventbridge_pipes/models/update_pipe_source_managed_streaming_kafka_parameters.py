from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .msk_access_credentials import MskAccessCredentials, MskAccessCredentialsDict


class UpdatePipeSourceManagedStreamingKafkaParameters(SdkBaseModel):
    batch_size: Optional[int] = Field(default=UNSET, alias="BatchSize")
    """The maximum number of records to include in each batch."""

    credentials: Optional[MskAccessCredentials] = Field(default=UNSET, alias="Credentials")
    """Exactly one member is set."""

    maximum_batching_window_in_seconds: Optional[int] = Field(default=UNSET, alias="MaximumBatchingWindowInSeconds")
    """The maximum length of a time to wait for events."""


class UpdatePipeSourceManagedStreamingKafkaParametersDict(TypedDict):
    batch_size: NotRequired[int]
    credentials: NotRequired[MskAccessCredentialsDict]
    maximum_batching_window_in_seconds: NotRequired[int]

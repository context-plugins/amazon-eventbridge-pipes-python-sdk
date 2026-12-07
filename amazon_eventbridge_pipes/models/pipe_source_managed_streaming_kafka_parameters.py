from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .msk_access_credentials import MskAccessCredentials, MskAccessCredentialsDict


class PipeSourceManagedStreamingKafkaParameters(SdkBaseModel):
    topic_name: str = Field(alias="TopicName")
    """The name of the topic that the pipe will read from."""

    starting_position: Optional[str] = Field(default=UNSET, alias="StartingPosition")
    """The position in a stream from which to start reading."""

    batch_size: Optional[int] = Field(default=UNSET, alias="BatchSize")
    """The maximum number of records to include in each batch."""

    maximum_batching_window_in_seconds: Optional[int] = Field(default=UNSET, alias="MaximumBatchingWindowInSeconds")
    """The maximum length of a time to wait for events."""

    consumer_group_id: Optional[str] = Field(default=UNSET, alias="ConsumerGroupID")
    """The name of the destination queue to consume."""

    credentials: Optional[MskAccessCredentials] = Field(default=UNSET, alias="Credentials")
    """Exactly one member is set."""


class PipeSourceManagedStreamingKafkaParametersDict(TypedDict):
    topic_name: str
    starting_position: NotRequired[str]
    batch_size: NotRequired[int]
    maximum_batching_window_in_seconds: NotRequired[int]
    consumer_group_id: NotRequired[str]
    credentials: NotRequired[MskAccessCredentialsDict]

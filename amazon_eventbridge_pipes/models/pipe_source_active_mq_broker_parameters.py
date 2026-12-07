from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mq_broker_access_credentials import MqBrokerAccessCredentials, MqBrokerAccessCredentialsDict


class PipeSourceActiveMqBrokerParameters(SdkBaseModel):
    credentials: MqBrokerAccessCredentials = Field(alias="Credentials")
    """Exactly one member is set."""

    queue_name: str = Field(alias="QueueName")
    """The name of the destination queue to consume."""

    batch_size: Optional[int] = Field(default=UNSET, alias="BatchSize")
    """The maximum number of records to include in each batch."""

    maximum_batching_window_in_seconds: Optional[int] = Field(default=UNSET, alias="MaximumBatchingWindowInSeconds")
    """The maximum length of a time to wait for events."""


class PipeSourceActiveMqBrokerParametersDict(TypedDict):
    credentials: MqBrokerAccessCredentialsDict
    queue_name: str
    batch_size: NotRequired[int]
    maximum_batching_window_in_seconds: NotRequired[int]

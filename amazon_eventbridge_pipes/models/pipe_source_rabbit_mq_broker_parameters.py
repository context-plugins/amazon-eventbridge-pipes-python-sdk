from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mq_broker_access_credentials import MqBrokerAccessCredentials, MqBrokerAccessCredentialsDict


class PipeSourceRabbitMqBrokerParameters(SdkBaseModel):
    credentials: MqBrokerAccessCredentials = Field(alias="Credentials")
    """Exactly one member is set."""

    queue_name: str = Field(alias="QueueName")
    """The name of the destination queue to consume."""

    virtual_host: Optional[str] = Field(default=UNSET, alias="VirtualHost")
    """The name of the virtual host associated with the source broker."""

    batch_size: Optional[int] = Field(default=UNSET, alias="BatchSize")
    """The maximum number of records to include in each batch."""

    maximum_batching_window_in_seconds: Optional[int] = Field(default=UNSET, alias="MaximumBatchingWindowInSeconds")
    """The maximum length of a time to wait for events."""


class PipeSourceRabbitMqBrokerParametersDict(TypedDict):
    credentials: MqBrokerAccessCredentialsDict
    queue_name: str
    virtual_host: NotRequired[str]
    batch_size: NotRequired[int]
    maximum_batching_window_in_seconds: NotRequired[int]

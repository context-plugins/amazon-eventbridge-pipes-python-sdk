from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .self_managed_kafka_access_configuration_credentials import (
    SelfManagedKafkaAccessConfigurationCredentials,
    SelfManagedKafkaAccessConfigurationCredentialsDict,
)
from .self_managed_kafka_access_configuration_vpc import (
    SelfManagedKafkaAccessConfigurationVpc,
    SelfManagedKafkaAccessConfigurationVpcDict,
)


class PipeSourceSelfManagedKafkaParameters(SdkBaseModel):
    topic_name: str = Field(alias="TopicName")
    """The name of the topic that the pipe will read from."""

    starting_position: Optional[str] = Field(default=UNSET, alias="StartingPosition")
    """The position in a stream from which to start reading."""

    additional_bootstrap_servers: Optional[list[str]] = Field(default=UNSET, alias="AdditionalBootstrapServers")
    """An array of server URLs."""

    batch_size: Optional[int] = Field(default=UNSET, alias="BatchSize")
    """The maximum number of records to include in each batch."""

    maximum_batching_window_in_seconds: Optional[int] = Field(default=UNSET, alias="MaximumBatchingWindowInSeconds")
    """The maximum length of a time to wait for events."""

    consumer_group_id: Optional[str] = Field(default=UNSET, alias="ConsumerGroupID")
    """The name of the destination queue to consume."""

    credentials: Optional[SelfManagedKafkaAccessConfigurationCredentials] = Field(default=UNSET, alias="Credentials")
    """Exactly one member is set."""

    server_root_ca_certificate: Optional[str] = Field(default=UNSET, alias="ServerRootCaCertificate")
    """The ARN of the Secrets Manager secret used for certification."""

    vpc: Optional[SelfManagedKafkaAccessConfigurationVpc] = Field(default=UNSET, alias="Vpc")


class PipeSourceSelfManagedKafkaParametersDict(TypedDict):
    topic_name: str
    starting_position: NotRequired[str]
    additional_bootstrap_servers: NotRequired[list[str]]
    batch_size: NotRequired[int]
    maximum_batching_window_in_seconds: NotRequired[int]
    consumer_group_id: NotRequired[str]
    credentials: NotRequired[SelfManagedKafkaAccessConfigurationCredentialsDict]
    server_root_ca_certificate: NotRequired[str]
    vpc: NotRequired[SelfManagedKafkaAccessConfigurationVpcDict]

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


class UpdatePipeSourceSelfManagedKafkaParameters(SdkBaseModel):
    batch_size: Optional[int] = Field(default=UNSET, alias="BatchSize")
    """The maximum number of records to include in each batch."""

    maximum_batching_window_in_seconds: Optional[int] = Field(default=UNSET, alias="MaximumBatchingWindowInSeconds")
    """The maximum length of a time to wait for events."""

    credentials: Optional[SelfManagedKafkaAccessConfigurationCredentials] = Field(default=UNSET, alias="Credentials")
    """Exactly one member is set."""

    server_root_ca_certificate: Optional[str] = Field(default=UNSET, alias="ServerRootCaCertificate")
    """The ARN of the Secrets Manager secret used for certification."""

    vpc: Optional[SelfManagedKafkaAccessConfigurationVpc] = Field(default=UNSET, alias="Vpc")


class UpdatePipeSourceSelfManagedKafkaParametersDict(TypedDict):
    batch_size: NotRequired[int]
    maximum_batching_window_in_seconds: NotRequired[int]
    credentials: NotRequired[SelfManagedKafkaAccessConfigurationCredentialsDict]
    server_root_ca_certificate: NotRequired[str]
    vpc: NotRequired[SelfManagedKafkaAccessConfigurationVpcDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipe_enrichment_parameters import PipeEnrichmentParameters, PipeEnrichmentParametersDict
from .pipe_log_configuration_parameters import PipeLogConfigurationParameters, PipeLogConfigurationParametersDict
from .pipe_source_parameters import PipeSourceParameters, PipeSourceParametersDict
from .pipe_target_parameters import PipeTargetParameters, PipeTargetParametersDict


class V1PipesRequest(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the pipe."""

    desired_state: Optional[str] = Field(default=UNSET, alias="DesiredState")
    """The state the pipe should be in."""

    source: str = Field(alias="Source")
    """The ARN of the source resource."""

    source_parameters: Optional[PipeSourceParameters] = Field(default=UNSET, alias="SourceParameters")
    enrichment: Optional[str] = Field(default=UNSET, alias="Enrichment")
    """The ARN of the enrichment resource."""

    enrichment_parameters: Optional[PipeEnrichmentParameters] = Field(default=UNSET, alias="EnrichmentParameters")
    target: str = Field(alias="Target")
    """The ARN of the target resource."""

    target_parameters: Optional[PipeTargetParameters] = Field(default=UNSET, alias="TargetParameters")
    role_arn: str = Field(alias="RoleArn")
    """The ARN of the role that allows the pipe to send data to the target."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The list of key-value pairs to associate with the pipe."""

    log_configuration: Optional[PipeLogConfigurationParameters] = Field(default=UNSET, alias="LogConfiguration")
    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed
    key to encrypt pipe data. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias
    ARN. If you do not specify a customer managed key identifier, EventBridge uses an Amazon Web Services owned key to
    encrypt pipe data. For more information, see Managing keys in the Key Management Service Developer Guide."""


class V1PipesRequestDict(TypedDict):
    description: NotRequired[str]
    desired_state: NotRequired[str]
    source: str
    source_parameters: NotRequired[PipeSourceParametersDict]
    enrichment: NotRequired[str]
    enrichment_parameters: NotRequired[PipeEnrichmentParametersDict]
    target: str
    target_parameters: NotRequired[PipeTargetParametersDict]
    role_arn: str
    tags: NotRequired[dict[str, str]]
    log_configuration: NotRequired[PipeLogConfigurationParametersDict]
    kms_key_identifier: NotRequired[str]

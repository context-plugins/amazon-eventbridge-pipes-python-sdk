from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipe_enrichment_parameters import PipeEnrichmentParameters, PipeEnrichmentParametersDict
from .pipe_log_configuration_parameters import PipeLogConfigurationParameters, PipeLogConfigurationParametersDict
from .pipe_target_parameters import PipeTargetParameters, PipeTargetParametersDict
from .update_pipe_source_parameters import UpdatePipeSourceParameters, UpdatePipeSourceParametersDict


class V1PipesRequestUpdatePipe(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the pipe."""

    desired_state: Optional[str] = Field(default=UNSET, alias="DesiredState")
    """The state the pipe should be in."""

    source_parameters: Optional[UpdatePipeSourceParameters] = Field(default=UNSET, alias="SourceParameters")
    enrichment: Optional[str] = Field(default=UNSET, alias="Enrichment")
    """The ARN of the enrichment resource."""

    enrichment_parameters: Optional[PipeEnrichmentParameters] = Field(default=UNSET, alias="EnrichmentParameters")
    target: Optional[str] = Field(default=UNSET, alias="Target")
    """The ARN of the target resource."""

    target_parameters: Optional[PipeTargetParameters] = Field(default=UNSET, alias="TargetParameters")
    role_arn: str = Field(alias="RoleArn")
    """The ARN of the role that allows the pipe to send data to the target."""

    log_configuration: Optional[PipeLogConfigurationParameters] = Field(default=UNSET, alias="LogConfiguration")
    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use, if you choose to use a customer managed
    key to encrypt pipe data. The identifier can be the key Amazon Resource Name (ARN), KeyId, key alias, or key alias
    ARN. To update a pipe that is using the default Amazon Web Services owned key to use a customer managed key instead,
    or update a pipe that is using a customer managed key to use a different customer managed key, specify a customer
    managed key identifier. To update a pipe that is using a customer managed key to use the default Amazon Web Services
    owned key, specify an empt"""


class V1PipesRequestUpdatePipeDict(TypedDict):
    description: NotRequired[str]
    desired_state: NotRequired[str]
    source_parameters: NotRequired[UpdatePipeSourceParametersDict]
    enrichment: NotRequired[str]
    enrichment_parameters: NotRequired[PipeEnrichmentParametersDict]
    target: NotRequired[str]
    target_parameters: NotRequired[PipeTargetParametersDict]
    role_arn: str
    log_configuration: NotRequired[PipeLogConfigurationParametersDict]
    kms_key_identifier: NotRequired[str]

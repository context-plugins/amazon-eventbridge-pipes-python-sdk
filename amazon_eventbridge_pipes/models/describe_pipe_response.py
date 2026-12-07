from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .pipe_enrichment_parameters import PipeEnrichmentParameters, PipeEnrichmentParametersDict
from .pipe_log_configuration import PipeLogConfiguration, PipeLogConfigurationDict
from .pipe_source_parameters import PipeSourceParameters, PipeSourceParametersDict
from .pipe_target_parameters import PipeTargetParameters, PipeTargetParametersDict


class DescribePipeResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the pipe."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the pipe."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the pipe."""

    desired_state: Optional[str] = Field(default=UNSET, alias="DesiredState")
    """The state the pipe should be in."""

    current_state: Optional[str] = Field(default=UNSET, alias="CurrentState")
    """The state the pipe is in."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason the pipe is in its current state."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The ARN of the source resource."""

    source_parameters: Optional[PipeSourceParameters] = Field(default=UNSET, alias="SourceParameters")
    enrichment: Optional[str] = Field(default=UNSET, alias="Enrichment")
    """The ARN of the enrichment resource."""

    enrichment_parameters: Optional[PipeEnrichmentParameters] = Field(default=UNSET, alias="EnrichmentParameters")
    target: Optional[str] = Field(default=UNSET, alias="Target")
    """The ARN of the target resource."""

    target_parameters: Optional[PipeTargetParameters] = Field(default=UNSET, alias="TargetParameters")
    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the role that allows the pipe to send data to the target."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """The list of key-value pairs to associate with the pipe."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time the pipe was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """When the pipe was last updated, in ISO-8601 format (YYYY-MM-DDThh:mm:ss.sTZD)."""

    log_configuration: Optional[PipeLogConfiguration] = Field(default=UNSET, alias="LogConfiguration")
    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="KmsKeyIdentifier")
    """The identifier of the KMS customer managed key for EventBridge to use to encrypt pipe data, if one has been
    specified. For more information, see Data encryption in EventBridge in the Amazon EventBridge User Guide."""


class DescribePipeResponseDict(TypedDict):
    arn: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    desired_state: NotRequired[str]
    current_state: NotRequired[str]
    state_reason: NotRequired[str]
    source: NotRequired[str]
    source_parameters: NotRequired[PipeSourceParametersDict]
    enrichment: NotRequired[str]
    enrichment_parameters: NotRequired[PipeEnrichmentParametersDict]
    target: NotRequired[str]
    target_parameters: NotRequired[PipeTargetParametersDict]
    role_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    log_configuration: NotRequired[PipeLogConfigurationDict]
    kms_key_identifier: NotRequired[str]

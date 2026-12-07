from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Pipe(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the pipe."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the pipe."""

    desired_state: Optional[str] = Field(default=UNSET, alias="DesiredState")
    """The state the pipe should be in."""

    current_state: Optional[str] = Field(default=UNSET, alias="CurrentState")
    """The state the pipe is in."""

    state_reason: Optional[str] = Field(default=UNSET, alias="StateReason")
    """The reason the pipe is in its current state."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time the pipe was created."""

    last_modified_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedTime")
    """When the pipe was last updated, in ISO-8601 format (YYYY-MM-DDThh:mm:ss.sTZD)."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The ARN of the source resource."""

    target: Optional[str] = Field(default=UNSET, alias="Target")
    """The ARN of the target resource."""

    enrichment: Optional[str] = Field(default=UNSET, alias="Enrichment")
    """The ARN of the enrichment resource."""


class PipeDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
    desired_state: NotRequired[str]
    current_state: NotRequired[str]
    state_reason: NotRequired[str]
    creation_time: NotRequired[RFC3339DateTime]
    last_modified_time: NotRequired[RFC3339DateTime]
    source: NotRequired[str]
    target: NotRequired[str]
    enrichment: NotRequired[str]

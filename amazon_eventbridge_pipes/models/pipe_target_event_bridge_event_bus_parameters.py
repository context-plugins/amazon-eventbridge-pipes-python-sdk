from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipeTargetEventBridgeEventBusParameters(SdkBaseModel):
    endpoint_id: Optional[str] = Field(default=UNSET, alias="EndpointId")
    """The URL subdomain of the endpoint. For example, if the URL for Endpoint is
    https://abcde.veo.endpoints.event.amazonaws.com, then the EndpointId is abcde.veo."""

    detail_type: Optional[str] = Field(default=UNSET, alias="DetailType")
    """A free-form string, with a maximum of 128 characters, used to decide what fields to expect in the event
    detail."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The source of the event."""

    resources: Optional[list[str]] = Field(default=UNSET, alias="Resources")
    """Amazon Web Services resources, identified by Amazon Resource Name (ARN), which the event primarily concerns. Any
    number, including zero, may be present."""

    time: Optional[str] = Field(default=UNSET, alias="Time")
    """The time stamp of the event, per RFC3339. If no time stamp is provided, the time stamp of the PutEvents call is
    used."""


class PipeTargetEventBridgeEventBusParametersDict(TypedDict):
    endpoint_id: NotRequired[str]
    detail_type: NotRequired[str]
    source: NotRequired[str]
    resources: NotRequired[list[str]]
    time: NotRequired[str]

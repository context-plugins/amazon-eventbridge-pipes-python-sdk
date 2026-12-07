from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FirehoseLogDestination(SdkBaseModel):
    delivery_stream_arn: Optional[str] = Field(default=UNSET, alias="DeliveryStreamArn")
    """The Amazon Resource Name (ARN) of the Firehose delivery stream to which EventBridge delivers the pipe log
    records."""


class FirehoseLogDestinationDict(TypedDict):
    delivery_stream_arn: NotRequired[str]

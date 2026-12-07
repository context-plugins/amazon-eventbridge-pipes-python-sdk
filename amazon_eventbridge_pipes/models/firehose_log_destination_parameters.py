from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FirehoseLogDestinationParameters(SdkBaseModel):
    delivery_stream_arn: str = Field(alias="DeliveryStreamArn")
    """Specifies the Amazon Resource Name (ARN) of the Firehose delivery stream to which EventBridge delivers the pipe
    log records."""


class FirehoseLogDestinationParametersDict(TypedDict):
    delivery_stream_arn: str

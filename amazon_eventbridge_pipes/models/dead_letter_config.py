from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeadLetterConfig(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the specified target for the dead-letter queue. For Amazon Kinesis stream and Amazon DynamoDB stream
    sources, specify either an Amazon SNS topic or Amazon SQS queue ARN."""


class DeadLetterConfigDict(TypedDict):
    arn: NotRequired[str]

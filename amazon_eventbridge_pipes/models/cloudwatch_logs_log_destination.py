from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudwatchLogsLogDestination(SdkBaseModel):
    log_group_arn: Optional[str] = Field(default=UNSET, alias="LogGroupArn")
    """The Amazon Web Services Resource Name (ARN) for the CloudWatch log group to which EventBridge sends the log
    records."""


class CloudwatchLogsLogDestinationDict(TypedDict):
    log_group_arn: NotRequired[str]

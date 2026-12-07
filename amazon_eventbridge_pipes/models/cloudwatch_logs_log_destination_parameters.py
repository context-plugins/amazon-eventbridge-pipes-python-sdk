from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CloudwatchLogsLogDestinationParameters(SdkBaseModel):
    log_group_arn: str = Field(alias="LogGroupArn")
    """The Amazon Web Services Resource Name (ARN) for the CloudWatch log group to which EventBridge sends the log
    records."""


class CloudwatchLogsLogDestinationParametersDict(TypedDict):
    log_group_arn: str

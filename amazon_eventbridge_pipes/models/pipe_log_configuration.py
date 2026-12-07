from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloudwatch_logs_log_destination import CloudwatchLogsLogDestination, CloudwatchLogsLogDestinationDict
from .firehose_log_destination import FirehoseLogDestination, FirehoseLogDestinationDict
from .s3_log_destination import S3LogDestination, S3LogDestinationDict


class PipeLogConfiguration(SdkBaseModel):
    s3_log_destination: Optional[S3LogDestination] = Field(default=UNSET, alias="S3LogDestination")
    firehose_log_destination: Optional[FirehoseLogDestination] = Field(default=UNSET, alias="FirehoseLogDestination")
    cloudwatch_logs_log_destination: Optional[CloudwatchLogsLogDestination] = Field(
        default=UNSET, alias="CloudwatchLogsLogDestination"
    )
    level: Optional[str] = Field(default=UNSET, alias="Level")
    """The level of logging detail to include. This applies to all log destinations for the pipe."""

    include_execution_data: Optional[list[str]] = Field(default=UNSET, alias="IncludeExecutionData")
    """Whether the execution data (specifically, the payload, awsRequest, and awsResponse fields) is included in the log
    messages for this pipe. This applies to all log destinations for the pipe. For more information, see Including
    execution data in logs in the Amazon EventBridge User Guide."""


class PipeLogConfigurationDict(TypedDict):
    s3_log_destination: NotRequired[S3LogDestinationDict]
    firehose_log_destination: NotRequired[FirehoseLogDestinationDict]
    cloudwatch_logs_log_destination: NotRequired[CloudwatchLogsLogDestinationDict]
    level: NotRequired[str]
    include_execution_data: NotRequired[list[str]]

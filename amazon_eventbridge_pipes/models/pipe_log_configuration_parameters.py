from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloudwatch_logs_log_destination_parameters import (
    CloudwatchLogsLogDestinationParameters,
    CloudwatchLogsLogDestinationParametersDict,
)
from .firehose_log_destination_parameters import FirehoseLogDestinationParameters, FirehoseLogDestinationParametersDict
from .s3_log_destination_parameters import S3LogDestinationParameters, S3LogDestinationParametersDict


class PipeLogConfigurationParameters(SdkBaseModel):
    s3_log_destination: Optional[S3LogDestinationParameters] = Field(default=UNSET, alias="S3LogDestination")
    firehose_log_destination: Optional[FirehoseLogDestinationParameters] = Field(
        default=UNSET, alias="FirehoseLogDestination"
    )
    cloudwatch_logs_log_destination: Optional[CloudwatchLogsLogDestinationParameters] = Field(
        default=UNSET, alias="CloudwatchLogsLogDestination"
    )
    level: str = Field(alias="Level")
    """The level of logging detail to include. This applies to all log destinations for the pipe. For more information,
    see Specifying EventBridge Pipes log level in the Amazon EventBridge User Guide."""

    include_execution_data: Optional[list[str]] = Field(default=UNSET, alias="IncludeExecutionData")
    """Specify ALL to include the execution data (specifically, the payload, awsRequest, and awsResponse fields) in the
    log messages for this pipe. This applies to all log destinations for the pipe. For more information, see Including
    execution data in logs in the Amazon EventBridge User Guide. By default, execution data is not included."""


class PipeLogConfigurationParametersDict(TypedDict):
    s3_log_destination: NotRequired[S3LogDestinationParametersDict]
    firehose_log_destination: NotRequired[FirehoseLogDestinationParametersDict]
    cloudwatch_logs_log_destination: NotRequired[CloudwatchLogsLogDestinationParametersDict]
    level: str
    include_execution_data: NotRequired[list[str]]

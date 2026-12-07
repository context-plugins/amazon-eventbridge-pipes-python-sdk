from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipeTargetCloudWatchLogsParameters(SdkBaseModel):
    log_stream_name: Optional[str] = Field(default=UNSET, alias="LogStreamName")
    """The name of the log stream."""

    timestamp: Optional[str] = Field(default=UNSET, alias="Timestamp")
    """The time the event occurred, expressed as the number of milliseconds after Jan 1, 1970 00:00:00 UTC."""


class PipeTargetCloudWatchLogsParametersDict(TypedDict):
    log_stream_name: NotRequired[str]
    timestamp: NotRequired[str]

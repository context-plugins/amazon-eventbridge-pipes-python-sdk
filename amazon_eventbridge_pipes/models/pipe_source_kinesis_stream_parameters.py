from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .dead_letter_config import DeadLetterConfig, DeadLetterConfigDict


class PipeSourceKinesisStreamParameters(SdkBaseModel):
    batch_size: Optional[int] = Field(default=UNSET, alias="BatchSize")
    """The maximum number of records to include in each batch."""

    dead_letter_config: Optional[DeadLetterConfig] = Field(default=UNSET, alias="DeadLetterConfig")
    on_partial_batch_item_failure: Optional[str] = Field(default=UNSET, alias="OnPartialBatchItemFailure")
    """Define how to handle item process failures. AUTOMATIC_BISECT halves each batch and retry each half until all the
    records are processed or there is one failed message left in the batch."""

    maximum_batching_window_in_seconds: Optional[int] = Field(default=UNSET, alias="MaximumBatchingWindowInSeconds")
    """The maximum length of a time to wait for events."""

    maximum_record_age_in_seconds: Optional[int] = Field(default=UNSET, alias="MaximumRecordAgeInSeconds")
    """Discard records older than the specified age. The default value is -1, which sets the maximum age to infinite.
    When the value is set to infinite, EventBridge never discards old records."""

    maximum_retry_attempts: Optional[int] = Field(default=UNSET, alias="MaximumRetryAttempts")
    """Discard records after the specified number of retries. The default value is -1, which sets the maximum number of
    retries to infinite. When MaximumRetryAttempts is infinite, EventBridge retries failed records until the record
    expires in the event source."""

    parallelization_factor: Optional[int] = Field(default=UNSET, alias="ParallelizationFactor")
    """The number of batches to process concurrently from each shard. The default value is 1."""

    starting_position: str = Field(alias="StartingPosition")
    """The position in a stream from which to start reading."""

    starting_position_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartingPositionTimestamp")
    """With StartingPosition set to AT_TIMESTAMP, the time from which to start reading, in Unix time seconds."""


class PipeSourceKinesisStreamParametersDict(TypedDict):
    batch_size: NotRequired[int]
    dead_letter_config: NotRequired[DeadLetterConfigDict]
    on_partial_batch_item_failure: NotRequired[str]
    maximum_batching_window_in_seconds: NotRequired[int]
    maximum_record_age_in_seconds: NotRequired[int]
    maximum_retry_attempts: NotRequired[int]
    parallelization_factor: NotRequired[int]
    starting_position: str
    starting_position_timestamp: NotRequired[RFC3339DateTime]

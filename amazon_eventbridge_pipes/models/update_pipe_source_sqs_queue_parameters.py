from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdatePipeSourceSqsQueueParameters(SdkBaseModel):
    batch_size: Optional[int] = Field(default=UNSET, alias="BatchSize")
    """The maximum number of records to include in each batch."""

    maximum_batching_window_in_seconds: Optional[int] = Field(default=UNSET, alias="MaximumBatchingWindowInSeconds")
    """The maximum length of a time to wait for events."""


class UpdatePipeSourceSqsQueueParametersDict(TypedDict):
    batch_size: NotRequired[int]
    maximum_batching_window_in_seconds: NotRequired[int]

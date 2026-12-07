from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchRetryStrategy(SdkBaseModel):
    attempts: Optional[int] = Field(default=UNSET, alias="Attempts")
    """The number of times to move a job to the RUNNABLE status. If the value of attempts is greater than one, the job
    is retried on failure the same number of attempts as the value."""


class BatchRetryStrategyDict(TypedDict):
    attempts: NotRequired[int]

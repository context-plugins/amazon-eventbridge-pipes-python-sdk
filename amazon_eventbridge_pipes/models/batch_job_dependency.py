from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchJobDependency(SdkBaseModel):
    job_id: Optional[str] = Field(default=UNSET, alias="JobId")
    """The job ID of the Batch job that's associated with this dependency."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of the job dependency."""


class BatchJobDependencyDict(TypedDict):
    job_id: NotRequired[str]
    type_: NotRequired[str]

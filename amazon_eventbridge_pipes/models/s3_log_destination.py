from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3LogDestination(SdkBaseModel):
    bucket_name: Optional[str] = Field(default=UNSET, alias="BucketName")
    """The name of the Amazon S3 bucket to which EventBridge delivers the log records for the pipe."""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The prefix text with which to begin Amazon S3 log object names. For more information, see Organizing objects
    using prefixes in the Amazon Simple Storage Service User Guide."""

    bucket_owner: Optional[str] = Field(default=UNSET, alias="BucketOwner")
    """The Amazon Web Services account that owns the Amazon S3 bucket to which EventBridge delivers the log records for
    the pipe."""

    output_format: Optional[str] = Field(default=UNSET, alias="OutputFormat")
    """The format EventBridge uses for the log records. EventBridge currently only supports json formatting."""


class S3LogDestinationDict(TypedDict):
    bucket_name: NotRequired[str]
    prefix: NotRequired[str]
    bucket_owner: NotRequired[str]
    output_format: NotRequired[str]

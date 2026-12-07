from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3LogDestinationParameters(SdkBaseModel):
    bucket_name: str = Field(alias="BucketName")
    """Specifies the name of the Amazon S3 bucket to which EventBridge delivers the log records for the pipe."""

    bucket_owner: str = Field(alias="BucketOwner")
    """Specifies the Amazon Web Services account that owns the Amazon S3 bucket to which EventBridge delivers the log
    records for the pipe."""

    output_format: Optional[str] = Field(default=UNSET, alias="OutputFormat")
    """How EventBridge should format the log records. EventBridge currently only supports json formatting."""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """Specifies any prefix text with which to begin Amazon S3 log object names. You can use prefixes to organize the
    data that you store in Amazon S3 buckets. A prefix is a string of characters at the beginning of the object key
    name. A prefix can be any length, subject to the maximum length of the object key name (1,024 bytes). For more
    information, see Organizing objects using prefixes in the Amazon Simple Storage Service User Guide."""


class S3LogDestinationParametersDict(TypedDict):
    bucket_name: str
    bucket_owner: str
    output_format: NotRequired[str]
    prefix: NotRequired[str]

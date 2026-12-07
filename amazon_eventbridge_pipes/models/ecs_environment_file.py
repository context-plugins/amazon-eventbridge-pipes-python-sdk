from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EcsEnvironmentFile(SdkBaseModel):
    type_: str = Field(alias="type")
    """The file type to use. The only supported value is s3."""

    value: str
    """The Amazon Resource Name (ARN) of the Amazon S3 object containing the environment variable file."""


class EcsEnvironmentFileDict(TypedDict):
    type_: str
    value: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """The list of fields for which validation failed and the corresponding failure messages."""


class ValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    field_list: NotRequired[list[ValidationExceptionFieldDict]]

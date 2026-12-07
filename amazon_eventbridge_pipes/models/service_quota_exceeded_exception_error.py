from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The ID of the resource that caused the exception."""

    resource_type: str = Field(alias="resourceType")
    """The type of resource that caused the exception."""

    service_code: str = Field(alias="serviceCode")
    """The identifier of the service that caused the exception."""

    quota_code: str = Field(alias="quotaCode")
    """The identifier of the quota that caused the exception."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
    service_code: str
    quota_code: str

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SelfManagedKafkaAccessConfigurationVpc(SdkBaseModel):
    subnets: Optional[list[str]] = Field(default=UNSET, alias="Subnets")
    """Specifies the subnets associated with the stream. These subnets must all be in the same VPC. You can specify as
    many as 16 subnets."""

    security_group: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroup")
    """Specifies the security groups associated with the stream. These security groups must all be in the same VPC. You
    can specify as many as five security groups."""


class SelfManagedKafkaAccessConfigurationVpcDict(TypedDict):
    subnets: NotRequired[list[str]]
    security_group: NotRequired[list[str]]

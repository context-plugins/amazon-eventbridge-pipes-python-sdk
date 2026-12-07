from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DimensionMapping(SdkBaseModel):
    dimension_value: str = Field(alias="DimensionValue")
    """Dynamic path to the dimension value in the source event."""

    dimension_value_type: str = Field(alias="DimensionValueType")
    """The data type of the dimension for the time-series data."""

    dimension_name: str = Field(alias="DimensionName")
    """The metadata attributes of the time series. For example, the name and Availability Zone of an Amazon EC2 instance
    or the name of the manufacturer of a wind turbine are dimensions."""


class DimensionMappingDict(TypedDict):
    dimension_value: str
    dimension_value_type: str
    dimension_name: str

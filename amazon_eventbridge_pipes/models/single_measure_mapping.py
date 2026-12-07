from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SingleMeasureMapping(SdkBaseModel):
    measure_value: str = Field(alias="MeasureValue")
    """Dynamic path of the source field to map to the measure in the record."""

    measure_value_type: str = Field(alias="MeasureValueType")
    """Data type of the source field."""

    measure_name: str = Field(alias="MeasureName")
    """Target measure name for the measurement attribute in the Timestream table."""


class SingleMeasureMappingDict(TypedDict):
    measure_value: str
    measure_value_type: str
    measure_name: str

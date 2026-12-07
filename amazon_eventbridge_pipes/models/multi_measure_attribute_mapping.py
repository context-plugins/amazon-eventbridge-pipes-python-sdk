from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MultiMeasureAttributeMapping(SdkBaseModel):
    measure_value: str = Field(alias="MeasureValue")
    """Dynamic path to the measurement attribute in the source event."""

    measure_value_type: str = Field(alias="MeasureValueType")
    """Data type of the measurement attribute in the source event."""

    multi_measure_attribute_name: str = Field(alias="MultiMeasureAttributeName")
    """Target measure name to be used."""


class MultiMeasureAttributeMappingDict(TypedDict):
    measure_value: str
    measure_value_type: str
    multi_measure_attribute_name: str

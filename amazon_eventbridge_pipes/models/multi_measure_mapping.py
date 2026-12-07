from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .multi_measure_attribute_mapping import MultiMeasureAttributeMapping, MultiMeasureAttributeMappingDict


class MultiMeasureMapping(SdkBaseModel):
    multi_measure_name: str = Field(alias="MultiMeasureName")
    """The name of the multiple measurements per record (multi-measure)."""

    multi_measure_attribute_mappings: list[MultiMeasureAttributeMapping] = Field(alias="MultiMeasureAttributeMappings")
    """Mappings that represent multiple source event fields mapped to measures in the same Timestream for LiveAnalytics
    record."""


class MultiMeasureMappingDict(TypedDict):
    multi_measure_name: str
    multi_measure_attribute_mappings: list[MultiMeasureAttributeMappingDict]

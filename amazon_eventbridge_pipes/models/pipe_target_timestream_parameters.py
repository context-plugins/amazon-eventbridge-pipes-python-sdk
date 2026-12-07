from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dimension_mapping import DimensionMapping, DimensionMappingDict
from .multi_measure_mapping import MultiMeasureMapping, MultiMeasureMappingDict
from .single_measure_mapping import SingleMeasureMapping, SingleMeasureMappingDict


class PipeTargetTimestreamParameters(SdkBaseModel):
    time_value: str = Field(alias="TimeValue")
    """Dynamic path to the source data field that represents the time value for your data."""

    epoch_time_unit: Optional[str] = Field(default=UNSET, alias="EpochTimeUnit")
    """The granularity of the time units used. Default is MILLISECONDS. Required if TimeFieldType is specified as
    EPOCH."""

    time_field_type: Optional[str] = Field(default=UNSET, alias="TimeFieldType")
    """The type of time value used. The default is EPOCH."""

    timestamp_format: Optional[str] = Field(default=UNSET, alias="TimestampFormat")
    """How to format the timestamps. For example, yyyy-MM-dd'T'HH:mm:ss'Z'. Required if TimeFieldType is specified as
    TIMESTAMP_FORMAT."""

    version_value: str = Field(alias="VersionValue")
    """64 bit version value or source data field that represents the version value for your data. Write requests with a
    higher version number will update the existing measure values of the record and version. In cases where the measure
    value is the same, the version will still be updated. Default value is 1. Timestream for LiveAnalytics does not
    support updating partial measure values in a record. Write requests for duplicate data with a higher version number
    will update the existing measure value and version. In cases where the measure value is the same, Version will still
    be updated. Default value"""

    dimension_mappings: list[DimensionMapping] = Field(alias="DimensionMappings")
    """Map source data to dimensions in the target Timestream for LiveAnalytics table. For more information, see Amazon
    Timestream for LiveAnalytics concepts"""

    single_measure_mappings: Optional[list[SingleMeasureMapping]] = Field(default=UNSET, alias="SingleMeasureMappings")
    """Mappings of single source data fields to individual records in the specified Timestream for LiveAnalytics
    table."""

    multi_measure_mappings: Optional[list[MultiMeasureMapping]] = Field(default=UNSET, alias="MultiMeasureMappings")
    """Maps multiple measures from the source event to the same record in the specified Timestream for LiveAnalytics
    table."""


class PipeTargetTimestreamParametersDict(TypedDict):
    time_value: str
    epoch_time_unit: NotRequired[str]
    time_field_type: NotRequired[str]
    timestamp_format: NotRequired[str]
    version_value: str
    dimension_mappings: list[DimensionMappingDict]
    single_measure_mappings: NotRequired[list[SingleMeasureMappingDict]]
    multi_measure_mappings: NotRequired[list[MultiMeasureMappingDict]]

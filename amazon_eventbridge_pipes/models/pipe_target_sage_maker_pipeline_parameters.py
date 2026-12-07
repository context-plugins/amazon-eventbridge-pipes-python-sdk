from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sage_maker_pipeline_parameter import SageMakerPipelineParameter, SageMakerPipelineParameterDict


class PipeTargetSageMakerPipelineParameters(SdkBaseModel):
    pipeline_parameter_list: Optional[list[SageMakerPipelineParameter]] = Field(
        default=UNSET, alias="PipelineParameterList"
    )
    """List of Parameter names and values for SageMaker Model Building Pipeline execution."""


class PipeTargetSageMakerPipelineParametersDict(TypedDict):
    pipeline_parameter_list: NotRequired[list[SageMakerPipelineParameterDict]]

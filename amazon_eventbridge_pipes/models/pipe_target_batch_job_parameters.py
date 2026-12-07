from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_array_properties import BatchArrayProperties, BatchArrayPropertiesDict
from .batch_container_overrides import BatchContainerOverrides, BatchContainerOverridesDict
from .batch_job_dependency import BatchJobDependency, BatchJobDependencyDict
from .batch_retry_strategy import BatchRetryStrategy, BatchRetryStrategyDict


class PipeTargetBatchJobParameters(SdkBaseModel):
    job_definition: str = Field(alias="JobDefinition")
    """The job definition used by this job. This value can be one of name, name:revision, or the Amazon Resource Name
    (ARN) for the job definition. If name is specified without a revision then the latest active revision is used."""

    job_name: str = Field(alias="JobName")
    """The name of the job. It can be up to 128 letters long. The first character must be alphanumeric, can contain
    uppercase and lowercase letters, numbers, hyphens (-), and underscores (_)."""

    array_properties: Optional[BatchArrayProperties] = Field(default=UNSET, alias="ArrayProperties")
    retry_strategy: Optional[BatchRetryStrategy] = Field(default=UNSET, alias="RetryStrategy")
    container_overrides: Optional[BatchContainerOverrides] = Field(default=UNSET, alias="ContainerOverrides")
    depends_on: Optional[list[BatchJobDependency]] = Field(default=UNSET, alias="DependsOn")
    """A list of dependencies for the job. A job can depend upon a maximum of 20 jobs. You can specify a SEQUENTIAL type
    dependency without specifying a job ID for array jobs so that each child array job completes sequentially, starting
    at index 0. You can also specify an N_TO_N type dependency with a job ID for array jobs. In that case, each index
    child of this job must wait for the corresponding index child of each dependency to complete before it can begin."""

    parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="Parameters")
    """Additional parameters passed to the job that replace parameter substitution placeholders that are set in the job
    definition. Parameters are specified as a key and value pair mapping. Parameters included here override any
    corresponding parameter defaults from the job definition."""


class PipeTargetBatchJobParametersDict(TypedDict):
    job_definition: str
    job_name: str
    array_properties: NotRequired[BatchArrayPropertiesDict]
    retry_strategy: NotRequired[BatchRetryStrategyDict]
    container_overrides: NotRequired[BatchContainerOverridesDict]
    depends_on: NotRequired[list[BatchJobDependencyDict]]
    parameters: NotRequired[dict[str, str]]

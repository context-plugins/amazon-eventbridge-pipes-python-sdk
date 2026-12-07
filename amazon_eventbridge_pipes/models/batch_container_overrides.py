from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_environment_variable import BatchEnvironmentVariable, BatchEnvironmentVariableDict
from .batch_resource_requirement import BatchResourceRequirement, BatchResourceRequirementDict


class BatchContainerOverrides(SdkBaseModel):
    command: Optional[list[str]] = Field(default=UNSET, alias="Command")
    """The command to send to the container that overrides the default command from the Docker image or the task
    definition."""

    environment: Optional[list[BatchEnvironmentVariable]] = Field(default=UNSET, alias="Environment")
    """The environment variables to send to the container. You can add new environment variables, which are added to the
    container at launch, or you can override the existing environment variables from the Docker image or the task
    definition. Environment variables cannot start with "Batch". This naming convention is reserved for variables that
    Batch sets."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type to use for a multi-node parallel job. This parameter isn't applicable to single-node container
    jobs or jobs that run on Fargate resources, and shouldn't be provided."""

    resource_requirements: Optional[list[BatchResourceRequirement]] = Field(default=UNSET, alias="ResourceRequirements")
    """The type and amount of resources to assign to a container. This overrides the settings in the job definition. The
    supported resources include GPU, MEMORY, and VCPU."""


class BatchContainerOverridesDict(TypedDict):
    command: NotRequired[list[str]]
    environment: NotRequired[list[BatchEnvironmentVariableDict]]
    instance_type: NotRequired[str]
    resource_requirements: NotRequired[list[BatchResourceRequirementDict]]

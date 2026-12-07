from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecs_environment_file import EcsEnvironmentFile, EcsEnvironmentFileDict
from .ecs_environment_variable import EcsEnvironmentVariable, EcsEnvironmentVariableDict
from .ecs_resource_requirement import EcsResourceRequirement, EcsResourceRequirementDict


class EcsContainerOverride(SdkBaseModel):
    command: Optional[list[str]] = Field(default=UNSET, alias="Command")
    """The command to send to the container that overrides the default command from the Docker image or the task
    definition. You must also specify a container name."""

    cpu: Optional[int] = Field(default=UNSET, alias="Cpu")
    """The number of cpu units reserved for the container, instead of the default value from the task definition. You
    must also specify a container name."""

    environment: Optional[list[EcsEnvironmentVariable]] = Field(default=UNSET, alias="Environment")
    """The environment variables to send to the container. You can add new environment variables, which are added to the
    container at launch, or you can override the existing environment variables from the Docker image or the task
    definition. You must also specify a container name."""

    environment_files: Optional[list[EcsEnvironmentFile]] = Field(default=UNSET, alias="EnvironmentFiles")
    """A list of files containing the environment variables to pass to a container, instead of the value from the
    container definition."""

    memory: Optional[int] = Field(default=UNSET, alias="Memory")
    """The hard limit (in MiB) of memory to present to the container, instead of the default value from the task
    definition. If your container attempts to exceed the memory specified here, the container is killed. You must also
    specify a container name."""

    memory_reservation: Optional[int] = Field(default=UNSET, alias="MemoryReservation")
    """The soft limit (in MiB) of memory to reserve for the container, instead of the default value from the task
    definition. You must also specify a container name."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the container that receives the override. This parameter is required if any override is specified."""

    resource_requirements: Optional[list[EcsResourceRequirement]] = Field(default=UNSET, alias="ResourceRequirements")
    """The type and amount of a resource to assign to a container, instead of the default value from the task
    definition. The only supported resource is a GPU."""


class EcsContainerOverrideDict(TypedDict):
    command: NotRequired[list[str]]
    cpu: NotRequired[int]
    environment: NotRequired[list[EcsEnvironmentVariableDict]]
    environment_files: NotRequired[list[EcsEnvironmentFileDict]]
    memory: NotRequired[int]
    memory_reservation: NotRequired[int]
    name: NotRequired[str]
    resource_requirements: NotRequired[list[EcsResourceRequirementDict]]

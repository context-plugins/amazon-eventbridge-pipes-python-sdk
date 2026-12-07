from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ecs_container_override import EcsContainerOverride, EcsContainerOverrideDict
from .ecs_ephemeral_storage import EcsEphemeralStorage, EcsEphemeralStorageDict
from .ecs_inference_accelerator_override import EcsInferenceAcceleratorOverride, EcsInferenceAcceleratorOverrideDict


class EcsTaskOverride(SdkBaseModel):
    container_overrides: Optional[list[EcsContainerOverride]] = Field(default=UNSET, alias="ContainerOverrides")
    """One or more container overrides that are sent to a task."""

    cpu: Optional[str] = Field(default=UNSET, alias="Cpu")
    """The cpu override for the task."""

    ephemeral_storage: Optional[EcsEphemeralStorage] = Field(default=UNSET, alias="EphemeralStorage")
    execution_role_arn: Optional[str] = Field(default=UNSET, alias="ExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the task execution IAM role override for the task. For more information, see
    Amazon ECS task execution IAM role in the Amazon Elastic Container Service Developer Guide."""

    inference_accelerator_overrides: Optional[list[EcsInferenceAcceleratorOverride]] = Field(
        default=UNSET, alias="InferenceAcceleratorOverrides"
    )
    """The Elastic Inference accelerator override for the task."""

    memory: Optional[str] = Field(default=UNSET, alias="Memory")
    """The memory override for the task."""

    task_role_arn: Optional[str] = Field(default=UNSET, alias="TaskRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that containers in this task can assume. All containers in this
    task are granted the permissions that are specified in this role. For more information, see IAM Role for Tasks in
    the Amazon Elastic Container Service Developer Guide."""


class EcsTaskOverrideDict(TypedDict):
    container_overrides: NotRequired[list[EcsContainerOverrideDict]]
    cpu: NotRequired[str]
    ephemeral_storage: NotRequired[EcsEphemeralStorageDict]
    execution_role_arn: NotRequired[str]
    inference_accelerator_overrides: NotRequired[list[EcsInferenceAcceleratorOverrideDict]]
    memory: NotRequired[str]
    task_role_arn: NotRequired[str]

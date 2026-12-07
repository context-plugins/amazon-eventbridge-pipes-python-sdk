from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_provider_strategy_item import CapacityProviderStrategyItem, CapacityProviderStrategyItemDict
from .ecs_task_override import EcsTaskOverride, EcsTaskOverrideDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .placement_constraint import PlacementConstraint, PlacementConstraintDict
from .placement_strategy import PlacementStrategy, PlacementStrategyDict
from .tag_model import TagModel, TagModelDict


class PipeTargetEcsTaskParameters(SdkBaseModel):
    task_definition_arn: str = Field(alias="TaskDefinitionArn")
    """The ARN of the task definition to use if the event target is an Amazon ECS task."""

    task_count: Optional[int] = Field(default=UNSET, alias="TaskCount")
    """The number of tasks to create based on TaskDefinition. The default is 1."""

    launch_type: Optional[str] = Field(default=UNSET, alias="LaunchType")
    """Specifies the launch type on which your task is running. The launch type that you specify here must match one of
    the launch type (compatibilities) of the target task. The FARGATE value is supported only in the Regions where
    Fargate with Amazon ECS is supported. For more information, see Fargate on Amazon ECS in the Amazon Elastic
    Container Service Developer Guide."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="NetworkConfiguration")
    platform_version: Optional[str] = Field(default=UNSET, alias="PlatformVersion")
    """Specifies the platform version for the task. Specify only the numeric portion of the platform version, such as
    1.1.0. This structure is used only if LaunchType is FARGATE. For more information about valid platform versions, see
    Fargate Platform Versions in the Amazon Elastic Container Service Developer Guide."""

    group: Optional[str] = Field(default=UNSET, alias="Group")
    """Specifies an Amazon ECS task group for the task. The maximum length is 255 characters."""

    capacity_provider_strategy: Optional[list[CapacityProviderStrategyItem]] = Field(
        default=UNSET, alias="CapacityProviderStrategy"
    )
    """The capacity provider strategy to use for the task. If a capacityProviderStrategy is specified, the launchType
    parameter must be omitted. If no capacityProviderStrategy or launchType is specified, the
    defaultCapacityProviderStrategy for the cluster is used."""

    enable_ecs_managed_tags: Optional[bool] = Field(default=UNSET, alias="EnableECSManagedTags")
    """Specifies whether to enable Amazon ECS managed tags for the task. For more information, see Tagging Your Amazon
    ECS Resources in the Amazon Elastic Container Service Developer Guide."""

    enable_execute_command: Optional[bool] = Field(default=UNSET, alias="EnableExecuteCommand")
    """Whether or not to enable the execute command functionality for the containers in this task. If true, this enables
    execute command functionality on all containers in the task."""

    placement_constraints: Optional[list[PlacementConstraint]] = Field(default=UNSET, alias="PlacementConstraints")
    """An array of placement constraint objects to use for the task. You can specify up to 10 constraints per task
    (including constraints in the task definition and those specified at runtime)."""

    placement_strategy: Optional[list[PlacementStrategy]] = Field(default=UNSET, alias="PlacementStrategy")
    """The placement strategy objects to use for the task. You can specify a maximum of five strategy rules per task."""

    propagate_tags: Optional[str] = Field(default=UNSET, alias="PropagateTags")
    """Specifies whether to propagate the tags from the task definition to the task. If no value is specified, the tags
    are not propagated. Tags can only be propagated to the task during task creation. To add tags to a task after task
    creation, use the TagResource API action."""

    reference_id: Optional[str] = Field(default=UNSET, alias="ReferenceId")
    """The reference ID to use for the task."""

    overrides: Optional[EcsTaskOverride] = Field(default=UNSET, alias="Overrides")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The metadata that you apply to the task to help you categorize and organize them. Each tag consists of a key and
    an optional value, both of which you define. To learn more, see RunTask in the Amazon ECS API Reference."""


class PipeTargetEcsTaskParametersDict(TypedDict):
    task_definition_arn: str
    task_count: NotRequired[int]
    launch_type: NotRequired[str]
    network_configuration: NotRequired[NetworkConfigurationDict]
    platform_version: NotRequired[str]
    group: NotRequired[str]
    capacity_provider_strategy: NotRequired[list[CapacityProviderStrategyItemDict]]
    enable_ecs_managed_tags: NotRequired[bool]
    enable_execute_command: NotRequired[bool]
    placement_constraints: NotRequired[list[PlacementConstraintDict]]
    placement_strategy: NotRequired[list[PlacementStrategyDict]]
    propagate_tags: NotRequired[str]
    reference_id: NotRequired[str]
    overrides: NotRequired[EcsTaskOverrideDict]
    tags: NotRequired[list[TagModelDict]]

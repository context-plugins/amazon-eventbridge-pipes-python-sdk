from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipe_target_batch_job_parameters import PipeTargetBatchJobParameters, PipeTargetBatchJobParametersDict
from .pipe_target_cloud_watch_logs_parameters import (
    PipeTargetCloudWatchLogsParameters,
    PipeTargetCloudWatchLogsParametersDict,
)
from .pipe_target_ecs_task_parameters import PipeTargetEcsTaskParameters, PipeTargetEcsTaskParametersDict
from .pipe_target_event_bridge_event_bus_parameters import (
    PipeTargetEventBridgeEventBusParameters,
    PipeTargetEventBridgeEventBusParametersDict,
)
from .pipe_target_http_parameters import PipeTargetHttpParameters, PipeTargetHttpParametersDict
from .pipe_target_kinesis_stream_parameters import (
    PipeTargetKinesisStreamParameters,
    PipeTargetKinesisStreamParametersDict,
)
from .pipe_target_lambda_function_parameters import (
    PipeTargetLambdaFunctionParameters,
    PipeTargetLambdaFunctionParametersDict,
)
from .pipe_target_redshift_data_parameters import PipeTargetRedshiftDataParameters, PipeTargetRedshiftDataParametersDict
from .pipe_target_sage_maker_pipeline_parameters import (
    PipeTargetSageMakerPipelineParameters,
    PipeTargetSageMakerPipelineParametersDict,
)
from .pipe_target_sqs_queue_parameters import PipeTargetSqsQueueParameters, PipeTargetSqsQueueParametersDict
from .pipe_target_state_machine_parameters import PipeTargetStateMachineParameters, PipeTargetStateMachineParametersDict
from .pipe_target_timestream_parameters import PipeTargetTimestreamParameters, PipeTargetTimestreamParametersDict


class PipeTargetParameters(SdkBaseModel):
    input_template: Optional[str] = Field(default=UNSET, alias="InputTemplate")
    """Valid JSON text passed to the target. In this case, nothing from the event itself is passed to the target. For
    more information, see The JavaScript Object Notation (JSON) Data Interchange Format. To remove an input template,
    specify an empty string."""

    lambda_function_parameters: Optional[PipeTargetLambdaFunctionParameters] = Field(
        default=UNSET, alias="LambdaFunctionParameters"
    )
    step_function_state_machine_parameters: Optional[PipeTargetStateMachineParameters] = Field(
        default=UNSET, alias="StepFunctionStateMachineParameters"
    )
    kinesis_stream_parameters: Optional[PipeTargetKinesisStreamParameters] = Field(
        default=UNSET, alias="KinesisStreamParameters"
    )
    ecs_task_parameters: Optional[PipeTargetEcsTaskParameters] = Field(default=UNSET, alias="EcsTaskParameters")
    batch_job_parameters: Optional[PipeTargetBatchJobParameters] = Field(default=UNSET, alias="BatchJobParameters")
    sqs_queue_parameters: Optional[PipeTargetSqsQueueParameters] = Field(default=UNSET, alias="SqsQueueParameters")
    http_parameters: Optional[PipeTargetHttpParameters] = Field(default=UNSET, alias="HttpParameters")
    redshift_data_parameters: Optional[PipeTargetRedshiftDataParameters] = Field(
        default=UNSET, alias="RedshiftDataParameters"
    )
    sage_maker_pipeline_parameters: Optional[PipeTargetSageMakerPipelineParameters] = Field(
        default=UNSET, alias="SageMakerPipelineParameters"
    )
    event_bridge_event_bus_parameters: Optional[PipeTargetEventBridgeEventBusParameters] = Field(
        default=UNSET, alias="EventBridgeEventBusParameters"
    )
    cloud_watch_logs_parameters: Optional[PipeTargetCloudWatchLogsParameters] = Field(
        default=UNSET, alias="CloudWatchLogsParameters"
    )
    timestream_parameters: Optional[PipeTargetTimestreamParameters] = Field(default=UNSET, alias="TimestreamParameters")


class PipeTargetParametersDict(TypedDict):
    input_template: NotRequired[str]
    lambda_function_parameters: NotRequired[PipeTargetLambdaFunctionParametersDict]
    step_function_state_machine_parameters: NotRequired[PipeTargetStateMachineParametersDict]
    kinesis_stream_parameters: NotRequired[PipeTargetKinesisStreamParametersDict]
    ecs_task_parameters: NotRequired[PipeTargetEcsTaskParametersDict]
    batch_job_parameters: NotRequired[PipeTargetBatchJobParametersDict]
    sqs_queue_parameters: NotRequired[PipeTargetSqsQueueParametersDict]
    http_parameters: NotRequired[PipeTargetHttpParametersDict]
    redshift_data_parameters: NotRequired[PipeTargetRedshiftDataParametersDict]
    sage_maker_pipeline_parameters: NotRequired[PipeTargetSageMakerPipelineParametersDict]
    event_bridge_event_bus_parameters: NotRequired[PipeTargetEventBridgeEventBusParametersDict]
    cloud_watch_logs_parameters: NotRequired[PipeTargetCloudWatchLogsParametersDict]
    timestream_parameters: NotRequired[PipeTargetTimestreamParametersDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_criteria import FilterCriteria, FilterCriteriaDict
from .update_pipe_source_active_mq_broker_parameters import (
    UpdatePipeSourceActiveMqBrokerParameters,
    UpdatePipeSourceActiveMqBrokerParametersDict,
)
from .update_pipe_source_dynamo_db_stream_parameters import (
    UpdatePipeSourceDynamoDbStreamParameters,
    UpdatePipeSourceDynamoDbStreamParametersDict,
)
from .update_pipe_source_kinesis_stream_parameters import (
    UpdatePipeSourceKinesisStreamParameters,
    UpdatePipeSourceKinesisStreamParametersDict,
)
from .update_pipe_source_managed_streaming_kafka_parameters import (
    UpdatePipeSourceManagedStreamingKafkaParameters,
    UpdatePipeSourceManagedStreamingKafkaParametersDict,
)
from .update_pipe_source_rabbit_mq_broker_parameters import (
    UpdatePipeSourceRabbitMqBrokerParameters,
    UpdatePipeSourceRabbitMqBrokerParametersDict,
)
from .update_pipe_source_self_managed_kafka_parameters import (
    UpdatePipeSourceSelfManagedKafkaParameters,
    UpdatePipeSourceSelfManagedKafkaParametersDict,
)
from .update_pipe_source_sqs_queue_parameters import (
    UpdatePipeSourceSqsQueueParameters,
    UpdatePipeSourceSqsQueueParametersDict,
)


class UpdatePipeSourceParameters(SdkBaseModel):
    filter_criteria: Optional[FilterCriteria] = Field(default=UNSET, alias="FilterCriteria")
    kinesis_stream_parameters: Optional[UpdatePipeSourceKinesisStreamParameters] = Field(
        default=UNSET, alias="KinesisStreamParameters"
    )
    dynamo_db_stream_parameters: Optional[UpdatePipeSourceDynamoDbStreamParameters] = Field(
        default=UNSET, alias="DynamoDBStreamParameters"
    )
    sqs_queue_parameters: Optional[UpdatePipeSourceSqsQueueParameters] = Field(
        default=UNSET, alias="SqsQueueParameters"
    )
    active_mq_broker_parameters: Optional[UpdatePipeSourceActiveMqBrokerParameters] = Field(
        default=UNSET, alias="ActiveMQBrokerParameters"
    )
    rabbit_mq_broker_parameters: Optional[UpdatePipeSourceRabbitMqBrokerParameters] = Field(
        default=UNSET, alias="RabbitMQBrokerParameters"
    )
    managed_streaming_kafka_parameters: Optional[UpdatePipeSourceManagedStreamingKafkaParameters] = Field(
        default=UNSET, alias="ManagedStreamingKafkaParameters"
    )
    self_managed_kafka_parameters: Optional[UpdatePipeSourceSelfManagedKafkaParameters] = Field(
        default=UNSET, alias="SelfManagedKafkaParameters"
    )


class UpdatePipeSourceParametersDict(TypedDict):
    filter_criteria: NotRequired[FilterCriteriaDict]
    kinesis_stream_parameters: NotRequired[UpdatePipeSourceKinesisStreamParametersDict]
    dynamo_db_stream_parameters: NotRequired[UpdatePipeSourceDynamoDbStreamParametersDict]
    sqs_queue_parameters: NotRequired[UpdatePipeSourceSqsQueueParametersDict]
    active_mq_broker_parameters: NotRequired[UpdatePipeSourceActiveMqBrokerParametersDict]
    rabbit_mq_broker_parameters: NotRequired[UpdatePipeSourceRabbitMqBrokerParametersDict]
    managed_streaming_kafka_parameters: NotRequired[UpdatePipeSourceManagedStreamingKafkaParametersDict]
    self_managed_kafka_parameters: NotRequired[UpdatePipeSourceSelfManagedKafkaParametersDict]

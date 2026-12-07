from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter_criteria import FilterCriteria, FilterCriteriaDict
from .pipe_source_active_mq_broker_parameters import (
    PipeSourceActiveMqBrokerParameters,
    PipeSourceActiveMqBrokerParametersDict,
)
from .pipe_source_dynamo_db_stream_parameters import (
    PipeSourceDynamoDbStreamParameters,
    PipeSourceDynamoDbStreamParametersDict,
)
from .pipe_source_kinesis_stream_parameters import (
    PipeSourceKinesisStreamParameters,
    PipeSourceKinesisStreamParametersDict,
)
from .pipe_source_managed_streaming_kafka_parameters import (
    PipeSourceManagedStreamingKafkaParameters,
    PipeSourceManagedStreamingKafkaParametersDict,
)
from .pipe_source_rabbit_mq_broker_parameters import (
    PipeSourceRabbitMqBrokerParameters,
    PipeSourceRabbitMqBrokerParametersDict,
)
from .pipe_source_self_managed_kafka_parameters import (
    PipeSourceSelfManagedKafkaParameters,
    PipeSourceSelfManagedKafkaParametersDict,
)
from .pipe_source_sqs_queue_parameters import PipeSourceSqsQueueParameters, PipeSourceSqsQueueParametersDict


class PipeSourceParameters(SdkBaseModel):
    filter_criteria: Optional[FilterCriteria] = Field(default=UNSET, alias="FilterCriteria")
    kinesis_stream_parameters: Optional[PipeSourceKinesisStreamParameters] = Field(
        default=UNSET, alias="KinesisStreamParameters"
    )
    dynamo_db_stream_parameters: Optional[PipeSourceDynamoDbStreamParameters] = Field(
        default=UNSET, alias="DynamoDBStreamParameters"
    )
    sqs_queue_parameters: Optional[PipeSourceSqsQueueParameters] = Field(default=UNSET, alias="SqsQueueParameters")
    active_mq_broker_parameters: Optional[PipeSourceActiveMqBrokerParameters] = Field(
        default=UNSET, alias="ActiveMQBrokerParameters"
    )
    rabbit_mq_broker_parameters: Optional[PipeSourceRabbitMqBrokerParameters] = Field(
        default=UNSET, alias="RabbitMQBrokerParameters"
    )
    managed_streaming_kafka_parameters: Optional[PipeSourceManagedStreamingKafkaParameters] = Field(
        default=UNSET, alias="ManagedStreamingKafkaParameters"
    )
    self_managed_kafka_parameters: Optional[PipeSourceSelfManagedKafkaParameters] = Field(
        default=UNSET, alias="SelfManagedKafkaParameters"
    )


class PipeSourceParametersDict(TypedDict):
    filter_criteria: NotRequired[FilterCriteriaDict]
    kinesis_stream_parameters: NotRequired[PipeSourceKinesisStreamParametersDict]
    dynamo_db_stream_parameters: NotRequired[PipeSourceDynamoDbStreamParametersDict]
    sqs_queue_parameters: NotRequired[PipeSourceSqsQueueParametersDict]
    active_mq_broker_parameters: NotRequired[PipeSourceActiveMqBrokerParametersDict]
    rabbit_mq_broker_parameters: NotRequired[PipeSourceRabbitMqBrokerParametersDict]
    managed_streaming_kafka_parameters: NotRequired[PipeSourceManagedStreamingKafkaParametersDict]
    self_managed_kafka_parameters: NotRequired[PipeSourceSelfManagedKafkaParametersDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipeTargetSqsQueueParameters(SdkBaseModel):
    message_group_id: Optional[str] = Field(default=UNSET, alias="MessageGroupId")
    """The FIFO message group ID to use as the target."""

    message_deduplication_id: Optional[str] = Field(default=UNSET, alias="MessageDeduplicationId")
    """This parameter applies only to FIFO (first-in-first-out) queues. The token used for deduplication of sent
    messages."""


class PipeTargetSqsQueueParametersDict(TypedDict):
    message_group_id: NotRequired[str]
    message_deduplication_id: NotRequired[str]

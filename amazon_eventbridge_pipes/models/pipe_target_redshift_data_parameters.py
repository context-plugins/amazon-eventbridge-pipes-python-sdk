from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PipeTargetRedshiftDataParameters(SdkBaseModel):
    secret_manager_arn: Optional[str] = Field(default=UNSET, alias="SecretManagerArn")
    """The name or ARN of the secret that enables access to the database. Required when authenticating using Secrets
    Manager."""

    database: str = Field(alias="Database")
    """The name of the database. Required when authenticating using temporary credentials."""

    db_user: Optional[str] = Field(default=UNSET, alias="DbUser")
    """The database user name. Required when authenticating using temporary credentials."""

    statement_name: Optional[str] = Field(default=UNSET, alias="StatementName")
    """The name of the SQL statement. You can name the SQL statement when you create it to identify the query."""

    with_event: Optional[bool] = Field(default=UNSET, alias="WithEvent")
    """Indicates whether to send an event back to EventBridge after the SQL statement runs."""

    sqls: list[str] = Field(alias="Sqls")
    """The SQL statement text to run."""


class PipeTargetRedshiftDataParametersDict(TypedDict):
    secret_manager_arn: NotRequired[str]
    database: str
    db_user: NotRequired[str]
    statement_name: NotRequired[str]
    with_event: NotRequired[bool]
    sqls: list[str]

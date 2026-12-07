from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SelfManagedKafkaAccessConfigurationCredentials(SdkBaseModel):
    """Exactly one member is set."""

    basic_auth: Optional[str] = Field(default=UNSET, alias="BasicAuth")
    """The ARN of the Secrets Manager secret."""

    sasl_scram512_auth: Optional[str] = Field(default=UNSET, alias="SaslScram512Auth")
    """The ARN of the Secrets Manager secret."""

    sasl_scram256_auth: Optional[str] = Field(default=UNSET, alias="SaslScram256Auth")
    """The ARN of the Secrets Manager secret."""

    client_certificate_tls_auth: Optional[str] = Field(default=UNSET, alias="ClientCertificateTlsAuth")
    """The ARN of the Secrets Manager secret."""


class SelfManagedKafkaAccessConfigurationCredentialsDict(TypedDict):
    basic_auth: NotRequired[str]
    sasl_scram512_auth: NotRequired[str]
    sasl_scram256_auth: NotRequired[str]
    client_certificate_tls_auth: NotRequired[str]

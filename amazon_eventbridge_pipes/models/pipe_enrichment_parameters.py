from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pipe_enrichment_http_parameters import PipeEnrichmentHttpParameters, PipeEnrichmentHttpParametersDict


class PipeEnrichmentParameters(SdkBaseModel):
    input_template: Optional[str] = Field(default=UNSET, alias="InputTemplate")
    """Valid JSON text passed to the enrichment. In this case, nothing from the event itself is passed to the
    enrichment. For more information, see The JavaScript Object Notation (JSON) Data Interchange Format. To remove an
    input template, specify an empty string."""

    http_parameters: Optional[PipeEnrichmentHttpParameters] = Field(default=UNSET, alias="HttpParameters")


class PipeEnrichmentParametersDict(TypedDict):
    input_template: NotRequired[str]
    http_parameters: NotRequired[PipeEnrichmentHttpParametersDict]

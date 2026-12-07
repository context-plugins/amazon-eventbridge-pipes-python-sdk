from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_exception import InternalException
from ..models.not_found_exception import NotFoundException
from ..models.throttling_exception import ThrottlingException
from ..models.validation_exception import ValidationException

DescribePipeErrorBody: TypeAlias = (
    ValidationException | NotFoundException | ThrottlingException | InternalException | RawError
)


@dataclass(frozen=True, slots=True)
class _DescribePipeError:
    def map(self, status_code: int, content: bytes) -> DescribePipeErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 404:
                return decode_json[NotFoundException](content)
            case 429:
                return decode_json[ThrottlingException](content)
            case 500:
                return decode_json[InternalException](content)
            case _:
                return RawError(status_code, content)


describe_pipe_error_mapper: Final[ErrorMapper[DescribePipeErrorBody]] = _DescribePipeError()

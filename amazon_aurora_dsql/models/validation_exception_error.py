from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class ValidationExceptionError(SdkBaseModel):
    message: str
    reason: ReasonOrStr
    """The reason for the validation exception."""

    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """A list of fields that didn't validate."""


class ValidationExceptionErrorDict(TypedDict):
    message: str
    reason: ReasonOrStr
    field_list: NotRequired[list[ValidationExceptionFieldDict]]

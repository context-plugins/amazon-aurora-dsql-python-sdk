from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str
    """The name of the field."""

    message: str
    """A message describing why this field failed validation."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str

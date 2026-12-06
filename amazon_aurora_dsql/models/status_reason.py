from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.error import ErrorOrStr


class StatusReason(SdkBaseModel):
    error: ErrorOrStr
    """The error code for the stream failure."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the status was updated."""


class StatusReasonDict(TypedDict):
    error: ErrorOrStr
    updated_at: str

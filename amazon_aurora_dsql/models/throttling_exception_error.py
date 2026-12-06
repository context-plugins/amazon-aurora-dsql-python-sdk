from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str
    """The message that the request was denied due to request throttling."""

    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """The request exceeds a service quota."""

    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """The request exceeds a request rate quota."""

    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The request exceeds a request rate quota. Retry after seconds."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
    service_code: NotRequired[str]
    quota_code: NotRequired[str]
    retry_after_seconds: NotRequired[int]

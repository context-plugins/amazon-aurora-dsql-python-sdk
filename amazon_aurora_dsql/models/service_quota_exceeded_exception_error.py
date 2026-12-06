from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    """The service exception for exceeding a quota."""

    resource_id: str = Field(alias="resourceId")
    """The resource ID exceeds a quota."""

    resource_type: str = Field(alias="resourceType")
    """The resource type exceeds a quota."""

    service_code: str = Field(alias="serviceCode")
    """The request exceeds a service quota."""

    quota_code: str = Field(alias="quotaCode")
    """The service exceeds a quota."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
    service_code: str
    quota_code: str

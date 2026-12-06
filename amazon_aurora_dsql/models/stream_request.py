from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_definition import TargetDefinition, TargetDefinitionDict


class StreamRequest(SdkBaseModel):
    target_definition: TargetDefinition = Field(alias="targetDefinition")
    """Exactly one member is set."""

    ordering: Literal["UNORDERED"] = "UNORDERED"
    """The ordering mode for the stream. Determines how change events are ordered when delivered to the target."""

    format: Literal["JSON"] = "JSON"
    """The format of the stream records."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of key and value pairs to use to tag your stream."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency
    ensures that an API request completes only once. With an idempotent request, if the original request completes
    successfully, the subsequent retries with the same client token return the result from the original successful
    request and they have no additional effect. If you don't specify a client token, the Amazon Web Services SDK
    automatically generates one."""


class StreamRequestDict(TypedDict):
    target_definition: TargetDefinitionDict
    ordering: Literal["UNORDERED"]
    format: Literal["JSON"]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]

from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_get_stream_output import StatusGetStreamOutputOrStr
from .status_reason import StatusReason, StatusReasonDict
from .target_definition import TargetDefinition, TargetDefinitionDict


class GetStreamOutput(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The ID of the cluster for the retrieved stream."""

    stream_identifier: str = Field(alias="streamIdentifier")
    """The ID of the retrieved stream."""

    arn: str
    """The ARN of the retrieved stream."""

    status: StatusGetStreamOutputOrStr
    """The current status of the retrieved stream."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time when the stream was created."""

    ordering: Literal["UNORDERED"] = "UNORDERED"
    """The ordering mode of the stream."""

    format: Literal["JSON"] = "JSON"
    """The format of the stream records."""

    target_definition: Optional[TargetDefinition] = Field(default=UNSET, alias="targetDefinition")
    """Exactly one member is set."""

    status_reason: Optional[StatusReason] = Field(default=UNSET, alias="statusReason")
    tags: Optional[dict[str, str]] = UNSET
    """A map of tags associated with the stream."""


class GetStreamOutputDict(TypedDict):
    cluster_identifier: str
    stream_identifier: str
    arn: str
    status: StatusGetStreamOutputOrStr
    creation_time: RFC3339DateTime
    ordering: Literal["UNORDERED"]
    format: Literal["JSON"]
    target_definition: NotRequired[TargetDefinitionDict]
    status_reason: NotRequired[StatusReasonDict]
    tags: NotRequired[dict[str, str]]

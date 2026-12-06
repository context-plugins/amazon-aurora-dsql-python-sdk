from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_delete_stream_output import StatusDeleteStreamOutputOrStr


class DeleteStreamOutput(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The ID of the cluster for the deleted stream."""

    stream_identifier: str = Field(alias="streamIdentifier")
    """The ID of the deleted stream."""

    arn: str
    """The ARN of the deleted stream."""

    status: StatusDeleteStreamOutputOrStr
    """The status of the stream."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time when the stream was created."""


class DeleteStreamOutputDict(TypedDict):
    cluster_identifier: str
    stream_identifier: str
    arn: str
    status: StatusDeleteStreamOutputOrStr
    creation_time: RFC3339DateTime

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_stream_summary import StatusStreamSummaryOrStr


class StreamSummary(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The ID of the cluster."""

    stream_identifier: str = Field(alias="streamIdentifier")
    """The ID of the stream."""

    arn: str
    """The ARN of the stream."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The timestamp when the stream was created."""

    status: StatusStreamSummaryOrStr
    """The current status of the stream."""


class StreamSummaryDict(TypedDict):
    cluster_identifier: str
    stream_identifier: str
    arn: str
    creation_time: RFC3339DateTime
    status: StatusStreamSummaryOrStr

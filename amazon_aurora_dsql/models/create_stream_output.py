from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_aurora_dsql_stream_api import StatusAmazonAuroraDsqlStreamApiOrStr


class CreateStreamOutput(SdkBaseModel):
    cluster_identifier: str = Field(alias="clusterIdentifier")
    """The ID of the cluster for the created stream."""

    stream_identifier: str = Field(alias="streamIdentifier")
    """The ID of the created stream."""

    arn: str
    """The ARN of the created stream."""

    status: StatusAmazonAuroraDsqlStreamApiOrStr
    """The status of the created stream."""

    creation_time: RFC3339DateTime = Field(alias="creationTime")
    """The time when created the stream."""

    ordering: Literal["UNORDERED"] = "UNORDERED"
    """The ordering mode of the created stream."""

    format: Literal["JSON"] = "JSON"
    """The format of the created stream records."""


class CreateStreamOutputDict(TypedDict):
    cluster_identifier: str
    stream_identifier: str
    arn: str
    status: StatusAmazonAuroraDsqlStreamApiOrStr
    creation_time: RFC3339DateTime
    ordering: Literal["UNORDERED"]
    format: Literal["JSON"]

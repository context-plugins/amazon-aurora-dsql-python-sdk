from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stream_summary import StreamSummary, StreamSummaryDict


class ListStreamsOutput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token
    for each page. To retrieve the next page, make the call again using the returned token."""

    streams: list[StreamSummary]
    """An array of the returned streams."""


class ListStreamsOutputDict(TypedDict):
    next_token: NotRequired[str]
    streams: list[StreamSummaryDict]

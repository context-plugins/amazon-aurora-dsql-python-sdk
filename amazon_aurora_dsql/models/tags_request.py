from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """A map of key and value pairs to use to tag your resource."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]

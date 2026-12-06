from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceOutput(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """A map of key and value pairs that you used to tag your resource."""


class ListTagsForResourceOutputDict(TypedDict):
    tags: NotRequired[dict[str, str]]

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class KinesisTargetDefinition(SdkBaseModel):
    stream_arn: str = Field(alias="streamArn")
    """The ARN of the Kinesis stream."""

    role_arn: str = Field(alias="roleArn")
    """The ARN of the IAM role that grants permission to write to the Kinesis stream. This can be a standard role
    (arn:aws:iam::account-id:role/role-name) or a role with a path prefix
    (arn:aws:iam::account-id:role/service-role/role-name), such as roles auto-created by the console."""


class KinesisTargetDefinitionDict(TypedDict):
    stream_arn: str
    role_arn: str

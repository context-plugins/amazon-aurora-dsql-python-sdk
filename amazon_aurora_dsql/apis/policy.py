from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_cluster_policy_error import DeleteClusterPolicyErrorBody, delete_cluster_policy_error_mapper
from ..errors.get_cluster_policy_error import GetClusterPolicyErrorBody, get_cluster_policy_error_mapper
from ..errors.put_cluster_policy_error import PutClusterPolicyErrorBody, put_cluster_policy_error_mapper
from ..models.cluster_policy_request import ClusterPolicyRequest, ClusterPolicyRequestDict
from ..models.delete_cluster_policy_output import DeleteClusterPolicyOutput
from ..models.get_cluster_policy_output import GetClusterPolicyOutput
from ..models.put_cluster_policy_output import PutClusterPolicyOutput
from ..server.server import Server


class Policy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PolicyWithRawResponse(client, server, auth)

    def delete_cluster_policy(
        self,
        identifier: str,
        *,
        expected_policy_version: str | None = None,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteClusterPolicyOutput:
        """Deletes the resource-based policy attached to a cluster. This removes all access permissions defined by the
        policy, reverting to default access controls.

        Args:
            identifier: Value sent with the request.
            expected_policy_version: The expected version of the policy to delete. This parameter ensures that you're
                deleting the correct version of the policy and helps prevent accidental deletions.
            client_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException; ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_cluster_policy(
                identifier,
                expected_policy_version=expected_policy_version,
                client_token=client_token,
                request_options=request_options,
            ),
        )

    def get_cluster_policy(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetClusterPolicyOutput:
        """Retrieves the resource-based policy document attached to a cluster. This policy defines the access
        permissions and conditions for the cluster.

        Args:
            identifier: The ID of the cluster to retrieve the policy from.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException; ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_cluster_policy(identifier, request_options=request_options))

    def put_cluster_policy(
        self,
        identifier: str,
        *,
        body: ClusterPolicyRequest | ClusterPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutClusterPolicyOutput:
        """Attaches a resource-based policy to a cluster. This policy defines access permissions and conditions for the
        cluster, allowing you to control which principals can perform actions on the cluster.

        Args:
            identifier: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException; ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.put_cluster_policy(identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> PolicyWithRawResponse:
        return self._with_raw_response


class AsyncPolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPolicyWithRawResponse(client, server, auth)

    async def delete_cluster_policy(
        self,
        identifier: str,
        *,
        expected_policy_version: str | None = None,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteClusterPolicyOutput:
        """Deletes the resource-based policy attached to a cluster. This removes all access permissions defined by the
        policy, reverting to default access controls.

        Args:
            identifier: Value sent with the request.
            expected_policy_version: The expected version of the policy to delete. This parameter ensures that you're
                deleting the correct version of the policy and helps prevent accidental deletions.
            client_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException; ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_cluster_policy(
                identifier,
                expected_policy_version=expected_policy_version,
                client_token=client_token,
                request_options=request_options,
            ),
        )

    async def get_cluster_policy(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetClusterPolicyOutput:
        """Retrieves the resource-based policy document attached to a cluster. This policy defines the access
        permissions and conditions for the cluster.

        Args:
            identifier: The ID of the cluster to retrieve the policy from.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException; ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_cluster_policy(identifier, request_options=request_options))

    async def put_cluster_policy(
        self,
        identifier: str,
        *,
        body: ClusterPolicyRequest | ClusterPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutClusterPolicyOutput:
        """Attaches a resource-based policy to a cluster. This policy defines access permissions and conditions for the
        cluster, allowing you to control which principals can perform actions on the cluster.

        Args:
            identifier: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException; ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``ValidationException |
                AccessDeniedException | ResourceNotFoundException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.put_cluster_policy(identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPolicyWithRawResponse:
        return self._with_raw_response


class PolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_cluster_policy(
        self,
        identifier: str,
        *,
        expected_policy_version: str | None = None,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteClusterPolicyOutput, DeleteClusterPolicyErrorBody]:
        """Deletes the resource-based policy attached to a cluster. This removes all access permissions defined by the
        policy, reverting to default access controls.

        Args:
            identifier: Value sent with the request.
            expected_policy_version: The expected version of the policy to delete. This parameter ensures that you're
                deleting the correct version of the policy and helps prevent accidental deletions.
            client_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/cluster/{identifier}/policy"),
            path_params=[param[str]("identifier", identifier)],
            query_params=[
                param[str | None]("expected-policy-version", expected_policy_version),
                param[str | None]("client-token", client_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteClusterPolicyOutput],
            error_mapper=delete_cluster_policy_error_mapper,
            request_options=request_options,
        )

    def get_cluster_policy(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetClusterPolicyOutput, GetClusterPolicyErrorBody]:
        """Retrieves the resource-based policy document attached to a cluster. This policy defines the access
        permissions and conditions for the cluster.

        Args:
            identifier: The ID of the cluster to retrieve the policy from.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/cluster/{identifier}/policy"),
            path_params=[param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetClusterPolicyOutput],
            error_mapper=get_cluster_policy_error_mapper,
            request_options=request_options,
        )

    def put_cluster_policy(
        self,
        identifier: str,
        *,
        body: ClusterPolicyRequest | ClusterPolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutClusterPolicyOutput, PutClusterPolicyErrorBody]:
        """Attaches a resource-based policy to a cluster. This policy defines access permissions and conditions for the
        cluster, allowing you to control which principals can perform actions on the cluster.

        Args:
            identifier: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cluster/{identifier}/policy"),
            path_params=[param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterPolicyRequest | ClusterPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutClusterPolicyOutput],
            error_mapper=put_cluster_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_cluster_policy(
        self,
        identifier: str,
        *,
        expected_policy_version: str | None = None,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteClusterPolicyOutput, DeleteClusterPolicyErrorBody]:
        """Deletes the resource-based policy attached to a cluster. This removes all access permissions defined by the
        policy, reverting to default access controls.

        Args:
            identifier: Value sent with the request.
            expected_policy_version: The expected version of the policy to delete. This parameter ensures that you're
                deleting the correct version of the policy and helps prevent accidental deletions.
            client_token: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/cluster/{identifier}/policy"),
            path_params=[param[str]("identifier", identifier)],
            query_params=[
                param[str | None]("expected-policy-version", expected_policy_version),
                param[str | None]("client-token", client_token),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteClusterPolicyOutput],
            error_mapper=delete_cluster_policy_error_mapper,
            request_options=request_options,
        )

    async def get_cluster_policy(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetClusterPolicyOutput, GetClusterPolicyErrorBody]:
        """Retrieves the resource-based policy document attached to a cluster. This policy defines the access
        permissions and conditions for the cluster.

        Args:
            identifier: The ID of the cluster to retrieve the policy from.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/cluster/{identifier}/policy"),
            path_params=[param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetClusterPolicyOutput],
            error_mapper=get_cluster_policy_error_mapper,
            request_options=request_options,
        )

    async def put_cluster_policy(
        self,
        identifier: str,
        *,
        body: ClusterPolicyRequest | ClusterPolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutClusterPolicyOutput, PutClusterPolicyErrorBody]:
        """Attaches a resource-based policy to a cluster. This policy defines access permissions and conditions for the
        cluster, allowing you to control which principals can perform actions on the cluster.

        Args:
            identifier: Value sent with the request.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cluster/{identifier}/policy"),
            path_params=[param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterPolicyRequest | ClusterPolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutClusterPolicyOutput],
            error_mapper=put_cluster_policy_error_mapper,
            request_options=request_options,
        )

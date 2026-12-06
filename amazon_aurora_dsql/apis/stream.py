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
from ..errors.create_stream_error import CreateStreamErrorBody, create_stream_error_mapper
from ..errors.delete_stream_error import DeleteStreamErrorBody, delete_stream_error_mapper
from ..errors.get_stream_error import GetStreamErrorBody, get_stream_error_mapper
from ..errors.list_streams_error import ListStreamsErrorBody, list_streams_error_mapper
from ..models.create_stream_output import CreateStreamOutput
from ..models.delete_stream_output import DeleteStreamOutput
from ..models.get_stream_output import GetStreamOutput
from ..models.list_streams_output import ListStreamsOutput
from ..models.stream_request import StreamRequest, StreamRequestDict
from ..server.server import Server


class Stream:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StreamWithRawResponse(client, server, auth)

    def create_stream(
        self,
        cluster_identifier: str,
        *,
        body: StreamRequest | StreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateStreamOutput:
        """Creates a new change data capture (CDC) stream for a cluster. The stream captures database changes and
        delivers them to the specified target destination. Required permissions dsql:CreateStream Permission to create a
        new stream. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id iam:PassRole Permission to pass the IAM
        role specified in the target definition to the service. Resources: ARN of the IAM role specified in
        targetDefinition.kinesis.roleArn kms:Decrypt Required when the cluster uses a customer managed KMS key (CMK).
        Permission to decrypt data using the cluster's CMK. Resources: ARN of the KMS key used by the cluster

        Args:
            cluster_identifier: The ID of the cluster for which to create the stream.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException;
                ValidationException AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.create_stream(cluster_identifier, body=body, request_options=request_options)
        )

    def delete_stream(
        self,
        cluster_identifier: str,
        stream_identifier: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteStreamOutput:
        """Deletes a stream from a cluster.

        Args:
            cluster_identifier: The ID of the cluster containing the stream to delete.
            stream_identifier: The ID of the stream to delete.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                Idempotency ensures that an API request completes only once. With an idempotent request, if the original
                request completes successfully, the subsequent retries with the same client token return the result from
                the original successful request and they have no additional effect. If you don't specify a client token,
                the Amazon Web Services SDK automatically generates one.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException AccessDeniedException InternalServerException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_stream(
                cluster_identifier, stream_identifier, client_token=client_token, request_options=request_options
            ),
        )

    def get_stream(
        self, cluster_identifier: str, stream_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetStreamOutput:
        """Retrieves information about a stream.

        Args:
            cluster_identifier: The ID of the cluster containing the stream to retrieve.
            stream_identifier: The ID of the stream to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_stream(cluster_identifier, stream_identifier, request_options=request_options)
        )

    def list_streams(
        self,
        cluster_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListStreamsOutput:
        """Retrieves information about a list of streams for a cluster.

        Args:
            cluster_identifier: The ID of the cluster for which to list streams.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to display the next page of results. Default: 10.
            next_token: If your initial ListStreams operation returns a nextToken, you can include the returned
                nextToken in following ListStreams operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_streams(
                cluster_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> StreamWithRawResponse:
        return self._with_raw_response


class AsyncStream:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStreamWithRawResponse(client, server, auth)

    async def create_stream(
        self,
        cluster_identifier: str,
        *,
        body: StreamRequest | StreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateStreamOutput:
        """Creates a new change data capture (CDC) stream for a cluster. The stream captures database changes and
        delivers them to the specified target destination. Required permissions dsql:CreateStream Permission to create a
        new stream. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id iam:PassRole Permission to pass the IAM
        role specified in the target definition to the service. Resources: ARN of the IAM role specified in
        targetDefinition.kinesis.roleArn kms:Decrypt Required when the cluster uses a customer managed KMS key (CMK).
        Permission to decrypt data using the cluster's CMK. Resources: ARN of the KMS key used by the cluster

        Args:
            cluster_identifier: The ID of the cluster for which to create the stream.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException;
                ValidationException AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``ValidationException | ServiceQuotaExceededException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.create_stream(cluster_identifier, body=body, request_options=request_options)
        )

    async def delete_stream(
        self,
        cluster_identifier: str,
        stream_identifier: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteStreamOutput:
        """Deletes a stream from a cluster.

        Args:
            cluster_identifier: The ID of the cluster containing the stream to delete.
            stream_identifier: The ID of the stream to delete.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                Idempotency ensures that an API request completes only once. With an idempotent request, if the original
                request completes successfully, the subsequent retries with the same client token return the result from
                the original successful request and they have no additional effect. If you don't specify a client token,
                the Amazon Web Services SDK automatically generates one.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException AccessDeniedException InternalServerException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_stream(
                cluster_identifier, stream_identifier, client_token=client_token, request_options=request_options
            ),
        )

    async def get_stream(
        self,
        cluster_identifier: str,
        stream_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetStreamOutput:
        """Retrieves information about a stream.

        Args:
            cluster_identifier: The ID of the cluster containing the stream to retrieve.
            stream_identifier: The ID of the stream to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_stream(
                cluster_identifier, stream_identifier, request_options=request_options
            ),
        )

    async def list_streams(
        self,
        cluster_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListStreamsOutput:
        """Retrieves information about a list of streams for a cluster.

        Args:
            cluster_identifier: The ID of the cluster for which to list streams.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to display the next page of results. Default: 10.
            next_token: If your initial ListStreams operation returns a nextToken, you can include the returned
                nextToken in following ListStreams operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_streams(
                cluster_identifier, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncStreamWithRawResponse:
        return self._with_raw_response


class StreamWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_stream(
        self,
        cluster_identifier: str,
        *,
        body: StreamRequest | StreamRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamOutput, CreateStreamErrorBody]:
        """Creates a new change data capture (CDC) stream for a cluster. The stream captures database changes and
        delivers them to the specified target destination. Required permissions dsql:CreateStream Permission to create a
        new stream. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id iam:PassRole Permission to pass the IAM
        role specified in the target definition to the service. Resources: ARN of the IAM role specified in
        targetDefinition.kinesis.roleArn kms:Decrypt Required when the cluster uses a customer managed KMS key (CMK).
        Permission to decrypt data using the cluster's CMK. Resources: ARN of the KMS key used by the cluster

        Args:
            cluster_identifier: The ID of the cluster for which to create the stream.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/stream/{clusterIdentifier}"),
            path_params=[param[str]("clusterIdentifier", cluster_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamRequest | StreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateStreamOutput],
            error_mapper=create_stream_error_mapper,
            request_options=request_options,
        )

    def delete_stream(
        self,
        cluster_identifier: str,
        stream_identifier: str,
        *,
        client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteStreamOutput, DeleteStreamErrorBody]:
        """Deletes a stream from a cluster.

        Args:
            cluster_identifier: The ID of the cluster containing the stream to delete.
            stream_identifier: The ID of the stream to delete.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                Idempotency ensures that an API request completes only once. With an idempotent request, if the original
                request completes successfully, the subsequent retries with the same client token return the result from
                the original successful request and they have no additional effect. If you don't specify a client token,
                the Amazon Web Services SDK automatically generates one.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/stream/{clusterIdentifier}/{streamIdentifier}"),
            path_params=[
                param[str]("clusterIdentifier", cluster_identifier),
                param[str]("streamIdentifier", stream_identifier),
            ],
            query_params=[param[str | None]("client-token", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteStreamOutput],
            error_mapper=delete_stream_error_mapper,
            request_options=request_options,
        )

    def get_stream(
        self, cluster_identifier: str, stream_identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetStreamOutput, GetStreamErrorBody]:
        """Retrieves information about a stream.

        Args:
            cluster_identifier: The ID of the cluster containing the stream to retrieve.
            stream_identifier: The ID of the stream to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/stream/{clusterIdentifier}/{streamIdentifier}"),
            path_params=[
                param[str]("clusterIdentifier", cluster_identifier),
                param[str]("streamIdentifier", stream_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetStreamOutput],
            error_mapper=get_stream_error_mapper,
            request_options=request_options,
        )

    def list_streams(
        self,
        cluster_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamsOutput, ListStreamsErrorBody]:
        """Retrieves information about a list of streams for a cluster.

        Args:
            cluster_identifier: The ID of the cluster for which to list streams.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to display the next page of results. Default: 10.
            next_token: If your initial ListStreams operation returns a nextToken, you can include the returned
                nextToken in following ListStreams operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/stream/{clusterIdentifier}"),
            path_params=[param[str]("clusterIdentifier", cluster_identifier)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListStreamsOutput],
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )


class AsyncStreamWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_stream(
        self,
        cluster_identifier: str,
        *,
        body: StreamRequest | StreamRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateStreamOutput, CreateStreamErrorBody]:
        """Creates a new change data capture (CDC) stream for a cluster. The stream captures database changes and
        delivers them to the specified target destination. Required permissions dsql:CreateStream Permission to create a
        new stream. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id iam:PassRole Permission to pass the IAM
        role specified in the target definition to the service. Resources: ARN of the IAM role specified in
        targetDefinition.kinesis.roleArn kms:Decrypt Required when the cluster uses a customer managed KMS key (CMK).
        Permission to decrypt data using the cluster's CMK. Resources: ARN of the KMS key used by the cluster

        Args:
            cluster_identifier: The ID of the cluster for which to create the stream.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/stream/{clusterIdentifier}"),
            path_params=[param[str]("clusterIdentifier", cluster_identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StreamRequest | StreamRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateStreamOutput],
            error_mapper=create_stream_error_mapper,
            request_options=request_options,
        )

    async def delete_stream(
        self,
        cluster_identifier: str,
        stream_identifier: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteStreamOutput, DeleteStreamErrorBody]:
        """Deletes a stream from a cluster.

        Args:
            cluster_identifier: The ID of the cluster containing the stream to delete.
            stream_identifier: The ID of the stream to delete.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                Idempotency ensures that an API request completes only once. With an idempotent request, if the original
                request completes successfully, the subsequent retries with the same client token return the result from
                the original successful request and they have no additional effect. If you don't specify a client token,
                the Amazon Web Services SDK automatically generates one.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/stream/{clusterIdentifier}/{streamIdentifier}"),
            path_params=[
                param[str]("clusterIdentifier", cluster_identifier),
                param[str]("streamIdentifier", stream_identifier),
            ],
            query_params=[param[str | None]("client-token", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteStreamOutput],
            error_mapper=delete_stream_error_mapper,
            request_options=request_options,
        )

    async def get_stream(
        self,
        cluster_identifier: str,
        stream_identifier: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetStreamOutput, GetStreamErrorBody]:
        """Retrieves information about a stream.

        Args:
            cluster_identifier: The ID of the cluster containing the stream to retrieve.
            stream_identifier: The ID of the stream to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/stream/{clusterIdentifier}/{streamIdentifier}"),
            path_params=[
                param[str]("clusterIdentifier", cluster_identifier),
                param[str]("streamIdentifier", stream_identifier),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetStreamOutput],
            error_mapper=get_stream_error_mapper,
            request_options=request_options,
        )

    async def list_streams(
        self,
        cluster_identifier: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListStreamsOutput, ListStreamsErrorBody]:
        """Retrieves information about a list of streams for a cluster.

        Args:
            cluster_identifier: The ID of the cluster for which to list streams.
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to display the next page of results. Default: 10.
            next_token: If your initial ListStreams operation returns a nextToken, you can include the returned
                nextToken in following ListStreams operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/stream/{clusterIdentifier}"),
            path_params=[param[str]("clusterIdentifier", cluster_identifier)],
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListStreamsOutput],
            error_mapper=list_streams_error_mapper,
            request_options=request_options,
        )

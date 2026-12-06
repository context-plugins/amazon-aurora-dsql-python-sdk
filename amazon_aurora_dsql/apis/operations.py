from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_vpc_endpoint_service_name_error import (
    GetVpcEndpointServiceNameErrorBody,
    get_vpc_endpoint_service_name_error_mapper,
)
from ..models.get_vpc_endpoint_service_name_output import GetVpcEndpointServiceNameOutput
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def get_vpc_endpoint_service_name(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetVpcEndpointServiceNameOutput:
        """Retrieves the VPC endpoint service name.

        Args:
            identifier: The ID of the cluster to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException; InternalServerException ResourceNotFoundException ThrottlingException;
                ThrottlingException ValidationException; ValidationException AccessDeniedException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_vpc_endpoint_service_name(identifier, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def get_vpc_endpoint_service_name(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetVpcEndpointServiceNameOutput:
        """Retrieves the VPC endpoint service name.

        Args:
            identifier: The ID of the cluster to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException; InternalServerException ResourceNotFoundException ThrottlingException;
                ThrottlingException ValidationException; ValidationException AccessDeniedException ``error`` is
                ``ValidationException | AccessDeniedException | ResourceNotFoundException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_vpc_endpoint_service_name(identifier, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_vpc_endpoint_service_name(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetVpcEndpointServiceNameOutput, GetVpcEndpointServiceNameErrorBody]:
        """Retrieves the VPC endpoint service name.

        Args:
            identifier: The ID of the cluster to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/clusters/{identifier}/vpc-endpoint-service-name"),
            path_params=[param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetVpcEndpointServiceNameOutput],
            error_mapper=get_vpc_endpoint_service_name_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_vpc_endpoint_service_name(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetVpcEndpointServiceNameOutput, GetVpcEndpointServiceNameErrorBody]:
        """Retrieves the VPC endpoint service name.

        Args:
            identifier: The ID of the cluster to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/clusters/{identifier}/vpc-endpoint-service-name"),
            path_params=[param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetVpcEndpointServiceNameOutput],
            error_mapper=get_vpc_endpoint_service_name_error_mapper,
            request_options=request_options,
        )

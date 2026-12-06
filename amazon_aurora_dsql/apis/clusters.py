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
from ..errors.create_cluster_error import CreateClusterErrorBody, create_cluster_error_mapper
from ..errors.delete_cluster_error import DeleteClusterErrorBody, delete_cluster_error_mapper
from ..errors.get_cluster_error import GetClusterErrorBody, get_cluster_error_mapper
from ..errors.list_clusters_error import ListClustersErrorBody, list_clusters_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_cluster_error import UpdateClusterErrorBody, update_cluster_error_mapper
from ..models.cluster_request import ClusterRequest, ClusterRequestDict
from ..models.cluster_request_update_cluster import ClusterRequestUpdateCluster, ClusterRequestUpdateClusterDict
from ..models.create_cluster_output import CreateClusterOutput
from ..models.delete_cluster_output import DeleteClusterOutput
from ..models.get_cluster_output import GetClusterOutput
from ..models.list_clusters_output import ListClustersOutput
from ..models.list_tags_for_resource_output import ListTagsForResourceOutput
from ..models.tags_request import TagsRequest, TagsRequestDict
from ..models.update_cluster_output import UpdateClusterOutput
from ..server.server import Server


class Clusters:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ClustersWithRawResponse(client, server, auth)

    def create_cluster(
        self,
        *,
        body: ClusterRequest | ClusterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateClusterOutput:
        """The CreateCluster API allows you to create both single-Region clusters and multi-Region clusters. With the
        addition of the multiRegionProperties parameter, you can create a cluster with witness Region support and
        establish peer relationships with clusters in other Regions during creation. Creating multi-Region clusters
        requires additional IAM permissions beyond those needed for single-Region clusters, as detailed in the Required
        permissions section below. Required permissions dsql:CreateCluster Required to create a cluster. Resources:
        arn:aws:dsql:region:account-id:cluster/* dsql:TagResource Permission to add tags to a resource. Resources:
        arn:aws:dsql:region:account-id:cluster/* dsql:PutMultiRegionProperties Permission to configure multi-Region
        properties for a cluster. Resources: arn:aws:dsql:region:account-id:cluster/* dsql:AddPeerCluster When
        specifying multiRegionProperties.clusters, permission to add peer clusters. Resources: Local cluster:
        arn:aws:dsql:region:account-id:cluster/* Each peer cluster: exact ARN of each specified peer cluster
        dsql:PutWitnessRegion When specifying multiRegionProperties.witnessRegion, permission to set a witness Region.
        This permission is checked

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException ValidationException; ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_cluster(body=body, request_options=request_options))

    def delete_cluster(
        self, identifier: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> DeleteClusterOutput:
        """Deletes a cluster in Amazon Aurora DSQL.

        Args:
            identifier: The ID of the cluster to delete.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                Idempotency ensures that an API request completes only once. With an idempotent request, if the original
                request completes successfully. The subsequent retries with the same client token return the result from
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
            self._with_raw_response.delete_cluster(
                identifier, client_token=client_token, request_options=request_options
            ),
        )

    def get_cluster(self, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetClusterOutput:
        """Retrieves information about a cluster.

        Args:
            identifier: The ID of the cluster to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_cluster(identifier, request_options=request_options))

    def list_clusters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListClustersOutput:
        """Retrieves information about a list of clusters.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to display the next page of results.
            next_token: If your initial ListClusters operation returns a nextToken, you can include the returned
                nextToken in following ListClusters operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_clusters(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListTagsForResourceOutput:
        """Lists all of the tags for a resource.

        Args:
            resource_arn: The ARN of the resource for which you want to list the tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options))

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Tags a resource with a map of key and value pairs.

        Args:
            resource_arn: The ARN of the resource that you want to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException AccessDeniedException
                InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottlingException
                | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options))

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Removes a tag from a resource.

        Args:
            resource_arn: The ARN of the resource from which to remove tags.
            tag_keys: The array of keys of the tags that you want to remove.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options))

    def update_cluster(
        self,
        identifier: str,
        *,
        body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateClusterOutput:
        """The UpdateCluster API allows you to modify both single-Region and multi-Region cluster configurations. With
        the multiRegionProperties parameter, you can add or modify witness Region support and manage peer relationships
        with clusters in other Regions. Note that updating multi-Region clusters requires additional IAM permissions
        beyond those needed for standard cluster updates, as detailed in the Permissions section. Required permissions
        dsql:UpdateCluster Permission to update a DSQL cluster. Resources:
        arn:aws:dsql:region:account-id:cluster/cluster-id dsql:PutMultiRegionProperties Permission to configure
        multi-Region properties for a cluster. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id
        dsql:GetCluster Permission to retrieve cluster information. Resources:
        arn:aws:dsql:region:account-id:cluster/cluster-id dsql:AddPeerCluster Permission to add peer clusters.
        Resources: Local cluster: arn:aws:dsql:region:account-id:cluster/cluster-id Each peer cluster: exact ARN of each
        specified peer cluster dsql:RemovePeerCluster Permission to remove peer clusters. When you list peer clusters in
        multiRegionProperties.clusters, you need this permission for each current peer cluster th

        Args:
            identifier: The ID of the cluster you want to update.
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
        return unwrap(self._with_raw_response.update_cluster(identifier, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ClustersWithRawResponse:
        return self._with_raw_response


class AsyncClusters:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncClustersWithRawResponse(client, server, auth)

    async def create_cluster(
        self,
        *,
        body: ClusterRequest | ClusterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateClusterOutput:
        """The CreateCluster API allows you to create both single-Region clusters and multi-Region clusters. With the
        addition of the multiRegionProperties parameter, you can create a cluster with witness Region support and
        establish peer relationships with clusters in other Regions during creation. Creating multi-Region clusters
        requires additional IAM permissions beyond those needed for single-Region clusters, as detailed in the Required
        permissions section below. Required permissions dsql:CreateCluster Required to create a cluster. Resources:
        arn:aws:dsql:region:account-id:cluster/* dsql:TagResource Permission to add tags to a resource. Resources:
        arn:aws:dsql:region:account-id:cluster/* dsql:PutMultiRegionProperties Permission to configure multi-Region
        properties for a cluster. Resources: arn:aws:dsql:region:account-id:cluster/* dsql:AddPeerCluster When
        specifying multiRegionProperties.clusters, permission to add peer clusters. Resources: Local cluster:
        arn:aws:dsql:region:account-id:cluster/* Each peer cluster: exact ARN of each specified peer cluster
        dsql:PutWitnessRegion When specifying multiRegionProperties.witnessRegion, permission to set a witness Region.
        This permission is checked

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ServiceQuotaExceededException ValidationException; ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_cluster(body=body, request_options=request_options))

    async def delete_cluster(
        self,
        identifier: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteClusterOutput:
        """Deletes a cluster in Amazon Aurora DSQL.

        Args:
            identifier: The ID of the cluster to delete.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                Idempotency ensures that an API request completes only once. With an idempotent request, if the original
                request completes successfully. The subsequent retries with the same client token return the result from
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
            await self._with_raw_response.delete_cluster(
                identifier, client_token=client_token, request_options=request_options
            ),
        )

    async def get_cluster(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetClusterOutput:
        """Retrieves information about a cluster.

        Args:
            identifier: The ID of the cluster to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_cluster(identifier, request_options=request_options))

    async def list_clusters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListClustersOutput:
        """Retrieves information about a list of clusters.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to display the next page of results.
            next_token: If your initial ListClusters operation returns a nextToken, you can include the returned
                nextToken in following ListClusters operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_clusters(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListTagsForResourceOutput:
        """Lists all of the tags for a resource.

        Args:
            resource_arn: The ARN of the resource for which you want to list the tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(resource_arn, request_options=request_options)
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Tags a resource with a map of key and value pairs.

        Args:
            resource_arn: The ARN of the resource that you want to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ServiceQuotaExceededException AccessDeniedException
                InternalServerException ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ResourceNotFoundException | ThrottlingException
                | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.tag_resource(resource_arn, body=body, request_options=request_options)
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Removes a tag from a resource.

        Args:
            resource_arn: The ARN of the resource from which to remove tags.
            tag_keys: The array of keys of the tags that you want to remove.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException AccessDeniedException InternalServerException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.untag_resource(resource_arn, tag_keys, request_options=request_options)
        )

    async def update_cluster(
        self,
        identifier: str,
        *,
        body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateClusterOutput:
        """The UpdateCluster API allows you to modify both single-Region and multi-Region cluster configurations. With
        the multiRegionProperties parameter, you can add or modify witness Region support and manage peer relationships
        with clusters in other Regions. Note that updating multi-Region clusters requires additional IAM permissions
        beyond those needed for standard cluster updates, as detailed in the Permissions section. Required permissions
        dsql:UpdateCluster Permission to update a DSQL cluster. Resources:
        arn:aws:dsql:region:account-id:cluster/cluster-id dsql:PutMultiRegionProperties Permission to configure
        multi-Region properties for a cluster. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id
        dsql:GetCluster Permission to retrieve cluster information. Resources:
        arn:aws:dsql:region:account-id:cluster/cluster-id dsql:AddPeerCluster Permission to add peer clusters.
        Resources: Local cluster: arn:aws:dsql:region:account-id:cluster/cluster-id Each peer cluster: exact ARN of each
        specified peer cluster dsql:RemovePeerCluster Permission to remove peer clusters. When you list peer clusters in
        multiRegionProperties.clusters, you need this permission for each current peer cluster th

        Args:
            identifier: The ID of the cluster you want to update.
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
            await self._with_raw_response.update_cluster(identifier, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncClustersWithRawResponse:
        return self._with_raw_response


class ClustersWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_cluster(
        self,
        *,
        body: ClusterRequest | ClusterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateClusterOutput, CreateClusterErrorBody]:
        """The CreateCluster API allows you to create both single-Region clusters and multi-Region clusters. With the
        addition of the multiRegionProperties parameter, you can create a cluster with witness Region support and
        establish peer relationships with clusters in other Regions during creation. Creating multi-Region clusters
        requires additional IAM permissions beyond those needed for single-Region clusters, as detailed in the Required
        permissions section below. Required permissions dsql:CreateCluster Required to create a cluster. Resources:
        arn:aws:dsql:region:account-id:cluster/* dsql:TagResource Permission to add tags to a resource. Resources:
        arn:aws:dsql:region:account-id:cluster/* dsql:PutMultiRegionProperties Permission to configure multi-Region
        properties for a cluster. Resources: arn:aws:dsql:region:account-id:cluster/* dsql:AddPeerCluster When
        specifying multiRegionProperties.clusters, permission to add peer clusters. Resources: Local cluster:
        arn:aws:dsql:region:account-id:cluster/* Each peer cluster: exact ARN of each specified peer cluster
        dsql:PutWitnessRegion When specifying multiRegionProperties.witnessRegion, permission to set a witness Region.
        This permission is checked

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterRequest | ClusterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateClusterOutput],
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )

    def delete_cluster(
        self, identifier: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DeleteClusterOutput, DeleteClusterErrorBody]:
        """Deletes a cluster in Amazon Aurora DSQL.

        Args:
            identifier: The ID of the cluster to delete.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                Idempotency ensures that an API request completes only once. With an idempotent request, if the original
                request completes successfully. The subsequent retries with the same client token return the result from
                the original successful request and they have no additional effect. If you don't specify a client token,
                the Amazon Web Services SDK automatically generates one.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/cluster/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            query_params=[param[str | None]("client-token", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteClusterOutput],
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )

    def get_cluster(
        self, identifier: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetClusterOutput, GetClusterErrorBody]:
        """Retrieves information about a cluster.

        Args:
            identifier: The ID of the cluster to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/cluster/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetClusterOutput],
            error_mapper=get_cluster_error_mapper,
            request_options=request_options,
        )

    def list_clusters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClustersOutput, ListClustersErrorBody]:
        """Retrieves information about a list of clusters.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to display the next page of results.
            next_token: If your initial ListClusters operation returns a nextToken, you can include the returned
                nextToken in following ListClusters operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/cluster"),
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListClustersOutput],
            error_mapper=list_clusters_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, resource_arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceOutput, ListTagsForResourceErrorBody]:
        """Lists all of the tags for a resource.

        Args:
            resource_arn: The ARN of the resource for which you want to list the tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListTagsForResourceOutput],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResourceErrorBody]:
        """Tags a resource with a map of key and value pairs.

        Args:
            resource_arn: The ARN of the resource that you want to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResourceErrorBody]:
        """Removes a tag from a resource.

        Args:
            resource_arn: The ARN of the resource from which to remove tags.
            tag_keys: The array of keys of the tags that you want to remove.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_cluster(
        self,
        identifier: str,
        *,
        body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateClusterOutput, UpdateClusterErrorBody]:
        """The UpdateCluster API allows you to modify both single-Region and multi-Region cluster configurations. With
        the multiRegionProperties parameter, you can add or modify witness Region support and manage peer relationships
        with clusters in other Regions. Note that updating multi-Region clusters requires additional IAM permissions
        beyond those needed for standard cluster updates, as detailed in the Permissions section. Required permissions
        dsql:UpdateCluster Permission to update a DSQL cluster. Resources:
        arn:aws:dsql:region:account-id:cluster/cluster-id dsql:PutMultiRegionProperties Permission to configure
        multi-Region properties for a cluster. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id
        dsql:GetCluster Permission to retrieve cluster information. Resources:
        arn:aws:dsql:region:account-id:cluster/cluster-id dsql:AddPeerCluster Permission to add peer clusters.
        Resources: Local cluster: arn:aws:dsql:region:account-id:cluster/cluster-id Each peer cluster: exact ARN of each
        specified peer cluster dsql:RemovePeerCluster Permission to remove peer clusters. When you list peer clusters in
        multiRegionProperties.clusters, you need this permission for each current peer cluster th

        Args:
            identifier: The ID of the cluster you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cluster/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateClusterOutput],
            error_mapper=update_cluster_error_mapper,
            request_options=request_options,
        )


class AsyncClustersWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_cluster(
        self,
        *,
        body: ClusterRequest | ClusterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateClusterOutput, CreateClusterErrorBody]:
        """The CreateCluster API allows you to create both single-Region clusters and multi-Region clusters. With the
        addition of the multiRegionProperties parameter, you can create a cluster with witness Region support and
        establish peer relationships with clusters in other Regions during creation. Creating multi-Region clusters
        requires additional IAM permissions beyond those needed for single-Region clusters, as detailed in the Required
        permissions section below. Required permissions dsql:CreateCluster Required to create a cluster. Resources:
        arn:aws:dsql:region:account-id:cluster/* dsql:TagResource Permission to add tags to a resource. Resources:
        arn:aws:dsql:region:account-id:cluster/* dsql:PutMultiRegionProperties Permission to configure multi-Region
        properties for a cluster. Resources: arn:aws:dsql:region:account-id:cluster/* dsql:AddPeerCluster When
        specifying multiRegionProperties.clusters, permission to add peer clusters. Resources: Local cluster:
        arn:aws:dsql:region:account-id:cluster/* Each peer cluster: exact ARN of each specified peer cluster
        dsql:PutWitnessRegion When specifying multiRegionProperties.witnessRegion, permission to set a witness Region.
        This permission is checked

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cluster"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterRequest | ClusterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateClusterOutput],
            error_mapper=create_cluster_error_mapper,
            request_options=request_options,
        )

    async def delete_cluster(
        self,
        identifier: str,
        *,
        client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteClusterOutput, DeleteClusterErrorBody]:
        """Deletes a cluster in Amazon Aurora DSQL.

        Args:
            identifier: The ID of the cluster to delete.
            client_token: A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.
                Idempotency ensures that an API request completes only once. With an idempotent request, if the original
                request completes successfully. The subsequent retries with the same client token return the result from
                the original successful request and they have no additional effect. If you don't specify a client token,
                the Amazon Web Services SDK automatically generates one.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/cluster/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            query_params=[param[str | None]("client-token", client_token)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteClusterOutput],
            error_mapper=delete_cluster_error_mapper,
            request_options=request_options,
        )

    async def get_cluster(
        self, identifier: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetClusterOutput, GetClusterErrorBody]:
        """Retrieves information about a cluster.

        Args:
            identifier: The ID of the cluster to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/cluster/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetClusterOutput],
            error_mapper=get_cluster_error_mapper,
            request_options=request_options,
        )

    async def list_clusters(
        self,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListClustersOutput, ListClustersErrorBody]:
        """Retrieves information about a list of clusters.

        Args:
            max_results: An optional parameter that specifies the maximum number of results to return. You can use
                nextToken to display the next page of results.
            next_token: If your initial ListClusters operation returns a nextToken, you can include the returned
                nextToken in following ListClusters operations, which returns results in the next page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/cluster"),
            query_params=[param[int | None]("max-results", max_results), param[str | None]("next-token", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListClustersOutput],
            error_mapper=list_clusters_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self, resource_arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListTagsForResourceOutput, ListTagsForResourceErrorBody]:
        """Lists all of the tags for a resource.

        Args:
            resource_arn: The ARN of the resource for which you want to list the tags.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListTagsForResourceOutput],
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self,
        resource_arn: str,
        *,
        body: TagsRequest | TagsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, TagResourceErrorBody]:
        """Tags a resource with a map of key and value pairs.

        Args:
            resource_arn: The ARN of the resource that you want to tag.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TagsRequest | TagsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, resource_arn: str, tag_keys: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, UntagResourceErrorBody]:
        """Removes a tag from a resource.

        Args:
            resource_arn: The ARN of the resource from which to remove tags.
            tag_keys: The array of keys of the tags that you want to remove.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/tags/{resourceArn}"),
            path_params=[param[str]("resourceArn", resource_arn)],
            query_params=[param[list[str]]("tagKeys", tag_keys)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_cluster(
        self,
        identifier: str,
        *,
        body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateClusterOutput, UpdateClusterErrorBody]:
        """The UpdateCluster API allows you to modify both single-Region and multi-Region cluster configurations. With
        the multiRegionProperties parameter, you can add or modify witness Region support and manage peer relationships
        with clusters in other Regions. Note that updating multi-Region clusters requires additional IAM permissions
        beyond those needed for standard cluster updates, as detailed in the Permissions section. Required permissions
        dsql:UpdateCluster Permission to update a DSQL cluster. Resources:
        arn:aws:dsql:region:account-id:cluster/cluster-id dsql:PutMultiRegionProperties Permission to configure
        multi-Region properties for a cluster. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id
        dsql:GetCluster Permission to retrieve cluster information. Resources:
        arn:aws:dsql:region:account-id:cluster/cluster-id dsql:AddPeerCluster Permission to add peer clusters.
        Resources: Local cluster: arn:aws:dsql:region:account-id:cluster/cluster-id Each peer cluster: exact ARN of each
        specified peer cluster dsql:RemovePeerCluster Permission to remove peer clusters. When you list peer clusters in
        multiRegionProperties.clusters, you need this permission for each current peer cluster th

        Args:
            identifier: The ID of the cluster you want to update.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/cluster/{identifier}"),
            path_params=[param[str]("identifier", identifier)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateClusterOutput],
            error_mapper=update_cluster_error_mapper,
            request_options=request_options,
        )

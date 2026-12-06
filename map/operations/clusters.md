<!-- Generated file — do not edit; regenerated with the SDK. -->

# Clusters — operations

Accessor: `client.clusters` · Source: `amazon_aurora_dsql/apis/clusters.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.clusters.create_cluster

- **Route**: `POST /cluster`
- **Auth**: `sigv4`
- **Signature**: `def create_cluster(*, body: ClusterRequest | ClusterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateClusterOutput`
- **Returns (raw)**: `ApiResult[CreateClusterOutput, CreateClusterErrorBody]`
- **Error**: `CreateClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClusterRequest` | `amazon_aurora_dsql/models/cluster_request.py` |
| `ClusterRequestDict` | `amazon_aurora_dsql/models/cluster_request.py` |
| `CreateClusterOutput` | `amazon_aurora_dsql/models/create_cluster_output.py` |
| `CreateClusterErrorBody` | `amazon_aurora_dsql/errors/create_cluster_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_aurora_dsql/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ConflictException` | `amazon_aurora_dsql/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.clusters.delete_cluster

- **Route**: `DELETE /cluster/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_cluster(identifier: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path · `client_token` — query `client-token`
- **Returns (parsed)**: `DeleteClusterOutput`
- **Returns (raw)**: `ApiResult[DeleteClusterOutput, DeleteClusterErrorBody]`
- **Error**: `DeleteClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteClusterOutput` | `amazon_aurora_dsql/models/delete_cluster_output.py` |
| `DeleteClusterErrorBody` | `amazon_aurora_dsql/errors/delete_cluster_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_aurora_dsql/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.clusters.get_cluster

- **Route**: `GET /cluster/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_cluster(identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path
- **Returns (parsed)**: `GetClusterOutput`
- **Returns (raw)**: `ApiResult[GetClusterOutput, GetClusterErrorBody]`
- **Error**: `GetClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetClusterOutput` | `amazon_aurora_dsql/models/get_cluster_output.py` |
| `GetClusterErrorBody` | `amazon_aurora_dsql/errors/get_cluster_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.clusters.list_clusters

- **Route**: `GET /cluster`
- **Auth**: `sigv4`
- **Signature**: `def list_clusters(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListClustersOutput`
- **Returns (raw)**: `ApiResult[ListClustersOutput, ListClustersErrorBody]`
- **Error**: `ListClustersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListClustersOutput` | `amazon_aurora_dsql/models/list_clusters_output.py` |
| `ListClustersErrorBody` | `amazon_aurora_dsql/errors/list_clusters_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.clusters.list_tags_for_resource

- **Route**: `GET /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `ListTagsForResourceOutput`
- **Returns (raw)**: `ApiResult[ListTagsForResourceOutput, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceOutput` | `amazon_aurora_dsql/models/list_tags_for_resource_output.py` |
| `ListTagsForResourceErrorBody` | `amazon_aurora_dsql/errors/list_tags_for_resource_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.clusters.tag_resource

- **Route**: `POST /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_aurora_dsql/models/tags_request.py` |
| `TagsRequestDict` | `amazon_aurora_dsql/models/tags_request.py` |
| `TagResourceErrorBody` | `amazon_aurora_dsql/errors/tag_resource_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_aurora_dsql/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.clusters.untag_resource

- **Route**: `DELETE /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `resourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceErrorBody` | `amazon_aurora_dsql/errors/untag_resource_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.clusters.update_cluster

- **Route**: `POST /cluster/{identifier}`
- **Auth**: `sigv4`
- **Signature**: `def update_cluster(identifier: str, *, body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `UpdateClusterOutput`
- **Returns (raw)**: `ApiResult[UpdateClusterOutput, UpdateClusterErrorBody]`
- **Error**: `UpdateClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClusterRequestUpdateCluster` | `amazon_aurora_dsql/models/cluster_request_update_cluster.py` |
| `ClusterRequestUpdateClusterDict` | `amazon_aurora_dsql/models/cluster_request_update_cluster.py` |
| `UpdateClusterOutput` | `amazon_aurora_dsql/models/update_cluster_output.py` |
| `UpdateClusterErrorBody` | `amazon_aurora_dsql/errors/update_cluster_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_aurora_dsql/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |


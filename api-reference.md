# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonAuroraDsqlClient](amazon_aurora_dsql/client.py)

## Clusters

> Source: [Clusters](amazon_aurora_dsql/apis/clusters.py)

<details>
<summary><code>def create_cluster(*, body: ClusterRequest | ClusterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateClusterOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The CreateCluster API allows you to create both single-Region clusters and multi-Region clusters. With the addition of the multiRegionProperties parameter, you can create a cluster with witness Region support and establish peer relationships with clusters in other Regions during creation. Creating multi-Region clusters requires additional IAM permissions beyond those needed for single-Region clusters, as detailed in the Required permissions section below. Required permissions dsql:CreateCluster Required to create a cluster. Resources: arn:aws:dsql:region:account-id:cluster/* dsql:TagResource Permission to add tags to a resource. Resources: arn:aws:dsql:region:account-id:cluster/* dsql:PutMultiRegionProperties Permission to configure multi-Region properties for a cluster. Resources: arn:aws:dsql:region:account-id:cluster/* dsql:AddPeerCluster When specifying multiRegionProperties.clusters, permission to add peer clusters. Resources: Local cluster: arn:aws:dsql:region:account-id:cluster/* Each peer cluster: exact ARN of each specified peer cluster dsql:PutWitnessRegion When specifying multiRegionProperties.witnessRegion, permission to set a witness Region. This permission is checked

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.clusters.create_cluster(
        body=ClusterRequest(deletion_protection_enabled=False, tags={"MyKey": "MyValue"})
    )
    # TODO: Handle 'response' of type CreateClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.clusters.create_cluster(
        body=ClusterRequest(deletion_protection_enabled=False, tags={"MyKey": "MyValue"})
    )
    # TODO: Handle 'response' of type CreateClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ClusterRequest](amazon_aurora_dsql/models/cluster_request.py) \| [ClusterRequestDict](amazon_aurora_dsql/models/cluster_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateClusterOutput](amazon_aurora_dsql/models/create_cluster_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[CreateClusterErrorBody](amazon_aurora_dsql/errors/create_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_aurora_dsql/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_aurora_dsql/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_cluster(identifier: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteClusterOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a cluster in Amazon Aurora DSQL.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.clusters.delete_cluster("some example string")
    # TODO: Handle 'response' of type DeleteClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.clusters.delete_cluster("some example string")
    # TODO: Handle 'response' of type DeleteClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The ID of the cluster to delete. |
| <code>client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully. The subsequent retries with the same client token return the result from the original successful request and they have no additional effect. If you don't specify a client token, the Amazon Web Services SDK automatically generates one.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteClusterOutput](amazon_aurora_dsql/models/delete_cluster_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[DeleteClusterErrorBody](amazon_aurora_dsql/errors/delete_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_aurora_dsql/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cluster(identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetClusterOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.clusters.get_cluster("some example string")
    # TODO: Handle 'response' of type GetClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.clusters.get_cluster("some example string")
    # TODO: Handle 'response' of type GetClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The ID of the cluster to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetClusterOutput](amazon_aurora_dsql/models/get_cluster_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[GetClusterErrorBody](amazon_aurora_dsql/errors/get_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_clusters(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListClustersOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a list of clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.clusters.list_clusters()
    # TODO: Handle 'response' of type ListClustersOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClustersErrorBody
```

**Async**

```python
try:
    response = await async_client.clusters.list_clusters()
    # TODO: Handle 'response' of type ListClustersOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to display the next page of results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListClusters operation returns a nextToken, you can include the returned nextToken in following ListClusters operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListClustersOutput](amazon_aurora_dsql/models/list_clusters_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[ListClustersErrorBody](amazon_aurora_dsql/errors/list_clusters_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the tags for a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.clusters.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.clusters.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource for which you want to list the tags. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceOutput](amazon_aurora_dsql/models/list_tags_for_resource_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_aurora_dsql/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tags a resource with a map of key and value pairs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.clusters.tag_resource("some example string", body=TagsRequest(tags={"MyKey": "MyValue"}))
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.clusters.tag_resource(
        "some example string", body=TagsRequest(tags={"MyKey": "MyValue"})
    )
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource that you want to tag. |
| <code>body</code> | <code>[TagsRequest](amazon_aurora_dsql/models/tags_request.py) \| [TagsRequestDict](amazon_aurora_dsql/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_aurora_dsql/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_aurora_dsql/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.clusters.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.clusters.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource from which to remove tags. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The array of keys of the tags that you want to remove. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_aurora_dsql/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_cluster(identifier: str, *, body: ClusterRequestUpdateCluster | ClusterRequestUpdateClusterDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateClusterOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The UpdateCluster API allows you to modify both single-Region and multi-Region cluster configurations. With the multiRegionProperties parameter, you can add or modify witness Region support and manage peer relationships with clusters in other Regions. Note that updating multi-Region clusters requires additional IAM permissions beyond those needed for standard cluster updates, as detailed in the Permissions section. Required permissions dsql:UpdateCluster Permission to update a DSQL cluster. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id dsql:PutMultiRegionProperties Permission to configure multi-Region properties for a cluster. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id dsql:GetCluster Permission to retrieve cluster information. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id dsql:AddPeerCluster Permission to add peer clusters. Resources: Local cluster: arn:aws:dsql:region:account-id:cluster/cluster-id Each peer cluster: exact ARN of each specified peer cluster dsql:RemovePeerCluster Permission to remove peer clusters. When you list peer clusters in multiRegionProperties.clusters, you need this permission for each current peer cluster th

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.clusters.update_cluster(
        "some example string", body=ClusterRequestUpdateCluster(deletion_protection_enabled=False)
    )
    # TODO: Handle 'response' of type UpdateClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.clusters.update_cluster(
        "some example string", body=ClusterRequestUpdateCluster(deletion_protection_enabled=False)
    )
    # TODO: Handle 'response' of type UpdateClusterOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The ID of the cluster you want to update. |
| <code>body</code> | <code>[ClusterRequestUpdateCluster](amazon_aurora_dsql/models/cluster_request_update_cluster.py) \| [ClusterRequestUpdateClusterDict](amazon_aurora_dsql/models/cluster_request_update_cluster.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateClusterOutput](amazon_aurora_dsql/models/update_cluster_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[UpdateClusterErrorBody](amazon_aurora_dsql/errors/update_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_aurora_dsql/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_aurora_dsql/apis/operations.py)

<details>
<summary><code>def get_vpc_endpoint_service_name(identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetVpcEndpointServiceNameOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the VPC endpoint service name.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_vpc_endpoint_service_name("some example string")
    # TODO: Handle 'response' of type GetVpcEndpointServiceNameOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVpcEndpointServiceNameErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_vpc_endpoint_service_name("some example string")
    # TODO: Handle 'response' of type GetVpcEndpointServiceNameOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetVpcEndpointServiceNameErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The ID of the cluster to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetVpcEndpointServiceNameOutput](amazon_aurora_dsql/models/get_vpc_endpoint_service_name_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[GetVpcEndpointServiceNameErrorBody](amazon_aurora_dsql/errors/get_vpc_endpoint_service_name_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Policy

> Source: [Policy](amazon_aurora_dsql/apis/policy.py)

<details>
<summary><code>def delete_cluster_policy(identifier: str, *, expected_policy_version: str | None = None, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteClusterPolicyOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the resource-based policy attached to a cluster. This removes all access permissions defined by the policy, reverting to default access controls.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.policy.delete_cluster_policy("some example string")
    # TODO: Handle 'response' of type DeleteClusterPolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClusterPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.delete_cluster_policy("some example string")
    # TODO: Handle 'response' of type DeleteClusterPolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteClusterPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | Value sent with the request. |
| <code>expected_policy_version</code> | <code>str \| None</code> | The expected version of the policy to delete. This parameter ensures that you're deleting the correct version of the policy and helps prevent accidental deletions.<br>**Default**: <code>None</code> |
| <code>client_token</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteClusterPolicyOutput](amazon_aurora_dsql/models/delete_cluster_policy_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[DeleteClusterPolicyErrorBody](amazon_aurora_dsql/errors/delete_cluster_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_aurora_dsql/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cluster_policy(identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetClusterPolicyOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the resource-based policy document attached to a cluster. This policy defines the access permissions and conditions for the cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.policy.get_cluster_policy("some example string")
    # TODO: Handle 'response' of type GetClusterPolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.get_cluster_policy("some example string")
    # TODO: Handle 'response' of type GetClusterPolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The ID of the cluster to retrieve the policy from. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetClusterPolicyOutput](amazon_aurora_dsql/models/get_cluster_policy_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[GetClusterPolicyErrorBody](amazon_aurora_dsql/errors/get_cluster_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_cluster_policy(identifier: str, *, body: ClusterPolicyRequest | ClusterPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutClusterPolicyOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches a resource-based policy to a cluster. This policy defines access permissions and conditions for the cluster, allowing you to control which principals can perform actions on the cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.policy.put_cluster_policy("some example string")
    # TODO: Handle 'response' of type PutClusterPolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutClusterPolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.policy.put_cluster_policy("some example string")
    # TODO: Handle 'response' of type PutClusterPolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutClusterPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | Value sent with the request. |
| <code>body</code> | <code>[ClusterPolicyRequest](amazon_aurora_dsql/models/cluster_policy_request.py) \| [ClusterPolicyRequestDict](amazon_aurora_dsql/models/cluster_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PutClusterPolicyOutput](amazon_aurora_dsql/models/put_cluster_policy_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[PutClusterPolicyErrorBody](amazon_aurora_dsql/errors/put_cluster_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_aurora_dsql/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Stream

> Source: [Stream](amazon_aurora_dsql/apis/stream.py)

<details>
<summary><code>def create_stream(cluster_identifier: str, *, body: StreamRequest | StreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateStreamOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new change data capture (CDC) stream for a cluster. The stream captures database changes and delivers them to the specified target destination. Required permissions dsql:CreateStream Permission to create a new stream. Resources: arn:aws:dsql:region:account-id:cluster/cluster-id iam:PassRole Permission to pass the IAM role specified in the target definition to the service. Resources: ARN of the IAM role specified in targetDefinition.kinesis.roleArn kms:Decrypt Required when the cluster uses a customer managed KMS key (CMK). Permission to decrypt data using the cluster's CMK. Resources: ARN of the KMS key used by the cluster

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stream.create_stream("some example string")
    # TODO: Handle 'response' of type CreateStreamOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStreamErrorBody
```

**Async**

```python
try:
    response = await async_client.stream.create_stream("some example string")
    # TODO: Handle 'response' of type CreateStreamOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cluster_identifier</code> | <code>str</code> | The ID of the cluster for which to create the stream. |
| <code>body</code> | <code>[StreamRequest](amazon_aurora_dsql/models/stream_request.py) \| [StreamRequestDict](amazon_aurora_dsql/models/stream_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateStreamOutput](amazon_aurora_dsql/models/create_stream_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[CreateStreamErrorBody](amazon_aurora_dsql/errors/create_stream_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_aurora_dsql/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_aurora_dsql/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_stream(cluster_identifier: str, stream_identifier: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> DeleteStreamOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a stream from a cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stream.delete_stream("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteStreamOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStreamErrorBody
```

**Async**

```python
try:
    response = await async_client.stream.delete_stream("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteStreamOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cluster_identifier</code> | <code>str</code> | The ID of the cluster containing the stream to delete. |
| <code>stream_identifier</code> | <code>str</code> | The ID of the stream to delete. |
| <code>client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect. If you don't specify a client token, the Amazon Web Services SDK automatically generates one.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteStreamOutput](amazon_aurora_dsql/models/delete_stream_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[DeleteStreamErrorBody](amazon_aurora_dsql/errors/delete_stream_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_aurora_dsql/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_stream(cluster_identifier: str, stream_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> GetStreamOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a stream.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stream.get_stream("some example string", "some example string")
    # TODO: Handle 'response' of type GetStreamOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStreamErrorBody
```

**Async**

```python
try:
    response = await async_client.stream.get_stream("some example string", "some example string")
    # TODO: Handle 'response' of type GetStreamOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStreamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cluster_identifier</code> | <code>str</code> | The ID of the cluster containing the stream to retrieve. |
| <code>stream_identifier</code> | <code>str</code> | The ID of the stream to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetStreamOutput](amazon_aurora_dsql/models/get_stream_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[GetStreamErrorBody](amazon_aurora_dsql/errors/get_stream_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_streams(cluster_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListStreamsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a list of streams for a cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.stream.list_streams("some example string")
    # TODO: Handle 'response' of type ListStreamsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStreamsErrorBody
```

**Async**

```python
try:
    response = await async_client.stream.list_streams("some example string")
    # TODO: Handle 'response' of type ListStreamsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStreamsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>cluster_identifier</code> | <code>str</code> | The ID of the cluster for which to list streams. |
| <code>max_results</code> | <code>int \| None</code> | An optional parameter that specifies the maximum number of results to return. You can use nextToken to display the next page of results. Default: 10.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If your initial ListStreams operation returns a nextToken, you can include the returned nextToken in following ListStreams operations, which returns results in the next page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_aurora_dsql/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListStreamsOutput](amazon_aurora_dsql/models/list_streams_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_aurora_dsql/core/exceptions.py)&#91;[ListStreamsErrorBody](amazon_aurora_dsql/errors/list_streams_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_aurora_dsql/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_aurora_dsql/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_aurora_dsql/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_aurora_dsql/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_aurora_dsql/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_aurora_dsql/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>


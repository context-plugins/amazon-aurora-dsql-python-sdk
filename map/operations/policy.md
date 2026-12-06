<!-- Generated file — do not edit; regenerated with the SDK. -->

# Policy — operations

Accessor: `client.policy` · Source: `amazon_aurora_dsql/apis/policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.policy.delete_cluster_policy

- **Route**: `DELETE /cluster/{identifier}/policy`
- **Auth**: `sigv4`
- **Signature**: `def delete_cluster_policy(identifier: str, *, expected_policy_version: str | None = None, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path · `expected_policy_version` — query `expected-policy-version` · `client_token` — query `client-token`
- **Returns (parsed)**: `DeleteClusterPolicyOutput`
- **Returns (raw)**: `ApiResult[DeleteClusterPolicyOutput, DeleteClusterPolicyErrorBody]`
- **Error**: `DeleteClusterPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteClusterPolicyOutput` | `amazon_aurora_dsql/models/delete_cluster_policy_output.py` |
| `DeleteClusterPolicyErrorBody` | `amazon_aurora_dsql/errors/delete_cluster_policy_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_aurora_dsql/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.policy.get_cluster_policy

- **Route**: `GET /cluster/{identifier}/policy`
- **Auth**: `sigv4`
- **Signature**: `def get_cluster_policy(identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path
- **Returns (parsed)**: `GetClusterPolicyOutput`
- **Returns (raw)**: `ApiResult[GetClusterPolicyOutput, GetClusterPolicyErrorBody]`
- **Error**: `GetClusterPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetClusterPolicyOutput` | `amazon_aurora_dsql/models/get_cluster_policy_output.py` |
| `GetClusterPolicyErrorBody` | `amazon_aurora_dsql/errors/get_cluster_policy_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.policy.put_cluster_policy

- **Route**: `POST /cluster/{identifier}/policy`
- **Auth**: `sigv4`
- **Signature**: `def put_cluster_policy(identifier: str, *, body: ClusterPolicyRequest | ClusterPolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path · `body` — JSON body
- **Returns (parsed)**: `PutClusterPolicyOutput`
- **Returns (raw)**: `ApiResult[PutClusterPolicyOutput, PutClusterPolicyErrorBody]`
- **Error**: `PutClusterPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClusterPolicyRequest` | `amazon_aurora_dsql/models/cluster_policy_request.py` |
| `ClusterPolicyRequestDict` | `amazon_aurora_dsql/models/cluster_policy_request.py` |
| `PutClusterPolicyOutput` | `amazon_aurora_dsql/models/put_cluster_policy_output.py` |
| `PutClusterPolicyErrorBody` | `amazon_aurora_dsql/errors/put_cluster_policy_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_aurora_dsql/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |


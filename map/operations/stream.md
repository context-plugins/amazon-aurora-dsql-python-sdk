<!-- Generated file — do not edit; regenerated with the SDK. -->

# Stream — operations

Accessor: `client.stream` · Source: `amazon_aurora_dsql/apis/stream.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.stream.create_stream

- **Route**: `POST /stream/{clusterIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def create_stream(cluster_identifier: str, *, body: StreamRequest | StreamRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cluster_identifier`
- **Params**: `cluster_identifier` — path `clusterIdentifier` · `body` — JSON body
- **Returns (parsed)**: `CreateStreamOutput`
- **Returns (raw)**: `ApiResult[CreateStreamOutput, CreateStreamErrorBody]`
- **Error**: `CreateStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StreamRequest` | `amazon_aurora_dsql/models/stream_request.py` |
| `StreamRequestDict` | `amazon_aurora_dsql/models/stream_request.py` |
| `CreateStreamOutput` | `amazon_aurora_dsql/models/create_stream_output.py` |
| `CreateStreamErrorBody` | `amazon_aurora_dsql/errors/create_stream_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_aurora_dsql/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_aurora_dsql/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.stream.delete_stream

- **Route**: `DELETE /stream/{clusterIdentifier}/{streamIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def delete_stream(cluster_identifier: str, stream_identifier: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cluster_identifier`, `stream_identifier`
- **Params**: `cluster_identifier` — path `clusterIdentifier` · `stream_identifier` — path `streamIdentifier` · `client_token` — query `client-token`
- **Returns (parsed)**: `DeleteStreamOutput`
- **Returns (raw)**: `ApiResult[DeleteStreamOutput, DeleteStreamErrorBody]`
- **Error**: `DeleteStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteStreamOutput` | `amazon_aurora_dsql/models/delete_stream_output.py` |
| `DeleteStreamErrorBody` | `amazon_aurora_dsql/errors/delete_stream_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_aurora_dsql/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.stream.get_stream

- **Route**: `GET /stream/{clusterIdentifier}/{streamIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def get_stream(cluster_identifier: str, stream_identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cluster_identifier`, `stream_identifier`
- **Params**: `cluster_identifier` — path `clusterIdentifier` · `stream_identifier` — path `streamIdentifier`
- **Returns (parsed)**: `GetStreamOutput`
- **Returns (raw)**: `ApiResult[GetStreamOutput, GetStreamErrorBody]`
- **Error**: `GetStreamErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetStreamOutput` | `amazon_aurora_dsql/models/get_stream_output.py` |
| `GetStreamErrorBody` | `amazon_aurora_dsql/errors/get_stream_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |

### client.stream.list_streams

- **Route**: `GET /stream/{clusterIdentifier}`
- **Auth**: `sigv4`
- **Signature**: `def list_streams(cluster_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `cluster_identifier`
- **Params**: `cluster_identifier` — path `clusterIdentifier` · `max_results` — query `max-results` · `next_token` — query `next-token`
- **Returns (parsed)**: `ListStreamsOutput`
- **Returns (raw)**: `ApiResult[ListStreamsOutput, ListStreamsErrorBody]`
- **Error**: `ListStreamsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListStreamsOutput` | `amazon_aurora_dsql/models/list_streams_output.py` |
| `ListStreamsErrorBody` | `amazon_aurora_dsql/errors/list_streams_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |


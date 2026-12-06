<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_aurora_dsql/apis/operations.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.get_vpc_endpoint_service_name

- **Route**: `GET /clusters/{identifier}/vpc-endpoint-service-name`
- **Auth**: `sigv4`
- **Signature**: `def get_vpc_endpoint_service_name(identifier: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identifier`
- **Params**: `identifier` — path
- **Returns (parsed)**: `GetVpcEndpointServiceNameOutput`
- **Returns (raw)**: `ApiResult[GetVpcEndpointServiceNameOutput, GetVpcEndpointServiceNameErrorBody]`
- **Error**: `GetVpcEndpointServiceNameErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetVpcEndpointServiceNameOutput` | `amazon_aurora_dsql/models/get_vpc_endpoint_service_name_output.py` |
| `GetVpcEndpointServiceNameErrorBody` | `amazon_aurora_dsql/errors/get_vpc_endpoint_service_name_error.py` |
| `ValidationException` | `amazon_aurora_dsql/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_aurora_dsql/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_aurora_dsql/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_aurora_dsql/models/throttling_exception.py` |
| `InternalServerException` | `amazon_aurora_dsql/models/internal_server_exception.py` |


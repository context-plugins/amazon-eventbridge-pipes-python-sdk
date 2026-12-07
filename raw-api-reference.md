# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonEventbridgePipesClient](amazon_eventbridge_pipes/client.py)

## Pipes

> Source: [Pipes](amazon_eventbridge_pipes/apis/pipes.py)

<details>
<summary><code>def create_pipe(name: str, *, body: V1PipesRequest | V1PipesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreatePipeResponse, CreatePipeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create a pipe. Amazon EventBridge Pipes connect event sources to targets and reduces the need for specialized knowledge and integration code.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipes.with_raw_response.create_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePipeErrorBody
```

**Async**

```python
result = await async_client.pipes.with_raw_response.create_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreatePipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreatePipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the pipe. |
| <code>body</code> | <code>[V1PipesRequest](amazon_eventbridge_pipes/models/v1_pipes_request.py) \| [V1PipesRequestDict](amazon_eventbridge_pipes/models/v1_pipes_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_pipes/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge_pipes/core/results.py)&#91;[CreatePipeResponse](amazon_eventbridge_pipes/models/create_pipe_response.py), [CreatePipeErrorBody](amazon_eventbridge_pipes/errors/create_pipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreatePipeResponse](amazon_eventbridge_pipes/models/create_pipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreatePipeErrorBody](amazon_eventbridge_pipes/errors/create_pipe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_pipes/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_eventbridge_pipes/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_eventbridge_pipes/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_pipes/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_pipes/models/throttling_exception.py)</code> |
| 500 | <code>[InternalException](amazon_eventbridge_pipes/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_pipes/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_pipe(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeletePipeResponse, DeletePipeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an existing pipe. For more information about pipes, see Amazon EventBridge Pipes in the Amazon EventBridge User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipes.with_raw_response.delete_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePipeErrorBody
```

**Async**

```python
result = await async_client.pipes.with_raw_response.delete_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeletePipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeletePipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the pipe. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_pipes/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge_pipes/core/results.py)&#91;[DeletePipeResponse](amazon_eventbridge_pipes/models/delete_pipe_response.py), [DeletePipeErrorBody](amazon_eventbridge_pipes/errors/delete_pipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeletePipeResponse](amazon_eventbridge_pipes/models/delete_pipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeletePipeErrorBody](amazon_eventbridge_pipes/errors/delete_pipe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_pipes/models/validation_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_eventbridge_pipes/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_pipes/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_pipes/models/throttling_exception.py)</code> |
| 500 | <code>[InternalException](amazon_eventbridge_pipes/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_pipes/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_pipe(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribePipeResponse, DescribePipeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the information about an existing pipe. For more information about pipes, see Amazon EventBridge Pipes in the Amazon EventBridge User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipes.with_raw_response.describe_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePipeErrorBody
```

**Async**

```python
result = await async_client.pipes.with_raw_response.describe_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribePipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribePipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the pipe. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_pipes/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge_pipes/core/results.py)&#91;[DescribePipeResponse](amazon_eventbridge_pipes/models/describe_pipe_response.py), [DescribePipeErrorBody](amazon_eventbridge_pipes/errors/describe_pipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribePipeResponse](amazon_eventbridge_pipes/models/describe_pipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribePipeErrorBody](amazon_eventbridge_pipes/errors/describe_pipe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_pipes/models/validation_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_eventbridge_pipes/models/not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_pipes/models/throttling_exception.py)</code> |
| 500 | <code>[InternalException](amazon_eventbridge_pipes/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_pipes/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pipes(*, name_prefix: str | None = None, desired_state: str | None = None, current_state: str | None = None, source_prefix: str | None = None, target_prefix: str | None = None, next_token: str | None = None, limit: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPipesResponse, ListPipesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the pipes associated with this account. For more information about pipes, see Amazon EventBridge Pipes in the Amazon EventBridge User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipes.with_raw_response.list_pipes()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPipesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipesErrorBody
```

**Async**

```python
result = await async_client.pipes.with_raw_response.list_pipes()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPipesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPipesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name_prefix</code> | <code>str \| None</code> | A value that will return a subset of the pipes associated with this account. For example, "NamePrefix": "ABC" will return all endpoints with "ABC" in the name.<br>**Default**: <code>None</code> |
| <code>desired_state</code> | <code>str \| None</code> | The state the pipe should be in.<br>**Default**: <code>None</code> |
| <code>current_state</code> | <code>str \| None</code> | The state the pipe is in.<br>**Default**: <code>None</code> |
| <code>source_prefix</code> | <code>str \| None</code> | The prefix matching the pipe source.<br>**Default**: <code>None</code> |
| <code>target_prefix</code> | <code>str \| None</code> | The prefix matching the pipe target.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an HTTP 400 InvalidToken error.<br>**Default**: <code>None</code> |
| <code>limit</code> | <code>int \| None</code> | The maximum number of pipes to include in the response.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_pipes/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge_pipes/core/results.py)&#91;[ListPipesResponse](amazon_eventbridge_pipes/models/list_pipes_response.py), [ListPipesErrorBody](amazon_eventbridge_pipes/errors/list_pipes_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPipesResponse](amazon_eventbridge_pipes/models/list_pipes_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPipesErrorBody](amazon_eventbridge_pipes/errors/list_pipes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_pipes/models/validation_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_pipes/models/throttling_exception.py)</code> |
| 500 | <code>[InternalException](amazon_eventbridge_pipes/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_pipes/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_pipe(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartPipeResponse, StartPipeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Start an existing pipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipes.with_raw_response.start_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartPipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartPipeErrorBody
```

**Async**

```python
result = await async_client.pipes.with_raw_response.start_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartPipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartPipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the pipe. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_pipes/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge_pipes/core/results.py)&#91;[StartPipeResponse](amazon_eventbridge_pipes/models/start_pipe_response.py), [StartPipeErrorBody](amazon_eventbridge_pipes/errors/start_pipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartPipeResponse](amazon_eventbridge_pipes/models/start_pipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartPipeErrorBody](amazon_eventbridge_pipes/errors/start_pipe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_pipes/models/validation_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_eventbridge_pipes/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_pipes/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_pipes/models/throttling_exception.py)</code> |
| 500 | <code>[InternalException](amazon_eventbridge_pipes/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_pipes/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_pipe(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopPipeResponse, StopPipeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stop an existing pipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipes.with_raw_response.stop_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopPipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopPipeErrorBody
```

**Async**

```python
result = await async_client.pipes.with_raw_response.stop_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopPipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopPipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the pipe. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_pipes/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge_pipes/core/results.py)&#91;[StopPipeResponse](amazon_eventbridge_pipes/models/stop_pipe_response.py), [StopPipeErrorBody](amazon_eventbridge_pipes/errors/stop_pipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopPipeResponse](amazon_eventbridge_pipes/models/stop_pipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopPipeErrorBody](amazon_eventbridge_pipes/errors/stop_pipe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_pipes/models/validation_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_eventbridge_pipes/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_pipes/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_pipes/models/throttling_exception.py)</code> |
| 500 | <code>[InternalException](amazon_eventbridge_pipes/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_pipes/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pipe(name: str, *, body: V1PipesRequestUpdatePipe | V1PipesRequestUpdatePipeDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdatePipeResponse, UpdatePipeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update an existing pipe. When you call UpdatePipe, EventBridge only the updates fields you have specified in the request; the rest remain unchanged. The exception to this is if you modify any Amazon Web Services-service specific fields in the SourceParameters, EnrichmentParameters, or TargetParameters objects. For example, DynamoDBStreamParameters or EventBridgeEventBusParameters. EventBridge updates the fields in these objects atomically as one and overrides existing values. This is by design, and means that if you don't specify an optional field in one of these Parameters objects, EventBridge sets that field to its system-default value during the update. For more information about pipes, see Amazon EventBridge Pipes in the Amazon EventBridge User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.pipes.with_raw_response.update_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePipeErrorBody
```

**Async**

```python
result = await async_client.pipes.with_raw_response.update_pipe("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdatePipeResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdatePipeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the pipe. |
| <code>body</code> | <code>[V1PipesRequestUpdatePipe](amazon_eventbridge_pipes/models/v1_pipes_request_update_pipe.py) \| [V1PipesRequestUpdatePipeDict](amazon_eventbridge_pipes/models/v1_pipes_request_update_pipe.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_pipes/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge_pipes/core/results.py)&#91;[UpdatePipeResponse](amazon_eventbridge_pipes/models/update_pipe_response.py), [UpdatePipeErrorBody](amazon_eventbridge_pipes/errors/update_pipe_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdatePipeResponse](amazon_eventbridge_pipes/models/update_pipe_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdatePipeErrorBody](amazon_eventbridge_pipes/errors/update_pipe_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_pipes/models/validation_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_eventbridge_pipes/models/not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_eventbridge_pipes/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_eventbridge_pipes/models/throttling_exception.py)</code> |
| 500 | <code>[InternalException](amazon_eventbridge_pipes/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_pipes/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_eventbridge_pipes/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays the tags associated with a pipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the pipe for which you want to view tags. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_pipes/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge_pipes/core/results.py)&#91;[ListTagsForResourceResponse](amazon_eventbridge_pipes/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_eventbridge_pipes/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_eventbridge_pipes/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_eventbridge_pipes/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_pipes/models/validation_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_eventbridge_pipes/models/not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_eventbridge_pipes/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_pipes/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns one or more tags (key-value pairs) to the specified pipe. Tags can help you organize and categorize your resources. You can also use them to scope user permissions by granting a user permission to access or change only resources with certain tag values. Tags don't have any semantic meaning to Amazon Web Services and are interpreted strictly as strings of characters. You can use the TagResource action with a pipe that already has tags. If you specify a new tag key, this tag is appended to the list of tags associated with the pipe. If you specify a tag key that is already associated with the pipe, the new tag value that you specify replaces the previous value for that tag. You can associate as many as 50 tags with a pipe.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the pipe. |
| <code>body</code> | <code>[TagsRequest](amazon_eventbridge_pipes/models/tags_request.py) \| [TagsRequestDict](amazon_eventbridge_pipes/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_pipes/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge_pipes/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_eventbridge_pipes/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_eventbridge_pipes/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_pipes/models/validation_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_eventbridge_pipes/models/not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_eventbridge_pipes/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_pipes/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes one or more tags from the specified pipes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the pipe. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The list of tag keys to remove from the pipe. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_eventbridge_pipes/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_eventbridge_pipes/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_eventbridge_pipes/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_eventbridge_pipes/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_eventbridge_pipes/models/validation_exception.py)</code> |
| 404 | <code>[NotFoundException](amazon_eventbridge_pipes/models/not_found_exception.py)</code> |
| 500 | <code>[InternalException](amazon_eventbridge_pipes/models/internal_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_eventbridge_pipes/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>


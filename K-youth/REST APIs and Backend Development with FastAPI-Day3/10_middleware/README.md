# Middleware & CORS

This example demonstrates how to use middleware and configure CORS in FastAPI.

## What you'll learn:

- CORS configuration
- Custom middleware creation
- Request/response processing
- Logging and monitoring
- Rate limiting
- Error handling
- Security headers

## How to run:

```bash
cd 10_middleware
uvicorn main:app --reload
```

## Middleware features:

- **CORS**: Cross-origin resource sharing configuration
- **Trusted Host**: Security middleware for allowed hosts
- **Request Timing**: Adds processing time to response headers
- **Logging**: Logs all requests and responses
- **Request Counting**: Tracks request statistics
- **API Key Validation**: Simple API key authentication
- **Rate Limiting**: Limits requests per client IP
- **Error Handling**: Catches and handles exceptions
- **Custom Headers**: Adds custom headers to responses

## Test the endpoints:

### Public endpoints (no API key required):

- `GET /` - Welcome message
- `GET /health` - Health check
- `GET /stats` - Request statistics

### Protected endpoints (require API key):

- `GET /protected` - Protected route
- `POST /data` - Create data
- `GET /slow` - Slow endpoint (2 second delay)
- `GET /cors-test` - CORS test endpoint

## API Key usage:

Add this header to access protected endpoints:

```
X-API-Key: my-secret-api-key
```

## Test with curl:

```bash
# Public endpoint
curl -X GET "http://localhost:8000/"

# Protected endpoint without API key (should fail)
curl -X GET "http://localhost:8000/protected"

# Protected endpoint with API key
curl -X GET "http://localhost:8000/protected" \
  -H "X-API-Key: my-secret-api-key"

# Check request stats
curl -X GET "http://localhost:8000/stats"
```

## CORS testing:

The API allows requests from:

- `http://localhost:3000` (React dev server)
- `http://localhost:8080` (Vue dev server)

## Rate limiting:

- 10 requests per minute per IP address
- Exceeding limit returns 429 status code

## Response headers:

Check these custom headers in responses:

- `X-Process-Time`: Request processing time
- `X-Custom-Header`: Custom header value
- `X-API-Version`: API version

## Logging:

All requests and responses are logged to the console with timing information.

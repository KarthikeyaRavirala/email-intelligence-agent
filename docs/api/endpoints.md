# API Endpoints

## Authentication

### `GET /api/v1/auth/google/login`
Initiates the Google OAuth flow for Gmail authentication.

**Response:**
```json
{
  "message": "Google OAuth flow initiated"
}
```

### `GET /api/v1/auth/google/callback`
Handles the Google OAuth callback.

**Query Parameters:**
- `code` (string, required): Authorization code from Google

**Response:**
```json
{
  "message": "Google OAuth callback received",
  "code": "authorization_code"
}
```

## Health Check

### `GET /api/v1/health`
Checks the health status of the service.

**Response:**
```json
{
  "status": "healthy",
  "database": "connected",
  "service": "Email Intelligence Assistant API"
}
```

## Emails

### `GET /api/v1/emails/{user_id}`
Retrieves emails for a specific user.

**Path Parameters:**
- `user_id` (integer, required): ID of the user

**Query Parameters:**
- `limit` (integer, optional, default: 50): Maximum number of emails to return

**Response:**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "message_id": "unique_message_id",
    "thread_id": "thread_id",
    "from_email": "sender@example.com",
    "to_emails": "recipient@example.com",
    "subject": "Email Subject",
    "body": "Email body content",
    "received_at": "2023-10-01T12:00:00Z",
    "is_read": false,
    "is_important": false,
    "created_at": "2023-10-01T12:00:00Z",
    "updated_at": "2023-10-01T12:00:00Z"
  }
]
```

### `POST /api/v1/emails/process`
Processes an incoming email.

**Request Body:**
```json
{
  "user_id": 1,
  "message_id": "unique_message_id",
  "thread_id": "thread_id",
  "from_email": "sender@example.com",
  "to_emails": "recipient@example.com",
  "subject": "Email Subject",
  "body": "Email body content",
  "received_at": "2023-10-01T12:00:00Z"
}
```

**Response:**
```json
{
  "status": "queued",
  "email_id": 1
}
```
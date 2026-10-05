# HTTP Fundamentals

## 1. What is HTTP?

**HTTP (Hypertext Transfer Protocol)** is a set of rules that allows a **client and server to communicate** over a network.

A **protocol** is a set of rules for communication.

HTTP is not only used for webpages. It can also be used to send and receive data such as JSON, images, videos, and files.

---

## 2. Client and Server

**Client:** The device, browser, app, or program that initiates a request.

**Server:** The system that receives the request, processes it, and sends a response.

Example:

```text
Client / Browser
      ↓
    Request
      ↓
    Server
      ↓
   Response
      ↓
Client / Browser
```

---

## 3. HTTP Request

An **HTTP request** is the message sent by the client to the server.

A request can contain:

```text
Request
├── Request line
├── Headers
└── Body
```

### Request line

Example:

```text
GET /ask HTTP/1.1
```

* **GET** → the action the client wants to perform
* **/ask** → the path/endpoint the client wants to access
* **HTTP/1.1** → the HTTP protocol version being used

### Headers

Headers provide **additional information** about the request.

Example:

```text
Content-Type: application/json
```

* `Content-Type` → header name
* `application/json` → header value

### Request body

The **body** contains the actual data being sent to the server.

Example:

```json
{
    "name": "Roxie",
    "question": "What time does school close?"
}
```

GET requests often do not need a body, while POST requests commonly contain one.

---

## 4. HTTP Response

An **HTTP response** is the message the server sends back to the client after processing a request.

A response can contain:

```text
Response
├── Status line
├── Headers
└── Body
```

### Status line

Example:

```text
HTTP/1.1 200 OK
```

* **HTTP/1.1** → HTTP version
* **200** → status code
* **OK** → meaning of the status code

### Response headers

Response headers provide additional information about the response.

Example:

```text
Content-Type: application/json
```

This tells the client that the response data is JSON.

### Response body

The response body contains the actual data or result sent back to the client.

Example:

```json
{
    "answer": "School closes at 4 PM."
}
```

---

## 5. HTTP Methods

An HTTP method tells the server what the client wants to do.

| Method | Basic purpose                        |
| ------ | ------------------------------------ |
| GET    | Retrieve/read information            |
| POST   | Send data, often to create something |
| PUT    | Replace/update something             |
| PATCH  | Partially update something           |
| DELETE | Delete something                     |

### Important distinction

**GET and POST describe the client's request. They are not the server's response.**

Example:

```text
Client → POST request → Server
Client ← HTTP response ← Server
```

---

## 6. HTTP Status Codes

Status codes tell the client what happened when the server processed the request.

### Common status codes

```text
200 → OK / successful
201 → Created
401 → Authentication is missing or invalid
403 → Forbidden / access is not allowed
404 → Requested resource not found
500 → Internal server error
```

### Status code categories

```text
2xx → Success
3xx → Redirection
4xx → Client/request problem
5xx → Server problem
```

Important distinction:

**404** means the requested resource was not found, not that the request itself was not found.

**403** means the server understood the request but refuses access.

**401** usually means authentication is required or the supplied authentication is invalid.

---

## 7. HTTP is Stateless

HTTP is **stateless** by default.

This means each request is treated as an independent request. HTTP does not automatically remember what happened in a previous request.

Cookies, sessions, and other mechanisms can be used by applications to maintain state between requests.

---

## 8. HTTP Connection

The client and server need a **connection** through which they can exchange HTTP messages.

Basic flow:

```text
Client
  ↓
Establish connection
  ↓
Send request
  ↓
Receive response
```

---

## 9. URL and Path

Example:

```text
http://127.0.0.1:8000/ask
```

The path is:

```text
/ask
```

The path identifies the particular resource or endpoint the client is requesting.

---

## 10. HTTP Message

Both the **request** and **response** are HTTP messages.

```text
HTTP Messages
├── Request  → Client → Server
└── Response → Server → Client
```

---

## 11. Complete Example

### Request

```text
POST /enquiries HTTP/1.1
Content-Type: application/json

{
    "name": "Roxie",
    "question": "What time does school close?"
}
```

### Breaking it down

```text
POST /enquiries HTTP/1.1
        ↓
Request line

Content-Type: application/json
        ↓
Header

{
    "name": "Roxie",
    "question": "What time does school close?"
}
        ↓
Request body
```

### Response

```text
HTTP/1.1 201 Created
Content-Type: application/json

{
    "message": "Enquiry saved successfully"
}
```

```text
HTTP/1.1 201 Created
        ↓
Status line

Content-Type: application/json
        ↓
Response header

{
    "message": "Enquiry saved successfully"
}
        ↓
Response body
```

## Core HTTP Flow

```text
CLIENT
   │
   │ HTTP REQUEST
   │
   │ Method + Path + Headers + Body
   ↓
SERVER
   │
   │ Processes request
   ↓
   │ HTTP RESPONSE
   │
   │ Status + Headers + Body
   ↓
CLIENT
```

### Key takeaway

**HTTP is the communication protocol.**

The **client sends a request**, and the **server sends a response**.

The request tells the server **what the client wants and where**, while the response tells the client **what happened and provides the result/data**.

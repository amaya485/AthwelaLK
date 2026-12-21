# AthwelaLK - Backend API Documentation

Group 1 - C-Clarke International Institute

Backend: FastAPI (Python). Interactive documentation is generated automatically at `/docs` (Swagger UI) and `/redoc` when the backend is running.

## 1. General information

| Item | Value |
|---|---|
| Base URL (local) | `http://localhost:8000` |
| API prefix | `/api/v1` (all endpoints below except the Health group) |
| Data format | JSON (`application/json`); file endpoints use `multipart/form-data` or file download |
| Authentication | JWT bearer token: `Authorization: Bearer <token>`, obtained from `POST /api/v1/auth/login` or `/auth/register` |
| Roles | `citizen` (normal user) and `admin` |
| Languages | English (`en`), Sinhala (`si`), Tamil (`ta`) |
| Pagination | List endpoints accept page parameters and return a list response (`items` and totals) |

**Access levels used below:** **Public** = no login needed; **User** = logged-in citizen or admin; **Admin** = admin role only; **Optional** = works with or without login.

**Common status codes:** `200` OK, `201` Created, `401` Unauthorized (missing or invalid token), `403` Forbidden (not allowed, blocked user or disabled feature), `404` Not found, `422` Validation error, `501` Not implemented.

## 2. Health

| Method | Endpoint | Access | Description |
|---|---|---|---|
| GET | `/` | Public | Home message confirming the API is running |
| GET | `/health` | Public | Service health check |
| GET | `/health/db` | Public | Database connection health check |

## 3. Account and authentication

| Method | Endpoint | Access | Description |
|---|---|---|---|
| POST | `/api/v1/auth/register` | Public | Register a new citizen account; returns a token and user (201). Rate limited |
| POST | `/api/v1/auth/login` | Public | Log in with email and password; returns a token and user. Rate limited |
| GET | `/api/v1/auth/me` | User | Get the current user's profile |
| PATCH | `/api/v1/auth/me` | User | Update profile details (for example name, preferred language) |
| POST | `/api/v1/auth/change-password` | User | Change the current user's password |
| GET | `/api/v1/me/usage` | User | Current plan, credits and message usage of the user |

## 4. Government services knowledge base (public)

| Method | Endpoint | Access | Description |
|---|---|---|---|
| GET | `/api/v1/services` | Public | List and search government services (filter by department, text query; language aware) |
| GET | `/api/v1/services/{service_id}` | Public | Service details including department, requirements and forms |
| GET | `/api/v1/services/{service_id}/checklist` | Public | Required-documents checklist for a service and scenario (for example first time, renewal, lost or damaged) |
| GET | `/api/v1/departments` | Public | List departments |
| GET | `/api/v1/departments/{department_id}` | Public | Department details |
| GET | `/api/v1/offices` | Public | List and filter offices (by department, district, service) |
| GET | `/api/v1/offices/{office_id}` | Public | Office details with address, opening hours, phone and map coordinates |

## 5. AI chat

All chat endpoints require login. A user can only access their own conversations.

| Method | Endpoint | Access | Description |
|---|---|---|---|
| GET | `/api/v1/chat/conversations` | User | List the user's conversations |
| POST | `/api/v1/chat/conversations` | User | Start a new, empty conversation (201) |
| GET | `/api/v1/chat/conversations/{conversation_id}` | User | Get a conversation with its messages |
| PATCH | `/api/v1/chat/conversations/{conversation_id}` | User | Rename a conversation |
| DELETE | `/api/v1/chat/conversations/{conversation_id}` | User | Delete a conversation |
| POST | `/api/v1/chat/messages` | User | Send a message in a new or existing conversation; returns the AI reply with sources and suggestions (201) |
| POST | `/api/v1/chat/conversations/{conversation_id}/messages` | User | Send a message in a given conversation (201) |
| POST | `/api/v1/chat/conversations/{conversation_id}/checklist` | User | Create a checklist from a conversation (201) |

## 6. Checklists

All checklist endpoints require login and only return the user's own checklists.

| Method | Endpoint | Access | Description |
|---|---|---|---|
| GET | `/api/v1/checklists` | User | List checklists; optional `status` filter (`todo` or `done`) |
| GET | `/api/v1/checklists/{checklist_id}` | User | Checklist details with items |
| PATCH | `/api/v1/checklists/{checklist_id}` | User | Rename a checklist |
| DELETE | `/api/v1/checklists/{checklist_id}` | User | Delete a checklist |
| PATCH | `/api/v1/checklists/{checklist_id}/items/{item_id}` | User | Tick or untick an item |
| POST | `/api/v1/checklists/{checklist_id}/done` | User | Mark the whole checklist as done |
| POST | `/api/v1/checklists/{checklist_id}/reopen` | User | Reopen a completed checklist |
| GET | `/api/v1/checklists/{checklist_id}/items/{item_id}/guide` | User | "How to fill" guide for an item |

## 7. Government documents

Requires the `doc_download` feature to be enabled by an admin.

| Method | Endpoint | Access | Description |
|---|---|---|---|
| GET | `/api/v1/documents` | Public | List and search published documents and forms |
| GET | `/api/v1/documents/{document_id}/download` | Public | Download a document file |

## 8. Q&A and contact

| Method | Endpoint | Access | Description |
|---|---|---|---|
| GET | `/api/v1/qa` | Public | List visible public questions and answers (search with `q`). Requires the `qa` feature |
| POST | `/api/v1/qa` | Optional | Submit a question (201). Spam protected. Requires the `qa` feature |
| POST | `/api/v1/contact` | Public | Send a contact message to the admins (201). Spam protected |

## 9. Public information and voice

| Method | Endpoint | Access | Description |
|---|---|---|---|
| GET | `/api/v1/stats/public` | Public | Public statistics shown on the landing page |
| GET | `/api/v1/features` | Public | Which features are currently enabled |
| GET | `/api/v1/plans` | Public | Available subscription plans and limits |
| GET | `/api/v1/voice/capabilities` | Public | Whether server-side voice transcription is available |
| POST | `/api/v1/voice/transcribe` | User | Upload an audio file and receive text (`501` if not available on the server) |

## 10. Admin endpoints

All endpoints in this section require the **admin** role (`403` for other users).

### 10.1 Dashboard and users

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/admin/dashboard` | Totals and overview statistics |
| GET | `/api/v1/admin/users` | List users (paged, search by name with `q`) |
| GET | `/api/v1/admin/users/{user_id}` | User details |
| PATCH | `/api/v1/admin/users/{user_id}` | Update a user (role, plan, block, limits, note) |
| DELETE | `/api/v1/admin/users/{user_id}` | Delete a user |
| GET | `/api/v1/admin/users/{user_id}/conversations/{conversation_id}` | Read a user's conversation |

### 10.2 Plans, features and sources

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/admin/plans` | List plans |
| POST | `/api/v1/admin/plans` | Create a plan (201) |
| PUT | `/api/v1/admin/plans/{plan_id}` | Update a plan |
| DELETE | `/api/v1/admin/plans/{plan_id}` | Delete a plan |
| GET | `/api/v1/admin/features` | List feature flags |
| PATCH | `/api/v1/admin/features/{key}` | Enable or disable a feature |
| GET | `/api/v1/admin/sources` | List official source websites |
| POST | `/api/v1/admin/sources` | Add a source (201) |
| PUT | `/api/v1/admin/sources/{source_id}` | Update a source |
| DELETE | `/api/v1/admin/sources/{source_id}` | Delete a source |
| POST | `/api/v1/admin/sources/{source_id}/sync` | Sync one source |
| POST | `/api/v1/admin/sources-sync-all` | Sync all sources |

### 10.3 Q&A and contact messages

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/admin/qa` | List questions (`unanswered` filter) |
| PATCH | `/api/v1/admin/qa/{question_id}` | Answer or hide a question |
| DELETE | `/api/v1/admin/qa/{question_id}` | Delete a question |
| GET | `/api/v1/admin/messages` | List contact messages |
| PATCH | `/api/v1/admin/messages/{contact_id}/read` | Mark a message as read |
| DELETE | `/api/v1/admin/messages/{contact_id}` | Delete a message |

### 10.4 Knowledge base management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/admin/departments` | List departments |
| POST | `/api/v1/admin/departments` | Create a department (201) |
| PUT | `/api/v1/admin/departments/{department_id}` | Update a department |
| DELETE | `/api/v1/admin/departments/{department_id}` | Delete a department |
| GET | `/api/v1/admin/services` | List services (paged, search with `q`) |
| GET | `/api/v1/admin/services/{service_id}` | Service with requirements and forms |
| POST | `/api/v1/admin/services` | Create a service (201) |
| PUT | `/api/v1/admin/services/{service_id}` | Update a service |
| DELETE | `/api/v1/admin/services/{service_id}` | Delete a service |
| POST | `/api/v1/admin/services/{service_id}/requirements` | Add a requirement to a service (201) |
| PUT | `/api/v1/admin/service-requirements/{service_requirement_id}` | Update a service requirement |
| DELETE | `/api/v1/admin/service-requirements/{service_requirement_id}` | Remove a service requirement |
| POST | `/api/v1/admin/services/{service_id}/forms` | Add a form to a service (201) |
| PUT | `/api/v1/admin/forms/{form_id}` | Update a form |
| DELETE | `/api/v1/admin/forms/{form_id}` | Delete a form |
| GET | `/api/v1/admin/forms/{form_id}/guide` | Get the "how to fill" guide of a form |
| PUT | `/api/v1/admin/forms/{form_id}/guide` | Set the guide of a form |
| PUT | `/api/v1/admin/documents/{document_id}/guide` | Set the guide of a document |
| GET | `/api/v1/admin/offices` | List offices |
| POST | `/api/v1/admin/offices` | Create an office (201) |
| PUT | `/api/v1/admin/offices/{office_id}` | Update an office |
| DELETE | `/api/v1/admin/offices/{office_id}` | Delete an office |

### 10.5 Document management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/v1/admin/documents` | List documents (paged, search with `q`) |
| POST | `/api/v1/admin/documents/upload` | Upload a document file (201, multipart) |
| POST | `/api/v1/admin/documents/import-url` | Import a document from an official URL (201) |
| POST | `/api/v1/admin/documents/discover` | Discover downloadable document links on a page |
| PATCH | `/api/v1/admin/documents/{document_id}` | Update document details |
| POST | `/api/v1/admin/documents/{document_id}/refresh` | Re-download a document from its source |
| DELETE | `/api/v1/admin/documents/{document_id}` | Delete a document |

## 11. Error format

Errors are returned in one consistent JSON format with an error code and a human-readable message (see `athwelalk-backend/docs/API_CONVENTIONS.md`).

## 12. Example

```http
POST /api/v1/auth/login
Content-Type: application/json

{ "email": "user@example.com", "password": "your-password" }
```

The response contains an access token. Send it on later requests:

```http
GET /api/v1/checklists
Authorization: Bearer <token>
```

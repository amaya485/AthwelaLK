# AthwelaLK - Database Design Documentation (ER Diagram)

Group 1 - C-Clarke International Institute

This document describes the PostgreSQL database of AthwelaLK. It is generated from the SQLAlchemy models in `athwelalk-backend/app/models/pg_models.py` and `ext_models.py`, so it matches the implemented schema. The database has **27 tables**.

## 1. ER Diagram

The diagram below uses Mermaid, which GitHub renders automatically. `PK` = primary key, `FK` = foreign key, `UK` = unique. Cardinality uses crow's-foot notation (`||` exactly one, `o|` zero or one, `o{` zero or many, `|{` one or many).

```mermaid
erDiagram
    ai_queries {
        int query_id PK
        int user_id FK
        int service_id FK
        text question_redacted 
        text answer_redacted 
        datetime created_at 
    }
    application_requirements {
        int app_req_id PK
        int application_id FK
        int service_requirement_id FK
        string status 
    }
    applications {
        int application_id PK
        int user_id FK
        int service_id FK
        string scenario 
        date target_date 
        datetime created_at 
    }
    chat_messages {
        int message_id PK
        int conversation_id FK
        string role 
        text content 
        json sources 
        json suggestions 
        json meta 
        datetime created_at 
    }
    checklist_items {
        int item_id PK
        int checklist_id FK
        int sort_order 
        string text 
        text where_to_get 
        int document_id FK
        string form_url 
        text fill_guide 
        boolean is_done 
    }
    checklists {
        int checklist_id PK
        int user_id FK
        int conversation_id FK
        int service_id FK
        string title 
        text summary 
        string status 
        datetime created_at 
        datetime updated_at 
        datetime completed_at 
    }
    contact_messages {
        int contact_id PK
        string name 
        string email 
        text message 
        boolean is_read 
        datetime created_at 
    }
    conversations {
        int conversation_id PK
        int user_id FK
        string title 
        string language 
        int service_id FK
        string scenario 
        datetime created_at 
        datetime updated_at 
    }
    departments {
        int department_id PK
        string department_name UK
        string department_name_si 
        string department_name_ta 
        string website 
        string phone 
        string email 
    }
    document_check_results {
        int check_id PK
        int app_req_id FK
        string status 
        text generic_notes_no_personal_data 
        datetime checked_at 
    }
    feature_flags {
        string key PK
        string label 
        string description 
        boolean is_enabled 
        datetime updated_at 
    }
    form_guides {
        int guide_id PK
        int form_id FK
        int document_id FK
        string title 
        text steps 
        text tips 
    }
    forms {
        int form_id PK
        int service_id FK
        string form_name 
        string form_name_si 
        string form_name_ta 
        string form_url 
    }
    gov_documents {
        int document_id PK
        string title 
        text description 
        string category 
        string source_name 
        string source_url 
        string file_name 
        string file_path 
        string mime_type 
        bigint size_bytes 
        text content_text 
        string content_hash 
        int service_id FK
        boolean is_published 
        date last_verified_date 
        datetime fetched_at 
        int refresh_hours 
        datetime created_at 
        datetime updated_at 
    }
    knowledge_base_references {
        int ref_id PK
        int service_id FK
        int requirement_id FK
        string source_title 
        string source_url 
        date last_verified 
        text notes 
    }
    notifications {
        int notification_id PK
        int user_id FK
        int application_id FK
        string message 
        date remind_date 
        boolean is_read 
        datetime created_at 
    }
    office_services {
        int office_id PK,FK
        int service_id PK,FK
    }
    offices {
        int office_id PK
        int department_id FK
        string office_name 
        string office_name_si 
        string office_name_ta 
        string address 
        string address_si 
        string address_ta 
        string district 
        decimal latitude 
        decimal longitude 
        string opening_hours 
        string phone 
    }
    plans {
        int plan_id PK
        string name UK
        text description 
        int monthly_credits 
        int daily_message_limit 
        int data_limit_mb 
        string price_label 
        boolean is_default 
        datetime created_at 
    }
    qa_questions {
        int question_id PK
        int user_id FK
        string author_name 
        text question 
        text answer 
        datetime answered_at 
        boolean is_visible 
        datetime created_at 
    }
    requirements {
        int requirement_id PK
        string title 
        string title_si 
        string title_ta 
        text description 
        text description_si 
        text description_ta 
        text how_to_obtain 
        text how_to_obtain_si 
        text how_to_obtain_ta 
        string official_source_url 
        date last_verified_date 
    }
    service_requirements {
        int service_requirement_id PK
        int service_id FK
        int requirement_id FK
        string scenario 
        boolean is_mandatory 
    }
    services {
        int service_id PK
        int department_id FK
        string service_name 
        string service_name_si 
        string service_name_ta 
        text description 
        text description_si 
        text description_ta 
        int processing_days 
        string official_source_url 
        date last_verified_date 
        datetime created_at 
    }
    source_domains {
        int source_id PK
        string name 
        string domain UK
        boolean is_enabled 
        string start_url 
        datetime last_synced_at 
        string last_sync_note 
    }
    usage_events {
        int event_id PK
        int user_id FK
        string kind 
        int credits 
        bigint data_bytes 
        string detail 
        datetime created_at 
    }
    user_profiles {
        int user_id PK,FK
        int plan_id FK
        boolean is_blocked 
        int credits_override 
        int daily_limit_override 
        int data_limit_mb_override 
        text admin_note 
        datetime last_active_at 
    }
    users {
        int user_id PK
        string full_name 
        string email UK
        string password_hash 
        string role 
        string language 
        datetime created_at 
    }
    users |o--o{ ai_queries : "user_id"
    services |o--o{ ai_queries : "service_id"
    applications ||--o{ application_requirements : "application_id"
    service_requirements ||--o{ application_requirements : "service_requirement_id"
    users ||--o{ applications : "user_id"
    services ||--o{ applications : "service_id"
    conversations ||--o{ chat_messages : "conversation_id"
    checklists ||--o{ checklist_items : "checklist_id"
    gov_documents |o--o{ checklist_items : "document_id"
    users ||--o{ checklists : "user_id"
    conversations |o--o{ checklists : "conversation_id"
    services |o--o{ checklists : "service_id"
    users ||--o{ conversations : "user_id"
    services |o--o{ conversations : "service_id"
    application_requirements ||--o{ document_check_results : "app_req_id"
    forms |o--o{ form_guides : "form_id"
    gov_documents |o--o{ form_guides : "document_id"
    services ||--o{ forms : "service_id"
    services |o--o{ gov_documents : "service_id"
    services ||--o{ knowledge_base_references : "service_id"
    requirements |o--o{ knowledge_base_references : "requirement_id"
    users ||--o{ notifications : "user_id"
    applications |o--o{ notifications : "application_id"
    offices ||--o{ office_services : "office_id"
    services ||--o{ office_services : "service_id"
    departments ||--o{ offices : "department_id"
    users |o--o{ qa_questions : "user_id"
    services ||--o{ service_requirements : "service_id"
    requirements ||--o{ service_requirements : "requirement_id"
    departments ||--o{ services : "department_id"
    users ||--o{ usage_events : "user_id"
    users ||--o| user_profiles : "user_id"
    plans |o--o{ user_profiles : "plan_id"
```

## 2. Relationships and Cardinality

| Parent table | Child table | Foreign key | Cardinality | On delete |
|---|---|---|---|---|
| users | ai_queries | user_id | One-to-Many | SET NULL |
| services | ai_queries | service_id | One-to-Many | SET NULL |
| applications | application_requirements | application_id | One-to-Many | CASCADE |
| service_requirements | application_requirements | service_requirement_id | One-to-Many | RESTRICT |
| users | applications | user_id | One-to-Many | CASCADE |
| services | applications | service_id | One-to-Many | RESTRICT |
| conversations | chat_messages | conversation_id | One-to-Many | CASCADE |
| checklists | checklist_items | checklist_id | One-to-Many | CASCADE |
| gov_documents | checklist_items | document_id | One-to-Many | SET NULL |
| users | checklists | user_id | One-to-Many | CASCADE |
| conversations | checklists | conversation_id | One-to-Many | SET NULL |
| services | checklists | service_id | One-to-Many | SET NULL |
| users | conversations | user_id | One-to-Many | CASCADE |
| services | conversations | service_id | One-to-Many | SET NULL |
| application_requirements | document_check_results | app_req_id | One-to-Many | CASCADE |
| forms | form_guides | form_id | One-to-Many | CASCADE |
| gov_documents | form_guides | document_id | One-to-Many | CASCADE |
| services | forms | service_id | One-to-Many | CASCADE |
| services | gov_documents | service_id | One-to-Many | SET NULL |
| services | knowledge_base_references | service_id | One-to-Many | CASCADE |
| requirements | knowledge_base_references | requirement_id | One-to-Many | CASCADE |
| users | notifications | user_id | One-to-Many | CASCADE |
| applications | notifications | application_id | One-to-Many | CASCADE |
| offices | office_services | office_id | One-to-Many | CASCADE |
| services | office_services | service_id | One-to-Many | CASCADE |
| departments | offices | department_id | One-to-Many | CASCADE |
| users | qa_questions | user_id | One-to-Many | SET NULL |
| services | service_requirements | service_id | One-to-Many | CASCADE |
| requirements | service_requirements | requirement_id | One-to-Many | RESTRICT |
| departments | services | department_id | One-to-Many | RESTRICT |
| users | usage_events | user_id | One-to-Many | CASCADE |
| users | user_profiles | user_id | One-to-One | CASCADE |
| plans | user_profiles | plan_id | One-to-Many | SET NULL |
| offices | services | office_services (office_id, service_id) | Many-to-Many | CASCADE |
| services | requirements | service_requirements (service_id, requirement_id, scenario) | Many-to-Many | CASCADE / RESTRICT |

Many-to-many relationships are resolved with the join tables `office_services` and `service_requirements`.

## 3. Table Definitions (entities, attributes, keys)

### ai_queries

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| query_id | INTEGER | PK | No | |
| user_id | INTEGER | FK -> users.user_id | Yes | |
| service_id | INTEGER | FK -> services.service_id | Yes | |
| question_redacted | TEXT | - | No | |
| answer_redacted | TEXT | - | Yes | |
| created_at | DATETIME | - | No | |

### application_requirements

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| app_req_id | INTEGER | PK | No | |
| application_id | INTEGER | FK -> applications.application_id | No | |
| service_requirement_id | INTEGER | FK -> service_requirements.service_requirement_id | No | |
| status | VARCHAR(20) | - | No | |

### applications

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| application_id | INTEGER | PK | No | |
| user_id | INTEGER | FK -> users.user_id | No | |
| service_id | INTEGER | FK -> services.service_id | No | |
| scenario | VARCHAR(50) | - | No | |
| target_date | DATE | - | Yes | |
| created_at | DATETIME | - | No | |

### chat_messages

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| message_id | INTEGER | PK | No | |
| conversation_id | INTEGER | FK -> conversations.conversation_id | No | |
| role | VARCHAR(10) | - | No | |
| content | TEXT | - | No | |
| sources | JSON | - | No | |
| suggestions | JSON | - | No | |
| meta | JSON | - | No | |
| created_at | DATETIME | - | No | |

### checklist_items

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| item_id | INTEGER | PK | No | |
| checklist_id | INTEGER | FK -> checklists.checklist_id | No | |
| sort_order | INTEGER | - | No | |
| text | VARCHAR(255) | - | No | |
| where_to_get | TEXT | - | Yes | |
| document_id | INTEGER | FK -> gov_documents.document_id | Yes | |
| form_url | VARCHAR(500) | - | Yes | |
| fill_guide | TEXT | - | Yes | |
| is_done | BOOLEAN | - | No | |

### checklists

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| checklist_id | INTEGER | PK | No | |
| user_id | INTEGER | FK -> users.user_id | No | |
| conversation_id | INTEGER | FK -> conversations.conversation_id | Yes | |
| service_id | INTEGER | FK -> services.service_id | Yes | |
| title | VARCHAR(200) | - | No | |
| summary | TEXT | - | Yes | |
| status | VARCHAR(10) | - | No | |
| created_at | DATETIME | - | No | |
| updated_at | DATETIME | - | No | |
| completed_at | DATETIME | - | Yes | |

### contact_messages

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| contact_id | INTEGER | PK | No | |
| name | VARCHAR(100) | - | No | |
| email | VARCHAR(250) | - | No | |
| message | TEXT | - | No | |
| is_read | BOOLEAN | - | No | |
| created_at | DATETIME | - | No | |

### conversations

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| conversation_id | INTEGER | PK | No | |
| user_id | INTEGER | FK -> users.user_id | No | |
| title | VARCHAR(200) | - | No | |
| language | VARCHAR(5) | - | No | |
| service_id | INTEGER | FK -> services.service_id | Yes | |
| scenario | VARCHAR(50) | - | Yes | |
| created_at | DATETIME | - | No | |
| updated_at | DATETIME | - | No | |

### departments

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| department_id | INTEGER | PK | No | |
| department_name | VARCHAR(150) | UNIQUE | No | |
| department_name_si | VARCHAR(250) | - | Yes | |
| department_name_ta | VARCHAR(250) | - | Yes | |
| website | VARCHAR(255) | - | Yes | |
| phone | VARCHAR(30) | - | Yes | |
| email | VARCHAR(150) | - | Yes | |

### document_check_results

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| check_id | INTEGER | PK | No | |
| app_req_id | INTEGER | FK -> application_requirements.app_req_id | No | |
| status | VARCHAR(30) | - | No | |
| generic_notes_no_personal_data | TEXT | - | Yes | |
| checked_at | DATETIME | - | No | |

### feature_flags

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| key | VARCHAR(50) | PK | No | |
| label | VARCHAR(100) | - | No | |
| description | VARCHAR(255) | - | Yes | |
| is_enabled | BOOLEAN | - | No | |
| updated_at | DATETIME | - | No | |

### form_guides

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| guide_id | INTEGER | PK | No | |
| form_id | INTEGER | FK -> forms.form_id | Yes | |
| document_id | INTEGER | FK -> gov_documents.document_id | Yes | |
| title | VARCHAR(200) | - | No | |
| steps | TEXT | - | No | |
| tips | TEXT | - | Yes | |

### forms

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| form_id | INTEGER | PK | No | |
| service_id | INTEGER | FK -> services.service_id | No | |
| form_name | VARCHAR(150) | - | No | |
| form_name_si | VARCHAR(250) | - | Yes | |
| form_name_ta | VARCHAR(250) | - | Yes | |
| form_url | VARCHAR(255) | - | No | |

### gov_documents

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| document_id | INTEGER | PK | No | |
| title | VARCHAR(200) | - | No | |
| description | TEXT | - | Yes | |
| category | VARCHAR(60) | - | Yes | |
| source_name | VARCHAR(150) | - | Yes | |
| source_url | VARCHAR(500) | - | Yes | |
| file_name | VARCHAR(255) | - | Yes | |
| file_path | VARCHAR(500) | - | Yes | |
| mime_type | VARCHAR(100) | - | Yes | |
| size_bytes | BIGINT | - | No | |
| content_text | TEXT | - | Yes | |
| content_hash | VARCHAR(64) | - | Yes | |
| service_id | INTEGER | FK -> services.service_id | Yes | |
| is_published | BOOLEAN | - | No | |
| last_verified_date | DATE | - | Yes | |
| fetched_at | DATETIME | - | Yes | |
| refresh_hours | INTEGER | - | Yes | |
| created_at | DATETIME | - | No | |
| updated_at | DATETIME | - | No | |

### knowledge_base_references

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| ref_id | INTEGER | PK | No | |
| service_id | INTEGER | FK -> services.service_id | No | |
| requirement_id | INTEGER | FK -> requirements.requirement_id | Yes | |
| source_title | VARCHAR(255) | - | No | |
| source_url | VARCHAR(255) | - | No | |
| last_verified | DATE | - | Yes | |
| notes | TEXT | - | Yes | |

### notifications

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| notification_id | INTEGER | PK | No | |
| user_id | INTEGER | FK -> users.user_id | No | |
| application_id | INTEGER | FK -> applications.application_id | Yes | |
| message | VARCHAR(255) | - | No | |
| remind_date | DATE | - | Yes | |
| is_read | BOOLEAN | - | No | |
| created_at | DATETIME | - | No | |

### office_services

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| office_id | INTEGER | PK, FK -> offices.office_id | No | |
| service_id | INTEGER | PK, FK -> services.service_id | No | |

### offices

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| office_id | INTEGER | PK | No | |
| department_id | INTEGER | FK -> departments.department_id | No | |
| office_name | VARCHAR(150) | - | No | |
| office_name_si | VARCHAR(250) | - | Yes | |
| office_name_ta | VARCHAR(250) | - | Yes | |
| address | VARCHAR(255) | - | Yes | |
| address_si | VARCHAR(400) | - | Yes | |
| address_ta | VARCHAR(400) | - | Yes | |
| district | VARCHAR(50) | - | Yes | |
| latitude | NUMERIC(9, 6) | - | Yes | |
| longitude | NUMERIC(9, 6) | - | Yes | |
| opening_hours | VARCHAR(100) | - | Yes | |
| phone | VARCHAR(30) | - | Yes | |

### plans

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| plan_id | INTEGER | PK | No | |
| name | VARCHAR(50) | UNIQUE | No | |
| description | TEXT | - | Yes | |
| monthly_credits | INTEGER | - | No | |
| daily_message_limit | INTEGER | - | No | |
| data_limit_mb | INTEGER | - | No | |
| price_label | VARCHAR(50) | - | No | |
| is_default | BOOLEAN | - | No | |
| created_at | DATETIME | - | No | |

### qa_questions

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| question_id | INTEGER | PK | No | |
| user_id | INTEGER | FK -> users.user_id | Yes | |
| author_name | VARCHAR(100) | - | No | |
| question | TEXT | - | No | |
| answer | TEXT | - | Yes | |
| answered_at | DATETIME | - | Yes | |
| is_visible | BOOLEAN | - | No | |
| created_at | DATETIME | - | No | |

### requirements

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| requirement_id | INTEGER | PK | No | |
| title | VARCHAR(150) | - | No | |
| title_si | VARCHAR(250) | - | Yes | |
| title_ta | VARCHAR(250) | - | Yes | |
| description | TEXT | - | Yes | |
| description_si | TEXT | - | Yes | |
| description_ta | TEXT | - | Yes | |
| how_to_obtain | TEXT | - | Yes | |
| how_to_obtain_si | TEXT | - | Yes | |
| how_to_obtain_ta | TEXT | - | Yes | |
| official_source_url | VARCHAR(255) | - | Yes | |
| last_verified_date | DATE | - | Yes | |

### service_requirements

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| service_requirement_id | INTEGER | PK | No | |
| service_id | INTEGER | FK -> services.service_id | No | |
| requirement_id | INTEGER | FK -> requirements.requirement_id | No | |
| scenario | VARCHAR(50) | - | No | |
| is_mandatory | BOOLEAN | - | No | |

### services

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| service_id | INTEGER | PK | No | |
| department_id | INTEGER | FK -> departments.department_id | No | |
| service_name | VARCHAR(150) | - | No | |
| service_name_si | VARCHAR(250) | - | Yes | |
| service_name_ta | VARCHAR(250) | - | Yes | |
| description | TEXT | - | Yes | |
| description_si | TEXT | - | Yes | |
| description_ta | TEXT | - | Yes | |
| processing_days | INTEGER | - | Yes | |
| official_source_url | VARCHAR(255) | - | Yes | |
| last_verified_date | DATE | - | Yes | |
| created_at | DATETIME | - | No | |

### source_domains

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| source_id | INTEGER | PK | No | |
| name | VARCHAR(150) | - | No | |
| domain | VARCHAR(150) | UNIQUE | No | |
| is_enabled | BOOLEAN | - | No | |
| start_url | VARCHAR(500) | - | Yes | |
| last_synced_at | DATETIME | - | Yes | |
| last_sync_note | VARCHAR(300) | - | Yes | |

### usage_events

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| event_id | INTEGER | PK | No | |
| user_id | INTEGER | FK -> users.user_id | No | |
| kind | VARCHAR(30) | - | No | |
| credits | INTEGER | - | No | |
| data_bytes | BIGINT | - | No | |
| detail | VARCHAR(255) | - | Yes | |
| created_at | DATETIME | - | No | |

### user_profiles

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| user_id | INTEGER | PK, FK -> users.user_id | No | |
| plan_id | INTEGER | FK -> plans.plan_id | Yes | |
| is_blocked | BOOLEAN | - | No | |
| credits_override | INTEGER | - | Yes | |
| daily_limit_override | INTEGER | - | Yes | |
| data_limit_mb_override | INTEGER | - | Yes | |
| admin_note | TEXT | - | Yes | |
| last_active_at | DATETIME | - | Yes | |

### users

| Column | Type | Key | Nullable | Notes |
|---|---|---|---|---|
| user_id | INTEGER | PK | No | |
| full_name | VARCHAR(150) | - | No | |
| email | VARCHAR(250) | UNIQUE | No | |
| password_hash | VARCHAR(255) | - | No | |
| role | VARCHAR(20) | - | No | |
| language | VARCHAR(10) | - | No | |
| created_at | DATETIME | - | No | |

## 4. Database view

`v_application_progress` calculates, per application, the total checklist items, completed items and completion percentage from `applications` and `application_requirements`.

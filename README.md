# MindPal - AI Mental Health System

## Project Description

*   **Project Goal:** To create an intelligent platform that helps users monitor, understand, and manage their emotional well-being.
*   **Core Technology:** Integration of **Artificial Intelligence (AI)**, specifically **Natural Language Processing (NLP)**, and a robust **Database Management System (DBMS)**.
*   **Functionality:**
    *   Analyzes user-generated text (journal entries) via **sentiment and emotion detection**.
    *   Provides data-driven insights and generates **personalized coping strategy recommendations**.
    *   Supports both **structured and unstructured data** storage in a hybrid environment.
*   **Societal Contribution:** Promotes **self-care, stress management, and emotional resilience** to address the prevalence of mental health issues among professionals and students.
*   **Addressing Limitations of Existing Systems:** Our system provides real-time, data-driven support by interpreting **emotional nuances**, unlike static survey-based or simple mood-tracking apps.
*   **Robust Hybrid Database Architecture:** We employ a **RDBMS/NoSQL hybrid** to efficiently manage both structured data (trends, user profiles) and scalable, unstructured data (raw journal text, NLP logs).

## Project Timeline

| Phase | Task | W1 | W2 | W3 | W4 | W5 | W6 | W7 | W8 | W9 | W10 | W11 | W12 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Research** | Topic Selection & Synopsis | █ | █ | █ | █ | | | | | | | | |
| **Research** | Literature Study & Requirements | | █ | █ | █ | █ | █ | | | | | | |
| **Development** | Data Collection & Preprocessing | | | █ | █ | █ | █ | | | | | | |
| **Development** | Backend & Database Development | | | | █ | █ | █ | █ | █ | █ | | | |
| **Development** | Core Logic & AI Integration | | | | | █ | █ | █ | █ | | | | |
| **Development** | Frontend Development | | | | | | | █ | █ | █ | █ | █ | |
| **Testing** | Testing & Performance Evaluation | | | | | | | █ | █ | █ | █ | █ | █ |
| **Documentation** | Documentation & Final Review | | | | | | | | | █ | █ | █ | █ |

## Team Roles

1.  **B V VINITH – AI + System Design**
    *   Oversees architecture
    *   Develops NLP + forecasting models
    *   Designs DFDs, activity diagrams, UML
    *   Integrates model pipeline

2.  **SANEHA SHARMA – Backend & Data Engineer**
    *   Builds data ingestion pipelines
    *   Implements cleaning, normalization, and storage
    *   Manages Kafka/DB schemas
    *   API endpoints for dashboard

3.  **K S SHAMITH RAJ – Frontend & UX**
    *   Develops SME dashboard
    *   Creates visualizations (hype cycles, trend charts)
    *   Handles UI/UX flow
    *   Implements user interaction features

4.  **JUNED BABA – Automation & Integrations**
    *   Connects with Meta/Google APIs
    *   Implements automated campaign execution
    *   Creates monitoring & logging system
    *   Works on feedback loop integration

## Requirement Specification

### Functional Requirements

1.  **User Authentication & Profile Management**
    *   Secure login/registration via email or Google OAuth.
    *   User profile management.
2.  **Journaling & Sentiment Analysis**
    *   Create, edit, and delete journal entries.
    *   Real-time NLP analysis for sentiment and emotion detection.
3.  **Dashboard & Visualization**
    *   Interactive dashboard displaying mood trends and emotion distribution.
    *   Historical data visualization.
4.  **Recommendations & Coping Strategies**
    *   Personalized coping strategy recommendations based on detected mood.
    *   Access to a curated library of self-care resources.
5.  **Data Management**
    *   Hybrid storage: Structured data in SQL, unstructured journal text in NoSQL (MongoDB).

### Non-Functional Requirements

1.  **Scalability:** The system utilizes a hybrid database approach (SQL + NoSQL) to efficiently handle growing volumes of structured user data and unstructured journal entries.
2.  **Performance:** The prompt response of the NLP model ensures real-time sentiment analysis and feedback.
3.  **Security:** Implementation of Google OAuth ensures secure user authentication.
4.  **Usability:** The interface is designed to be intuitive and accessible, catering to users seeking mental health support.
5.  **Reliability:** The application is designed for high availability to ensure users can access support when needed.
6.  **Maintainability:** Modular architecture (Frontend/Backend separation) allows for easy updates and maintenance.

## Use Case Diagram

```mermaid
graph LR
    %% Styles
    classDef actorStyle fill:#fff59d,stroke:#fbc02d,stroke-width:2px,color:black,shape:rect;
    classDef usecaseStyle fill:#fff,stroke:#455a64,stroke-width:2px,color:black,rx:20,ry:20;
    linkStyle default stroke-width:2px,fill:none,stroke:black;

    %% Nodes
    User[User]:::actorStyle
    Admin[Admin]:::actorStyle
    AISystem[AI System]:::actorStyle

    WriteJournal([Write Journal Entry]):::usecaseStyle
    LoginRegister([Login/Register]):::usecaseStyle
    ViewRecs([View Recommendations]):::usecaseStyle
    Analyze([Analyze Sentiment]):::usecaseStyle
    ViewDash([View Dashboard]):::usecaseStyle
    GenRecs([Generate Recommendations]):::usecaseStyle
    ManageUsers([Manage Users]):::usecaseStyle
    MonitorSystem([Monitor System]):::usecaseStyle

    %% Relationships
    User --> WriteJournal
    User --> LoginRegister
    User --> ViewRecs
    User --> ViewDash

    WriteJournal -.->|include| Analyze
    ViewRecs -.->|include| Analyze

    AISystem --> Analyze
    AISystem --> GenRecs

    Admin --> ManageUsers
    Admin --> MonitorSystem
```

## Sequence Diagram

```mermaid
sequenceDiagram
    actor User
    participant Frontend as Frontend (React)
    participant Backend as Backend (FastAPI)
    participant DB as Database (SQL/NoSQL)
    participant AI as AI Model (NLP)

    User->>Frontend: Writes Journal Entry
    Frontend->>Backend: POST /api/journals
    Backend->>AI: Analyze Text (Sentiment/Emotion)
    AI-->>Backend: Return Analysis Result
    Backend->>DB: Save Entry + Analysis
    DB-->>Backend: Confirm Save
    Backend-->>Frontend: Return Success + Insights
    Frontend-->>User: Display Insights & Recommendations
```

## Data Flow Diagram - Level 0 (Context Diagram)

```mermaid
graph TD
    %% Styles
    classDef entity fill:#e1f5fe,stroke:#01579b,stroke-width:3px,color:#01579b,font-weight:bold,font-size:16px;
    classDef process fill:#f3e5f5,stroke:#7b1fa2,stroke-width:3px,color:#4a148c,font-weight:bold,font-size:16px;
    linkStyle default stroke-width:2px,fill:none,stroke:#333;

    %% Entities
    U[User]:::entity
    A[Admin]:::entity
    API[External Service Providers]:::entity

    %% Process 0
    P0((0<br/>MindPal System)):::process

    %% Data Flows
    U -->|User Credentials, Journal Data| P0
    P0 -->|Auth Status, Mood Insights, Recommendations| U

    A -->|Admin Credentials, Config Data| P0
    P0 -->|System Reports, User Stats| A

    P0 -->|Auth Request, Analysis Request| API
    API -->|Auth Token, Sentiment Data| P0
```

## Data Flow Diagram - Level 1

```mermaid
graph TD
    %% Entities
    U[User]
    A[Admin]
    API[External APIs]

    %% Processes
    P1((1.0<br/>Auth Management))
    P2((2.0<br/>Journal Management))
    P3((3.0<br/>Sentiment Analysis))
    P4((4.0<br/>Recommendation Engine))
    P5((5.0<br/>Dashboard Reporting))

    %% Data Stores
    D1[(D1 User DB<br/>MySQL)]
    D2[(D2 Journal DB<br/>MongoDB)]
    D3[(D3 Analysis DB<br/>MongoDB)]

    %% Connections
    U -->|Login/Register| P1
    P1 -->|Verify/Create| D1
    P1 <-->|Auth Request/Token| API
    P1 -->|Session Token| U

    U -->|Write/Edit Entry| P2
    P2 -->|Save Entry| D2
    P2 -->|Trigger Analysis| P3

    P3 -->|Fetch Entry Text| D2
    P3 <-->|NLP Request/Response| API
    P3 -->|Save Sentiment/Emotion| D3
    P3 -->|Trigger Recs| P4

    P4 -->|Fetch Analysis| D3
    P4 -->|Save User Strategies| D1
    P4 -->|Recommended Strategies| P5

    U -->|View Request| P5
    P5 -->|Fetch User Data| D1
    P5 -->|Fetch Journal History| D2
    P5 -->|Fetch Analysis Trends| D3
    P5 -->|Charts & Insights| U

    A -->|View Reports| P5
```

## System Design: Database Design

```mermaid
erDiagram
    %% Relational Data (MySQL)
    USERS {
        int user_id PK
        varchar username
        varchar email
        varchar password_hash
        timestamp created_at
        timestamp last_login
    }

    USER_PROFILE {
        int profile_id PK
        int user_id FK
        jsonb preferences
        text bio
        varchar avatar_url
    }

    %% Unstructured Data (MongoDB)
    JOURNALS {
        ObjectId _id PK
        int user_id FK
        text content
        array tags
        timestamp created_at
        timestamp updated_at
    }

    ANALYSIS_LOGS {
        ObjectId _id PK
        ObjectId journal_id FK
        float sentiment_score
        jsonb emotion_breakdown
        array keywords
        timestamp analyzed_at
    }

    RECOMMENDATIONS {
        ObjectId _id PK
        int user_id FK
        ObjectId analysis_id FK
        text strategy_content
        varchar category
        boolean is_viewed
        timestamp generated_at
    }

    %% Relationships
    USERS ||--|| USER_PROFILE : "has"
    USERS ||--o{ JOURNALS : "writes"
    USERS ||--o{ RECOMMENDATIONS : "receives"
    JOURNALS ||--|| ANALYSIS_LOGS : "generates"
    ANALYSIS_LOGS ||--o{ RECOMMENDATIONS : "triggers"
```

## Testing Documentation

### 1. Testing: Unit Testing

| Test Description | Test Steps | Test ID | Input Data | Expected Results | Actual Results | Execution Status | Bugs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Password Hashing Validation** | 1. Import `get_password_hash` & `verify`.<br>2. Hash a test password.<br>3. Verify hash matches input. | U01 | Password: "SecurePass123" | Hash generated & verification returns True | Hash generated, Verified successfully | **PASS** | None |
| **Emotion Recommendation Engine** | 1. Call `get_recommendations("Sadness")`.<br>2. Check returned list length.<br>3. Verify content relevance. | U02 | Emotion: "Sadness" | List of 4 distinct coping strategies | 4 Relevant strategies returned | **PASS** | None |
| **Gemini API Configuration** | 1. Load settings.<br>2. Check `GEMINI_API_KEY` variable.<br>3. Verify it's not None/Empty. | U03 | `.env` file | API Key string loaded successfully | Key Loaded | **PASS** | None |
| **Emotion Classification Logic** | 1. Mock AI response.<br>2. Pass "I am happy" text.<br>3. Verify parsed JSON output. | U04 | Text: "I am happy" | Emotion: "Joy", Sentiment: >0.5 | Emotion: "Joy", Score: 0.8 | **PASS** | None |
| **Database Session Factory** | 1. Call `get_db()`.<br>2. Check if generator yields session.<br>3. Close session. | U05 | Connection URI | Session object created | Session Created | **PASS** | None |

### 2. Testing: Integration Testing

| Test Description | Test Steps | Test Case ID | Input Data | Expected Results | Actual Results | Execution Status | Bugs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **User Registration API** | 1. Send POST to `/auth/signup`.<br>2. details.<br>3. Verify HTTP 200 & DB entry. | I01 | `{"email": "test@test.com", "password": "123"}` | HTTP 200 OK, JSON User Object | HTTP 200, User Created | **PASS** | None |
| **Login Token Generation** | 1. Send POST to `/auth/login`.<br>2. Verify response contains `access_token`. | I02 | `{"username": "test@test.com", "password": "123"}` | HTTP 200 OK, Bearer Token returned | Token Received | **PASS** | None |
| **Journal Submission API** | 1. Auth with Token.<br>2. POST to `/journals/`.<br>3. Verify MongoDB ID returned. | I03 | Text: "Today was a good day." | HTTP 200, Entry Saved in MongoDB | Entry Saved, ID returned | **PASS** | None |
| **AI Analysis Integration** | 1. Trigger analysis on new journal.<br>2. Wait for AI service response.<br>3. Check partial update. | I04 | Journal ID from I03 | Sentiment/Emotion fields updated in DB | DB updated with Analysis | **PASS** | None |
| **Dashboard Data Retrieval** | 1. GET `/dashboard/stats`.<br>2. Verify JSON structure matches schema. | I05 | Auth Token | JSON with `mood_trends`, `emotion_dist` | Correct JSON Structure | **PASS** | None |

### 3. Testing: System Testing

| Test Description | Test Steps | Test Case ID | Input Data | Expected Results | Actual Results | Execution Status | Bugs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Full User Onboarding Flow** | 1. Go to Signup Page.<br>2. Create Account.<br>3. Auto-redirect to Login.<br>4. Login successfully. | S01 | New User Details | User lands on Dashboard after login | Redirected & Logged in | **PASS** | None |
| **Journaling & Real-time Analysis** | 1. User writes entry.<br>2. Clicks "Save".<br>3. Views "Analysis" modal.<br>4. Verifies emotion detected. | S02 | Entry: "I am feeling very anxious about exams." | UI shows "Anxiety" tag & Calming tips | Correct Tag & Tips displayed | **PASS** | None |
| **Dashboard Visualization** | 1. Navigate to Dashboard.<br>2. Check charts Load.<br>3. Toggle "Last 7 Days". | S03 | Prior Journal History | Charts render without crashing | Graphs displayed correctly | **PASS** | None |
| **Recommendation Action** | 1. Click on a recommended strategy.<br>2. Verify specific content expands.<br>3. Mark as "Helpful". | S04 | Recommendation Card | content expands, UI feedback shown | Verified | **PASS** | None |
| **Logout & Security** | 1. Click Logout.<br>2. Try accessing Dashboard URL directly. | S05 | Click "Logout" | Redirect to Login, Dashboard access denied | Access Denied (Correct) | **PASS** | None |

## System Design: Activity Diagrams

### Diagram 1: User Authentication Flow
```mermaid
graph TD
    %% Styles
    classDef startEnd fill:#f9f,stroke:#333,stroke-width:2px,color:black,font-weight:bold,font-size:16px;
    classDef proc fill:#fff,stroke:#333,stroke-width:2px,color:black,font-weight:bold,font-size:16px;
    classDef decision fill:#fff,stroke:#333,stroke-width:2px,color:black,font-weight:bold,font-size:16px;
    linkStyle default stroke-width:2px,fill:none,stroke:black;

    %% Nodes
    Start((Start)):::startEnd
    EnterCreds[Enter Credentials]:::proc
    UserExists{User Exists?}:::decision
    Register[Register New User]:::proc
    SaveDB[Save to MySQL]:::proc
    Login[Attempt Login]:::proc
    PassValid{Password Valid?}:::decision
    Error[Show Error Message]:::proc
    GenToken[Generate JWT Token]:::proc
    Redirect[Redirect to Dashboard]:::proc
    End((End)):::startEnd

    %% Flow
    Start --> EnterCreds
    EnterCreds --> UserExists
    
    UserExists -- No --> Register
    Register --> SaveDB
    SaveDB --> Login
    
    UserExists -- Yes --> Login
    
    Login --> PassValid
    PassValid -- No --> Error
    Error --> EnterCreds
    
    PassValid -- Yes --> GenToken
    GenToken --> Redirect
    Redirect --> End
```

### Diagram 2: Core Journaling & AI Analysis (Main Flow)
```mermaid
graph TD
    %% Styles
    classDef startEnd fill:#f9f,stroke:#333,stroke-width:2px,color:black,font-weight:bold,font-size:16px;
    classDef proc fill:#fff,stroke:#333,stroke-width:2px,color:black,font-weight:bold,font-size:16px;
    classDef decision fill:#fff,stroke:#333,stroke-width:2px,color:black,font-weight:bold,font-size:16px;
    linkStyle default stroke-width:2px,fill:none,stroke:black;

    %% Nodes
    Start((Start)):::startEnd
    Write[User Writes Journal]:::proc
    Submit[Submit Entry]:::proc
    Parallel{Parallel}:::decision
    
    SaveDB[Save Raw Text to MongoDB]:::proc
    SendAI[Send to Gemini AI]:::proc
    Analyze[Analyze Sentiment &<br/>Emotion]:::proc
    GenRecs[Generate Recommendations]:::proc
    
    Sync{Sync}:::decision
    UpdateDB[Update Entry with Analysis]:::proc
    Display[Display Results to User]:::proc
    End((End)):::startEnd

    %% Flow
    Start --> Write
    Write --> Submit
    Submit --> Parallel
    
    Parallel --> SaveDB
    Parallel --> SendAI
    
    SendAI --> Analyze
    Analyze --> GenRecs
    
    SaveDB --> Sync
    GenRecs --> Sync
    
    Sync --> UpdateDB
    UpdateDB --> Display
    Display --> End
```

### Diagram 3: Dashboard & Visualization Flow
```mermaid
graph TD
    start((Start)) --> request[User Requests Dashboard]
    request --> fetch_auth{Check Auth Token}
    fetch_auth -- Invalid --> redirect[Redirect Login]
    
    fetch_auth -- Valid --> fetch_user[Fetch User History]
    fetch_user --> agg[Aggregate Mood Scores]
    agg --> calc_trends[Calculate 7-Day Trends]
    calc_trends --> gen_charts[Generate Line & Pie Charts]
    gen_charts --> render[Render Dashboard UI]
    render --> finish((End))
    
    style start fill:#f9f,stroke:#333
    style finish fill:#f9f,stroke:#333
```


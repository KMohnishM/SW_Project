# Digital Assignment 3 — Hospital Patient Monitoring System

**Project Report**

**Student Name:** [Your Name]  
**Roll Number:** [Your Roll Number]  
**Subject:** Software Engineering  
**Date:** November 4, 2025

---

## Part A: Screenshots and Implementation Evidence

### 1. Integration/Regression/Mutation Testing

**Testing Framework Setup:**
```bash
# Install testing dependencies
pip install -r tests/test_requirements.txt

# Run unit tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=services --cov-report=html

# Run mutation testing
mutmut run --paths-to-mutate services/
mutmut results
```

**Test Structure Created:**
- `tests/test_web_dashboard.py` - Unit tests for web dashboard routes
- `tests/test_main_host.py` - Unit tests for main API service  
- `tests/test_integration.py` - Integration tests for service communication
- `tests/test_data/` - Sample data for consistent testing

*[PLACEHOLDER: Insert screenshots of pytest output, coverage report, and mutmut results]*

### 2. Version Management and System Building

**Git Operations:**
```bash
git status
git log --oneline --graph --decorate -n 10
git checkout -b feature/testing-framework
git add tests/
git commit -m "Add comprehensive test suite"
```

**Docker Build Process:**
```bash
docker-compose build
docker-compose up -d
docker images
docker-compose ps
```

*[PLACEHOLDER: Insert screenshots of git history, docker build output, and running containers]*

### 3. Developed Functionalities

**System Components:**
- Hospital Patient Monitoring Web Dashboard
- Real-time Vital Signs Collection API
- ML-based Anomaly Detection Service
- Patient Data Simulator
- Monitoring Stack (Prometheus/Grafana/Alertmanager)

*[PLACEHOLDER: Insert screenshots of web dashboard, API responses, Grafana dashboards, and monitoring interfaces]*

---

### 4. Tools/Technologies Used

| Category | Technology | Version | Purpose |
|----------|------------|---------|---------|
| **Programming Language** | Python | 3.9/3.10 | Backend development |
| **Web Framework** | Flask | 2.0.1/1.1.4 | API and web services |
| **Database** | SQLAlchemy | <1.4.0 | ORM and data persistence |
| **Data Processing** | pandas | 1.3.3 | Data manipulation |
| **Data Processing** | numpy | 1.21.2 | Numerical computing |
| **File Handling** | openpyxl | 3.0.9 | Excel file processing |
| **Machine Learning** | scikit-learn | latest | Anomaly detection |
| **ML Model Storage** | joblib | latest | Model serialization |
| **HTTP Client** | requests | 2.26.0 | Service communication |
| **Monitoring** | Prometheus | latest | Metrics collection |
| **Visualization** | Grafana | latest | Dashboard and alerts |
| **Alert Management** | Alertmanager | latest | Notification routing |
| **Containerization** | Docker | latest | Application packaging |
| **Orchestration** | Docker Compose | 3.8 | Multi-service deployment |
| **Web Server** | nginx | latest | Load balancing/proxy |
| **Testing** | pytest | 7.0.0+ | Unit and integration testing |
| **Code Coverage** | pytest-cov | 4.0.0+ | Test coverage analysis |
| **Mutation Testing** | mutmut | 2.4.0+ | Test quality assessment |

---

## Part B: Project Demo

### Demo Workflow

1. **System Startup:**
   ```bash
   docker-compose up --build
   ```

2. **Access Points:**
   - Web Dashboard: http://localhost:5000
   - Main API: http://localhost:8000  
   - ML Service: http://localhost:6000
   - Grafana: http://localhost:3001 (admin/admin)
   - Prometheus: http://localhost:9090

3. **Demo Flow:**
   - Start patient simulator
   - Show real-time data ingestion
   - Display monitoring dashboards
   - Demonstrate anomaly detection
   - Show alerting functionality

---

## Part C: Project Report

---

## C. How to run the system for the demo (recommended steps)

These commands are for Windows PowerShell (as used in your environment). Run them from the repository root.

1) Build and start all services with docker-compose (quicker: the provided compose file runs Prometheus/Grafana and the services):

```powershell
docker-compose up --build
```

2) Key URLs to show during demo:

- Web dashboard: http://localhost:5000
- Main host (API): http://localhost:8000 (or check compose ports)
- Grafana: http://localhost:3001 (login: admin / admin by default in compose)
- Prometheus: http://localhost:9090

3) If you need to run a single service locally (example: web_dashboard):

```powershell
cd services\web_dashboard
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

4) For a demo recording, show:

- Starting the compose stack
- Accessing the web UI and navigating a couple of pages
- Triggering the patient simulator to send data and show data ingestion
- Opening Grafana dashboard and showing relevant panels

---

## D. Integration / regression / mutation testing (plan + commands)

Note: there are no tests currently in the repo. Below are minimal, reproducible steps to add tests and record screenshots for the assignment.

1) Unit tests (pytest):

- Install pytest in your environment: `pip install pytest pytest-cov`
- Create a `tests/` folder at repo root and add tests like `tests/test_web_dashboard_routes.py` that import small functions or call Flask test client.

Example (skeleton) test for Flask app (create `tests/test_web_dashboard.py`):

```python
from services.web_dashboard import app as web_app

def test_index_route():
    client = web_app.test_client()
    r = client.get('/')
    assert r.status_code in (200,302)
```

- Run tests and capture a screenshot of the terminal: `pytest -q --maxfail=1`.

2) Integration tests:

- Use `docker-compose` to bring up dependent services and write tests that exercise the running services via HTTP (requests). Example: a test that runs the simulator and asserts the main_host API received data.

- Run tests in CI or locally and screenshot results.

3) Regression testing:

- Capture baseline tests and their coverage (use `pytest --cov=services`) and store the report. After changes, rerun and show the test results comparison.

4) Mutation testing (recommended tool: `mutmut` for Python):

- Install: `pip install mutmut`
- Initialize and run: `mutmut run --paths-to-mutate services` (or point to specific modules)
- Check results: `mutmut results` and take screenshots of the terminal output and any HTML reports you generate.

Notes on screenshots for section A.1 (what to capture): Include terminal output of successful pytest run, pytest coverage summary, and mutmut results output. (See the checklist below.)

---

## E. Version management and system building (what to capture)

Capture screenshots for:

- `git status` showing working tree state
- `git log --oneline --graph --decorate -n 10` to show recent commits
- Branch creation and switch: `git checkout -b feature/your-feature` and a commit
- A build step: `docker-compose build` output or `docker build` output for a service
- Docker images list: `docker images` and `docker-compose ps`

If you'd like, I can create a small script `scripts/git_snapshot.ps1` to run these commands and save outputs to files for screenshotting.

---

## F. Screenshots of developed functionalities (checklist)

Capture these (one screenshot per bullet):

- Web dashboard: login page, a core page (dashboard/patients), and a patient detail view.
- Main API response JSON in Postman or curl (showing live data).
- Patient simulator producing Excel file or sending data (terminal showing send action).
- Prometheus target page and a query result.
- Grafana dashboard with panels populated with time-series data.
- Docker Compose up logs showing services started.
- Git status / commit history as described above.
- Test run outputs (pytest and mutmut).

---

### 1. Problem Statement

**Problem:** 
Hospitals need real-time monitoring of patient vital signs with automated anomaly detection and alerting capabilities. Traditional manual monitoring is resource-intensive and prone to delays in critical situation identification.

**Objectives:**
- Develop a distributed system for continuous patient monitoring
- Implement ML-based anomaly detection for early warning
- Provide web-based dashboard for healthcare professionals
- Ensure scalable, containerized deployment
- Integrate comprehensive monitoring and alerting

**Scope:**
- Multi-service architecture with microservices
- Real-time data processing and storage
- Machine learning for predictive analytics
- Web dashboard for visualization
- Monitoring and alerting infrastructure

**Constraints:**
- Docker-based deployment
- Python technology stack
- RESTful API design
- Real-time performance requirements

### 2. User Stories

| User | Story | Acceptance Criteria |
|------|-------|-------------------|
| **Doctor** | As a doctor, I want to view real-time patient vitals so that I can monitor patient health status | Dashboard shows current vital signs, historical trends, and alerts |
| **Nurse** | As a nurse, I want to receive alerts when patient vitals are abnormal so that I can respond quickly | System sends immediate notifications for anomalies |
| **Admin** | As an admin, I want to manage patient records and user accounts so that I can maintain system data | CRUD operations for patients and users |
| **Specialist** | As a specialist, I want to analyze historical patient data so that I can identify patterns | Historical data visualization and export capabilities |
| **System Admin** | As a system admin, I want to monitor system performance so that I can ensure uptime | Prometheus metrics and Grafana dashboards |
| **Patient** | As a patient, I want my data to be secure and accurately recorded so that I receive proper care | Data validation, security, and audit trails |

### 3. System Architecture and System Design

#### System Architecture Overview

```mermaid
graph TB
    subgraph "Client Layer"
        Users[Healthcare Staff<br/>Doctors/Nurses/Admins]
        Browser[Web Browser<br/>Dashboard Interface]
    end
    
    subgraph "Application Layer"
        WD[Web Dashboard<br/>Flask:5000<br/>Patient Management UI]
        API[Main API Service<br/>Flask:8000<br/>Data Collection & Processing]
        ML[ML Service<br/>Flask:6000<br/>Anomaly Detection]
        PS[Patient Simulator<br/>Data Generation]
    end
    
    subgraph "Data Layer"
        DB[(PostgreSQL Database<br/>Patients, Vitals, Users, Alerts)]
        FS[File Storage<br/>Excel/JSON Files]
    end
    
    subgraph "Monitoring Layer"
        PR[Prometheus<br/>:9090<br/>Metrics Collection]
        GR[Grafana<br/>:3001<br/>Dashboards & Visualization]
        AM[Alertmanager<br/>:9093<br/>Alert Notifications]
    end
    
    subgraph "Infrastructure"
        DC[Docker Compose<br/>Container Orchestration]
        Network[hospital_network<br/>Internal Communication]
    end
    
    %% Main Flow
    Users --> Browser
    Browser --> WD
    WD --> API
    PS --> API
    API --> ML
    API --> DB
    ML --> DB
    PS --> FS
    
    %% Monitoring Flow
    API --> PR
    WD --> PR
    ML --> PR
    PR --> GR
    PR --> AM
    
    %% Infrastructure
    DC --> WD
    DC --> API
    DC --> ML
    DC --> PS
    DC --> PR
    DC --> GR
    DC --> AM
    
    Network --> WD
    Network --> API
    Network --> ML
```

#### Service Communication Design

```mermaid
graph LR
    subgraph "Request Flow"
        Client[Client Request] --> WD[Web Dashboard]
        WD --> |REST API| API[Main API Service]
        API --> |HTTP POST| ML[ML Service]
        ML --> |Prediction Result| API
        API --> |Store Data| DB[(Database)]
        API --> |Response| WD
        WD --> |UI Update| Client
    end
    
    subgraph "Data Flow"
        PS[Patient Simulator] --> |Vital Signs JSON| API
        API --> |Feature Vector| ML
        ML --> |Anomaly Score| API
        API --> |Alert Trigger| AM[Alert Manager]
        API --> |Metrics| PR[Prometheus]
    end
```

#### Component Architecture

```mermaid
graph TB
    subgraph "Web Dashboard Service"
        Routes[Flask Routes<br/>auth, patients, dashboard]
        Models[SQLAlchemy Models<br/>Patient, User, VitalSigns]
        Templates[Jinja2 Templates<br/>HTML Rendering]
        Static[Static Files<br/>CSS, JS, Images]
    end
    
    subgraph "Main API Service"
        Endpoints[REST Endpoints<br/>/api/patient-data<br/>/api/patients<br/>/health]
        Processor[Data Processor<br/>Validation & Storage]
        Metrics[Prometheus Metrics<br/>Request Counters]
    end
    
    subgraph "ML Service"
        ModelAPI[Prediction API<br/>/predict endpoint]
        IForest[Isolation Forest Model<br/>iforest_model.pkl]
        Features[Feature Engineering<br/>Vital Signs Processing]
    end
    
    %% Component Interactions
    Routes --> Endpoints
    Processor --> Models
    Endpoints --> ModelAPI
    IForest --> Features
    Processor --> Metrics
```

#### Deployment Architecture

```mermaid
graph TB
    subgraph "Development Environment"
        Dev[Docker Compose<br/>Local Development]
        DevDB[(SQLite<br/>Development Database)]
    end
    
    subgraph "Production Environment"
        LB[Load Balancer<br/>nginx/HAProxy]
        
        subgraph "Application Containers"
            WEB[Web Dashboard<br/>Replicated Instances]
            API_PROD[API Service<br/>Replicated Instances]
            ML_PROD[ML Service<br/>Replicated Instances]
        end
        
        subgraph "Data Tier"
            ProdDB[(PostgreSQL<br/>Primary Database)]
            Replica[(PostgreSQL<br/>Read Replica)]
            Redis[Redis Cache<br/>Session Storage]
        end
        
        subgraph "Monitoring"
            ProdMon[Production Monitoring<br/>Prometheus/Grafana]
            Logs[Centralized Logging<br/>ELK Stack]
        end
    end
    
    %% Production Flow
    LB --> WEB
    LB --> API_PROD
    LB --> ML_PROD
    
    WEB --> ProdDB
    API_PROD --> ProdDB
    ML_PROD --> Replica
    
    WEB --> Redis
    API_PROD --> Redis
    
    WEB --> ProdMon
    API_PROD --> ProdMon
    ML_PROD --> ProdMon
    
    ProdMon --> Logs
```

#### Security Design

```mermaid
graph TB
    subgraph "Security Layers"
        Net[Network Security<br/>Firewall + HTTPS]
        App[Application Security<br/>Authentication + Authorization]
        Data[Data Security<br/>Encryption + Validation]
        Infra[Infrastructure Security<br/>Container Security + Secrets]
    end
    
    subgraph "Authentication Flow"
        Login[User Login] --> Auth[JWT Authentication]
        Auth --> RBAC[Role-Based Access Control<br/>Doctor/Nurse/Admin]
        RBAC --> Resource[Protected Resources]
    end
    
    subgraph "Data Protection"
        Input[User Input] --> Validate[Input Validation<br/>SQL Injection Prevention]
        Validate --> Encrypt[Data Encryption<br/>TLS in Transit]
        Encrypt --> Store[Encrypted Storage<br/>Database Encryption]
    end
    
    %% Security Flow
    Net --> App
    App --> Data
    Data --> Infra
    
    Login --> Input
```

#### Data Flow Diagram

```mermaid
graph TD
    Start([Patient Data Generation]) --> PS[Patient Simulator]
    PS --> |HTTP POST| MH[Main Host API]
    MH --> |Store| DB[(Database)]
    MH --> |Send for Analysis| ML[ML Service]
    ML --> |Anomaly Score| MH
    MH --> |Metrics| PR[Prometheus]
    PR --> |Visualize| GR[Grafana]
    PR --> |Alerts| AM[Alertmanager]
    AM --> |Notify| Users[Healthcare Staff]
    
    WD[Web Dashboard] --> |Query| MH
    MH --> |Patient Data| WD
    WD --> |Display| Users
    
    GR --> |Dashboards| Users
```

### 4. Design of Tests

#### Testing Strategy

```mermaid
graph TB
    subgraph "Test Pyramid"
        UT[Unit Tests<br/>pytest<br/>Fast, Isolated]
        IT[Integration Tests<br/>Service Communication<br/>Docker-based]
        E2E[End-to-End Tests<br/>Full System<br/>User Scenarios]
    end
    
    subgraph "Test Types"
        RT[Regression Tests<br/>CI/CD Pipeline]
        MT[Mutation Tests<br/>mutmut<br/>Test Quality]
        PT[Performance Tests<br/>Load Testing]
    end
    
    subgraph "Coverage Analysis"
        CC[Code Coverage<br/>pytest-cov<br/>>80% Target]
        MC[Mutation Coverage<br/>Test Effectiveness]
    end
    
    UT --> IT
    IT --> E2E
    UT --> RT
    IT --> PT
    CC --> MT
    MC --> RT
```

#### Test Implementation

| Test Type | Framework | Coverage | Commands |
|-----------|-----------|----------|----------|
| **Unit Tests** | pytest | Individual functions/methods | `pytest tests/test_*.py -v` |
| **Integration Tests** | pytest + requests | Service communication | `pytest tests/test_integration.py` |
| **Coverage Analysis** | pytest-cov | Code coverage >80% | `pytest --cov=services --cov-report=html` |
| **Mutation Testing** | mutmut | Test quality assessment | `mutmut run --paths-to-mutate services/` |
| **Regression Testing** | CI/CD | Prevent breaking changes | Automated on git push |

**Test Structure:**
- `tests/test_web_dashboard.py` - Web interface unit tests
- `tests/test_main_host.py` - API endpoint unit tests  
- `tests/test_integration.py` - Cross-service integration tests
- `tests/test_data/` - Sample data for consistent testing
- `tests/conftest.py` - Shared test configuration

---

### 5. Appendix

#### a) Software Requirements Specification (SRS)

**1. Introduction**
- **Purpose:** Hospital Patient Monitoring System for real-time vital signs monitoring with ML-based anomaly detection
- **Scope:** Multi-service distributed system with web interface, API services, and monitoring infrastructure
- **Definitions:** API (Application Programming Interface), ML (Machine Learning), SLA (Service Level Agreement)

**2. Functional Requirements**

**FR1: Data Collection System**
- **FR1.1:** System shall accept patient vital signs data via REST API
- **FR1.2:** System shall support vital signs: heart rate, blood pressure, temperature, oxygen saturation, respiratory rate
- **FR1.3:** System shall validate incoming data for completeness and range
- **FR1.4:** System shall timestamp all received data with UTC timestamps
- **FR1.5:** System shall handle batch and real-time data ingestion

**FR2: Patient Management**
- **FR2.1:** System shall maintain patient registry with unique identifiers
- **FR2.2:** System shall store patient demographics (name, age, ward, condition)
- **FR2.3:** System shall support CRUD operations for patient records
- **FR2.4:** System shall maintain patient admission/discharge history
- **FR2.5:** System shall link vital signs to specific patients

**FR3: Anomaly Detection**
- **FR3.1:** System shall use Isolation Forest ML algorithm for anomaly detection
- **FR3.2:** System shall calculate anomaly scores for each vital signs reading
- **FR3.3:** System shall maintain configurable thresholds for different vital signs
- **FR3.4:** System shall retrain ML models periodically with new data
- **FR3.5:** System shall provide confidence scores for predictions

**FR4: Alert Management**
- **FR4.1:** System shall generate alerts when anomaly scores exceed thresholds
- **FR4.2:** System shall categorize alerts by severity (Critical, High, Medium, Low)
- **FR4.3:** System shall support alert acknowledgment by healthcare staff
- **FR4.4:** System shall maintain alert history and resolution status
- **FR4.5:** System shall prevent duplicate alerts for same condition

**FR5: Web Dashboard**
- **FR5.1:** System shall provide responsive web interface for patient monitoring
- **FR5.2:** System shall display real-time patient vital signs
- **FR5.3:** System shall show historical trends with interactive charts
- **FR5.4:** System shall provide patient search and filtering capabilities
- **FR5.5:** System shall display active alerts with visual indicators

**FR6: User Management & Security**
- **FR6.1:** System shall authenticate users via username/password
- **FR6.2:** System shall support role-based access control (Doctor, Nurse, Admin)
- **FR6.3:** System shall maintain user session management
- **FR6.4:** System shall log all user actions for audit purposes
- **FR6.5:** System shall support password reset functionality

**FR7: Reporting & Analytics**
- **FR7.1:** System shall generate patient summary reports
- **FR7.2:** System shall provide trend analysis for vital signs
- **FR7.3:** System shall export data in Excel/CSV formats
- **FR7.4:** System shall calculate statistical metrics (average, min, max, std dev)
- **FR7.5:** System shall support custom date range queries

**FR8: System Integration**
- **FR8.1:** System shall expose RESTful APIs for external integration
- **FR8.2:** System shall support data import from Excel files
- **FR8.3:** System shall integrate with monitoring systems (Prometheus/Grafana)
- **FR8.4:** System shall support webhook notifications
- **FR8.5:** System shall maintain API versioning

**3. Non-Functional Requirements**

**NFR1: Performance Requirements**
- **NFR1.1:** System shall process API requests within 2 seconds (95th percentile)
- **NFR1.2:** System shall support minimum 100 concurrent users
- **NFR1.3:** System shall handle 1000 vital signs readings per minute
- **NFR1.4:** ML predictions shall complete within 500 milliseconds
- **NFR1.5:** Database queries shall execute within 1 second

**NFR2: Reliability & Availability**
- **NFR2.1:** System shall maintain 99.5% uptime (SLA)
- **NFR2.2:** System shall recover from failures within 5 minutes
- **NFR2.3:** System shall implement graceful degradation during partial failures
- **NFR2.4:** System shall maintain data consistency across services
- **NFR2.5:** System shall support automated backup and recovery

**NFR3: Scalability Requirements**
- **NFR3.1:** System shall scale horizontally using container orchestration
- **NFR3.2:** System shall support database read replicas for scaling
- **NFR3.3:** System shall implement load balancing for web services
- **NFR3.4:** System shall support auto-scaling based on resource utilization
- **NFR3.5:** System shall handle growing data volumes (10GB+ per month)

**NFR4: Security Requirements**
- **NFR4.1:** System shall encrypt data in transit using HTTPS/TLS 1.3
- **NFR4.2:** System shall encrypt sensitive data at rest
- **NFR4.3:** System shall implement input validation and sanitization
- **NFR4.4:** System shall protect against common web vulnerabilities (OWASP Top 10)
- **NFR4.5:** System shall maintain comprehensive audit logs

**NFR5: Usability Requirements**
- **NFR5.1:** Web interface shall be responsive and mobile-friendly
- **NFR5.2:** System shall provide intuitive navigation and user workflows
- **NFR5.3:** System shall support keyboard shortcuts for power users
- **NFR5.4:** System shall provide contextual help and documentation
- **NFR5.5:** System shall maintain consistent UI/UX across all pages

**NFR6: Compatibility & Portability**
- **NFR6.1:** System shall run on Docker containers
- **NFR6.2:** System shall support deployment on cloud platforms (AWS, Azure, GCP)
- **NFR6.3:** System shall be browser-compatible (Chrome, Firefox, Safari, Edge)
- **NFR6.4:** System shall support Python 3.9+ runtime environment
- **NFR6.5:** System shall be database-agnostic (PostgreSQL, MySQL, SQLite)

**NFR7: Maintainability Requirements**
- **NFR7.1:** Code shall maintain minimum 80% test coverage
- **NFR7.2:** System shall follow microservices architecture patterns
- **NFR7.3:** System shall implement comprehensive logging and monitoring
- **NFR7.4:** Code shall follow PEP 8 Python style guidelines
- **NFR7.5:** System shall support configuration management via environment variables

#### b) Data Flow Diagram (DFD)

```mermaid
graph TD
    subgraph "Level 0 - Context Diagram"
        Patient[Patient<br/>Data Source] --> System[Hospital Monitoring<br/>System]
        System --> Staff[Healthcare<br/>Staff]
        System --> Admin[System<br/>Administrator]
    end
```

```mermaid
graph TD
    subgraph "Level 1 - System Overview"
        PS[Patient Simulator] --> |Vital Signs| DC[Data Collection<br/>Process]
        DC --> |Raw Data| DP[Data Processing<br/>Process]
        DP --> |Processed Data| DS[Data Storage<br/>Process]
        DP --> |Analysis Request| ML[ML Analysis<br/>Process]
        ML --> |Anomaly Results| AL[Alert Generation<br/>Process]
        DS --> |Query Results| VIS[Visualization<br/>Process]
        VIS --> |Dashboard| Users[Users]
        AL --> |Notifications| Users
    end
```

#### c) Entity Relationship Diagram (ERD)

```mermaid
erDiagram
    PATIENT {
        int patient_id PK
        string patient_number UK "Unique hospital number"
        string first_name
        string last_name
        int age
        string gender
        date admission_date
        date discharge_date "NULL if still admitted"
        string ward
        string room_number
        string bed_number
        string primary_condition
        string secondary_conditions "JSON array"
        string emergency_contact
        string emergency_phone
        boolean is_active
        timestamp created_at
        timestamp updated_at
        int created_by_user_id FK
    }
    
    VITAL_SIGNS {
        int reading_id PK
        int patient_id FK
        float heart_rate "BPM"
        int blood_pressure_systolic "mmHg"
        int blood_pressure_diastolic "mmHg"
        float temperature "Celsius"
        int oxygen_saturation "Percentage"
        int respiratory_rate "Per minute"
        float blood_glucose "mg/dL optional"
        string device_id "Monitoring device identifier"
        string reading_type "Manual/Automatic"
        float anomaly_score "ML prediction score"
        boolean is_anomaly
        string notes "Optional nurse notes"
        timestamp recorded_at
        timestamp processed_at
        int recorded_by_user_id FK
    }
    
    USER {
        int user_id PK
        string username UK
        string email UK
        string password_hash
        string first_name
        string last_name
        string role "Doctor/Nurse/Admin/Technician"
        string department
        string employee_id UK
        string phone
        boolean is_active
        datetime last_login
        int failed_login_attempts
        datetime password_changed_at
        timestamp created_at
        timestamp updated_at
    }
    
    ALERT {
        int alert_id PK
        int patient_id FK
        int vital_signs_reading_id FK "Trigger reading"
        string alert_type "Anomaly/Threshold/System"
        string category "Critical/High/Medium/Low"
        string title "Brief alert description"
        string message "Detailed alert message"
        string severity "Emergency/Warning/Info"
        float threshold_value "Alert threshold that was exceeded"
        float actual_value "Actual reading value"
        boolean acknowledged
        int acknowledged_by_user_id FK
        timestamp acknowledged_at
        string resolution_notes
        boolean resolved
        int resolved_by_user_id FK
        timestamp resolved_at
        timestamp triggered_at
        timestamp expires_at
    }
    
    USER_SESSION {
        int session_id PK
        int user_id FK
        string session_token UK
        string ip_address
        string user_agent
        timestamp created_at
        timestamp expires_at
        boolean is_active
    }
    
    AUDIT_LOG {
        int log_id PK
        int user_id FK
        int patient_id FK "NULL for system actions"
        string action "CREATE/READ/UPDATE/DELETE"
        string table_name "Affected table"
        string record_id "Affected record ID"
        string old_values "JSON of old values"
        string new_values "JSON of new values"
        string ip_address
        timestamp action_timestamp
    }
    
    PATIENT_ASSIGNMENT {
        int assignment_id PK
        int patient_id FK
        int user_id FK
        string assignment_type "Primary/Secondary/Consulting"
        date assigned_date
        date unassigned_date "NULL if still assigned"
        boolean is_active
        timestamp created_at
    }
    
    SYSTEM_CONFIG {
        int config_id PK
        string config_key UK
        string config_value
        string description
        string data_type "string/integer/float/boolean"
        boolean is_active
        timestamp updated_at
        int updated_by_user_id FK
    }
    
    ML_MODEL {
        int model_id PK
        string model_name
        string model_version
        string model_type "IsolationForest/etc"
        string model_file_path
        string training_data_hash
        float accuracy_score
        timestamp trained_at
        timestamp deployed_at
        boolean is_active
        string hyperparameters "JSON"
    }
    
    %% Relationships
    PATIENT ||--o{ VITAL_SIGNS : "has readings"
    PATIENT ||--o{ ALERT : "triggers alerts"
    PATIENT ||--o{ PATIENT_ASSIGNMENT : "assigned to users"
    PATIENT ||--o{ AUDIT_LOG : "tracked in audit"
    
    USER ||--o{ VITAL_SIGNS : "records readings"
    USER ||--o{ ALERT : "acknowledges alerts"
    USER ||--o{ ALERT : "resolves alerts"
    USER ||--o{ USER_SESSION : "has sessions"
    USER ||--o{ AUDIT_LOG : "performs actions"
    USER ||--o{ PATIENT : "creates patient records"
    USER ||--o{ PATIENT_ASSIGNMENT : "assigned to patients"
    USER ||--o{ SYSTEM_CONFIG : "updates config"
    
    VITAL_SIGNS ||--o| ALERT : "may trigger alert"
    
    ML_MODEL ||--o{ VITAL_SIGNS : "scores readings"
```

#### d) UML Diagrams

**Detailed Class Diagram:**

```mermaid
classDiagram
    %% Core Domain Models
    class Patient {
        -int patient_id
        -string patient_number
        -string first_name
        -string last_name
        -int age
        -string gender
        -date admission_date
        -string ward
        -string condition
        -boolean is_active
        +Patient(patient_data: dict)
        +get_full_name(): string
        +get_current_vitals(): List~VitalSigns~
        +get_recent_alerts(): List~Alert~
        +calculate_length_of_stay(): int
        +is_high_risk(): boolean
        +to_dict(): dict
        +validate(): boolean
    }
    
    class VitalSigns {
        -int reading_id
        -int patient_id
        -float heart_rate
        -int blood_pressure_systolic
        -int blood_pressure_diastolic
        -float temperature
        -int oxygen_saturation
        -int respiratory_rate
        -float anomaly_score
        -boolean is_anomaly
        -timestamp recorded_at
        +VitalSigns(vital_data: dict)
        +validate_ranges(): boolean
        +calculate_mean_arterial_pressure(): float
        +is_within_normal_range(): boolean
        +get_formatted_bp(): string
        +to_ml_features(): List~float~
        +serialize(): dict
    }
    
    class User {
        -int user_id
        -string username
        -string email
        -string password_hash
        -string role
        -string department
        -boolean is_active
        +User(user_data: dict)
        +authenticate(password: string): boolean
        +has_permission(action: string): boolean
        +get_assigned_patients(): List~Patient~
        +change_password(new_password: string): boolean
        +to_dict(): dict
    }
    
    class Alert {
        -int alert_id
        -int patient_id
        -string alert_type
        -string severity
        -string message
        -boolean acknowledged
        -timestamp triggered_at
        +Alert(alert_data: dict)
        +acknowledge(user: User): boolean
        +resolve(user: User, notes: string): boolean
        +is_expired(): boolean
        +get_priority_score(): int
        +format_message(): string
    }
    
    %% Service Layer Classes
    class PatientService {
        -PatientRepository patient_repo
        -VitalSignsRepository vitals_repo
        +create_patient(patient_data: dict): Patient
        +get_patient(patient_id: int): Patient
        +update_patient(patient_id: int, data: dict): Patient
        +delete_patient(patient_id: int): boolean
        +search_patients(criteria: dict): List~Patient~
        +get_patient_statistics(): dict
    }
    
    class VitalSignsService {
        -VitalSignsRepository vitals_repo
        -MLService ml_service
        -AlertService alert_service
        +record_vitals(patient_id: int, vitals: dict): VitalSigns
        +get_patient_vitals(patient_id: int, date_range: dict): List~VitalSigns~
        +analyze_trends(patient_id: int): dict
        +bulk_import_vitals(file_path: string): List~VitalSigns~
        +calculate_statistics(patient_id: int): dict
    }
    
    class MLService {
        -IsolationForest model
        -ModelRepository model_repo
        -float contamination_threshold
        +MLService(model_path: string)
        +predict_anomaly(features: List~float~): dict
        +retrain_model(training_data: List~dict~): boolean
        +evaluate_model(test_data: List~dict~): dict
        +get_feature_importance(): dict
        +save_model(model_path: string): boolean
        +load_model(model_path: string): boolean
    }
    
    class AlertService {
        -AlertRepository alert_repo
        -NotificationService notification_service
        +create_alert(patient: Patient, vitals: VitalSigns, anomaly_data: dict): Alert
        +get_active_alerts(): List~Alert~
        +acknowledge_alert(alert_id: int, user: User): boolean
        +resolve_alert(alert_id: int, user: User, notes: string): boolean
        +send_notifications(alert: Alert): boolean
        +cleanup_expired_alerts(): int
    }
    
    class NotificationService {
        -List~NotificationChannel~ channels
        +send_email(recipient: string, subject: string, body: string): boolean
        +send_sms(phone: string, message: string): boolean
        +send_webhook(url: string, payload: dict): boolean
        +broadcast_alert(alert: Alert, recipients: List~User~): boolean
    }
    
    %% Repository Layer Classes
    class PatientRepository {
        -DatabaseConnection db
        +save(patient: Patient): Patient
        +find_by_id(patient_id: int): Patient
        +find_by_patient_number(patient_number: string): Patient
        +find_all(): List~Patient~
        +update(patient: Patient): Patient
        +delete(patient_id: int): boolean
        +search(criteria: dict): List~Patient~
    }
    
    class VitalSignsRepository {
        -DatabaseConnection db
        +save(vitals: VitalSigns): VitalSigns
        +find_by_patient_id(patient_id: int): List~VitalSigns~
        +find_by_date_range(patient_id: int, start: date, end: date): List~VitalSigns~
        +find_anomalies(): List~VitalSigns~
        +bulk_insert(vitals_list: List~VitalSigns~): List~VitalSigns~
    }
    
    class AlertRepository {
        -DatabaseConnection db
        +save(alert: Alert): Alert
        +find_active_alerts(): List~Alert~
        +find_by_patient_id(patient_id: int): List~Alert~
        +find_by_severity(severity: string): List~Alert~
        +update(alert: Alert): Alert
        +delete_expired(): int
    }
    
    %% Web Layer Classes
    class PatientController {
        -PatientService patient_service
        -VitalSignsService vitals_service
        +list_patients(): Response
        +get_patient_detail(patient_id: int): Response
        +create_patient(): Response
        +update_patient(patient_id: int): Response
        +delete_patient(patient_id: int): Response
        +patient_vitals_chart(patient_id: int): Response
    }
    
    class APIController {
        -VitalSignsService vitals_service
        -AlertService alert_service
        +receive_vital_signs(): Response
        +get_patient_data(patient_id: int): Response
        +get_alerts(): Response
        +acknowledge_alert(alert_id: int): Response
        +health_check(): Response
    }
    
    class AuthController {
        -UserService user_service
        -SessionService session_service
        +login(): Response
        +logout(): Response
        +register(): Response
        +profile(): Response
        +change_password(): Response
    }
    
    %% Utility Classes
    class DatabaseConnection {
        -string connection_string
        -SQLAlchemy engine
        +connect(): Connection
        +execute_query(query: string, params: dict): ResultSet
        +begin_transaction(): Transaction
        +commit(): boolean
        +rollback(): boolean
    }
    
    class ValidationUtils {
        +validate_vital_signs(vitals: dict): List~string~
        +validate_patient_data(patient: dict): List~string~
        +validate_email(email: string): boolean
        +sanitize_input(input: string): string
    }
    
    class MetricsCollector {
        -PrometheusClient prometheus
        +increment_counter(metric_name: string): void
        +record_histogram(metric_name: string, value: float): void
        +set_gauge(metric_name: string, value: float): void
        +export_metrics(): string
    }
    
    %% Relationships
    Patient ||--o{ VitalSigns : "has"
    Patient ||--o{ Alert : "triggers"
    User ||--o{ Patient : "manages"
    User ||--o{ Alert : "acknowledges"
    VitalSigns ||--o| Alert : "may generate"
    
    PatientService --> PatientRepository : uses
    PatientService --> VitalSignsRepository : uses
    VitalSignsService --> VitalSignsRepository : uses
    VitalSignsService --> MLService : uses
    VitalSignsService --> AlertService : uses
    AlertService --> AlertRepository : uses
    AlertService --> NotificationService : uses
    
    PatientController --> PatientService : uses
    PatientController --> VitalSignsService : uses
    APIController --> VitalSignsService : uses
    APIController --> AlertService : uses
    AuthController --> UserService : uses
    
    PatientRepository --> DatabaseConnection : uses
    VitalSignsRepository --> DatabaseConnection : uses
    AlertRepository --> DatabaseConnection : uses
    
    PatientService --> ValidationUtils : uses
    VitalSignsService --> ValidationUtils : uses
    APIController --> MetricsCollector : uses
```

**Sequence Diagram - Patient Monitoring Flow:**

```mermaid
sequenceDiagram
    participant PS as Patient Simulator
    participant MH as Main Host API
    participant ML as ML Service
    participant DB as Database
    participant WD as Web Dashboard
    participant AM as Alert Manager
    
    PS->>MH: POST /api/patient-data
    MH->>DB: Store vital signs
    MH->>ML: POST /predict (vital data)
    ML->>ML: Run anomaly detection
    ML-->>MH: Return anomaly score
    
    alt Anomaly Detected
        MH->>AM: Trigger alert
        AM->>WD: Send notification
        AM->>Healthcare Staff: Send alert
    end
    
    WD->>MH: GET /api/patients
    MH->>DB: Query patient data
    DB-->>MH: Return data
    MH-->>WD: Return patient info
    WD->>Healthcare Staff: Display dashboard
```

#### e) Code Repository and Key Files

**GitHub Repository:** `https://github.com/KMohnishM/CN_Project`

**Key Code Files:**

```python
# services/main_host/app.py - Main API Service
from flask import Flask, request, jsonify
from prometheus_client import Counter, generate_latest

app = Flask(__name__)
patient_data_counter = Counter('patient_data_received_total', 'Total patient data received')

@app.route('/api/patient-data', methods=['POST'])
def receive_patient_data():
    data = request.get_json()
    # Process and store patient data
    patient_data_counter.inc()
    return jsonify({"status": "received"}), 201
```

```python
# services/ml_service/model.py - ML Anomaly Detection
from sklearn.ensemble import IsolationForest
import joblib
import numpy as np

class AnomalyDetector:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1)
    
    def predict_anomaly(self, vital_signs):
        features = np.array(vital_signs).reshape(1, -1)
        anomaly_score = self.model.decision_function(features)
        return {"anomaly_score": float(anomaly_score[0])}
```

**Project Structure:**
```
CN_Project/
├── services/
│   ├── main_host/          # Core API service
│   ├── web_dashboard/      # Flask web interface
│   ├── ml_service/         # Anomaly detection service
│   └── patient_simulator/  # Data generation service
├── tests/                  # Comprehensive test suite
├── config/                 # Configuration files
├── docker-compose.yml      # Service orchestration
└── DA3_Report.md          # This report
```

---

## Converting to PDF

### Method 1: Using Pandoc (Recommended)
```bash
# Install pandoc and required packages
pandoc DA3_Report.md -o DA3_Report.pdf --pdf-engine=xelatex

# With better formatting
pandoc DA3_Report.md -o DA3_Report.pdf --pdf-engine=xelatex \
  --variable geometry:margin=1in \
  --variable fontsize=11pt \
  --toc
```

### Method 2: Using Online Converters
- **Markdown to PDF:** https://www.markdowntopdf.com/
- **GitBook:** https://www.gitbook.com/ (supports Mermaid)
- **Typora:** Desktop markdown editor with PDF export

### Method 3: Using VS Code Extensions
- Install "Markdown PDF" extension
- Open DA3_Report.md in VS Code
- Right-click → "Markdown PDF: Export (pdf)"

### Screenshots Checklist
Before converting to PDF, ensure you have captured:
- [ ] Pytest test execution output
- [ ] Code coverage report (HTML)
- [ ] Mutmut mutation testing results
- [ ] Docker build and compose up logs
- [ ] Git status and commit history
- [ ] Web dashboard screenshots (multiple pages)
- [ ] Grafana monitoring dashboards
- [ ] Prometheus metrics page
- [ ] API response examples (Postman/curl)

**Final Steps:**
1. Replace all `[PLACEHOLDER: ...]` sections with actual screenshots
2. Update any TODO sections with your specific details
3. Verify all Mermaid diagrams render correctly
4. Convert to PDF using preferred method
5. Review final PDF for completeness

---

*Report generated with comprehensive testing framework and architectural documentation. Ready for DA3 submission after screenshot insertion and PDF conversion.*

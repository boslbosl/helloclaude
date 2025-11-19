# BDA Studio - System Architecture

**작성일:** 2025-11-19
**버전:** v1.0

---

## 1. Architecture Overview

BDA Studio는 **LLM 기반 Data Assistant를 생성하고 개선하는 LLMOps 플랫폼**입니다.

### 1.1 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Interface                           │
├─────────────────────────────────────────────────────────────────┤
│                  CLI Tool (Click)                                │
│                  Python SDK (향후)                               │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ HTTP/REST
                         │
┌────────────────────────▼────────────────────────────────────────┐
│                      API Gateway                                 │
│                     (FastAPI)                                    │
├─────────────────────────────────────────────────────────────────┤
│                   Business Logic Layer                           │
│  ┌──────────┬──────────┬──────────┬──────────┬──────────┐      │
│  │ Lab/Proj │ Materials│Experiment│Evaluation│  Auth    │      │
│  │ Manager  │ Manager  │  Engine  │  Engine  │ Manager  │      │
│  └──────────┴──────────┴──────────┴──────────┴──────────┘      │
├─────────────────────────────────────────────────────────────────┤
│                      Data Access Layer                           │
│  ┌──────────────────┬────────────────┬──────────────────┐      │
│  │   ORM (SQLAlchemy)│  File Storage │   Cache (Redis)  │      │
│  └──────────────────┴────────────────┴──────────────────┘      │
└─────────────────────────────────────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
        ▼                ▼                ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│  PostgreSQL  │  │ File System  │  │  LLM APIs    │
│  (Metadata)  │  │  (Datasets)  │  │ (OpenAI/GCP) │
└──────────────┘  └──────────────┘  └──────────────┘
```

---

## 2. Component Architecture

### 2.1 API Gateway (FastAPI)

**책임:**
- HTTP 요청 처리 및 라우팅
- 요청 검증 (Pydantic)
- 인증/인가 (JWT)
- 에러 핸들링
- API 문서 자동 생성 (Swagger)

**주요 엔드포인트:**
```
/api/v1/labs/*                 # Lab 관리
/api/v1/projects/*             # Project 관리
/api/v1/projects/{id}/datasets  # Dataset 관리
/api/v1/projects/{id}/fewshots # Few-shot 관리
/api/v1/projects/{id}/testsets # Testset 관리
/api/v1/experiments/*          # Experiment 관리
/api/v1/experiments/{id}/runs  # Run 실행
/api/v1/evaluations/*          # Evaluation 관리
/api/v1/auth/*                 # 인증
```

### 2.2 Business Logic Layer

#### 2.2.1 Lab & Project Manager
- Lab/Project CRUD
- Project workspace 관리
- 멤버 및 권한 관리

#### 2.2.2 Materials Manager
- **Dataset Manager:**
  - 파일 업로드 (CSV/Parquet)
  - 데이터 파싱 및 저장
  - Schema 추출
  - 버전 관리

- **Metadata Manager:**
  - Schema 정보 관리
  - Column 설명 관리
  - ERD 관계 관리

- **Few-shot Manager:**
  - Few-shot 예제 CRUD
  - 태그 및 검색
  - 유사도 기반 선택

- **Testset Manager:**
  - Testset CRUD
  - Test Case 관리
  - 버전 관리

- **Knowledge Manager:**
  - 문서 업로드 및 파싱
  - Chunking
  - 검색 (키워드, semantic)

#### 2.2.3 Experiment Engine
- **Prompt Builder:**
  - Prompt template 관리
  - Few-shot 선택 및 주입
  - Context 구성

- **LLM Interface:**
  - 다양한 LLM provider 추상화 (OpenAI, Vertex AI)
  - Streaming 지원
  - Token 사용량 추적
  - Rate limiting

- **SQL Executor:**
  - SQL validation
  - SQL 실행
  - 결과 포맷팅
  - 에러 핸들링

- **Run Manager:**
  - Run 생성 및 저장
  - Run 이력 관리

#### 2.2.4 Evaluation Engine
- **Test Runner:**
  - Testset 기반 자동 실행
  - 병렬 처리
  - Progress tracking

- **Comparator:**
  - SQL 비교 (exact, semantic)
  - 결과 비교
  - Diff 생성

- **Metrics Calculator:**
  - Accuracy, Precision, Recall, F1
  - 실행 시간 통계
  - Token 사용량 통계

- **Error Analyzer:**
  - 에러 분류
  - 패턴 분석
  - 개선안 제안

#### 2.2.5 Auth Manager
- 사용자 인증
- JWT 토큰 발급/검증
- 권한 확인
- Service Account 관리

### 2.3 Data Access Layer

#### 2.3.1 ORM (SQLAlchemy)
- 데이터베이스 모델 정의
- CRUD 작업
- 트랜잭션 관리
- 마이그레이션 (Alembic)

#### 2.3.2 File Storage
- 업로드된 파일 저장
- 파일 메타데이터 관리
- 파일 접근 제어

#### 2.3.3 Cache (Redis - 향후)
- LLM 응답 캐싱
- Session 관리
- Rate limiting counter

---

## 3. Data Model Architecture

### 3.1 Core Entities

```
┌──────────┐
│   Lab    │
└────┬─────┘
     │ 1:N
     │
┌────▼─────┐
│ Project  │
└────┬─────┘
     │ 1:N
     ├────────────┬────────────┬────────────┬────────────┐
     │            │            │            │            │
┌────▼─────┐ ┌───▼──────┐ ┌──▼───────┐┌──▼──────┐ ┌───▼──────┐
│ Dataset  │ │ Few-shot │ │ Testset  ││Knowledge│ │Experiment│
└──────────┘ └──────────┘ └────┬─────┘└─────────┘ └────┬─────┘
                               │                        │ 1:N
                               │ 1:N                    │
                          ┌────▼─────┐            ┌────▼─────┐
                          │TestCase  │            │   Run    │
                          └──────────┘            └────┬─────┘
                                                       │ 1:N
                                                  ┌────▼─────┐
                                                  │Evaluation│
                                                  └────┬─────┘
                                                       │ 1:N
                                                  ┌────▼─────┐
                                                  │EvalResult│
                                                  └──────────┘
```

### 3.2 Entity Relationships

- **Lab** 1:N **Project**
- **Project** 1:N **Dataset**
- **Project** 1:N **FewShot**
- **Project** 1:N **Testset**
- **Testset** 1:N **TestCase**
- **Project** 1:N **Experiment**
- **Experiment** 1:N **Run**
- **Experiment** 1:N **Evaluation**
- **Evaluation** 1:N **EvaluationResult**

---

## 4. LLM Integration Architecture

### 4.1 LLM Provider Abstraction

```python
# Abstract Interface
class LLMProvider(ABC):
    @abstractmethod
    def generate(self, prompt: str, config: LLMConfig) -> LLMResponse:
        pass

    @abstractmethod
    def stream(self, prompt: str, config: LLMConfig) -> Iterator[str]:
        pass

# Implementations
class OpenAIProvider(LLMProvider):
    # OpenAI API 구현

class VertexAIProvider(LLMProvider):
    # Google Vertex AI 구현
```

### 4.2 Prompt Construction Flow

```
1. Load Experiment Config
   ├─ Prompt Template
   ├─ Few-shot Selection Strategy
   └─ LLM Config (model, temperature, etc.)

2. Retrieve Materials
   ├─ Dataset Metadata (Schema, Column descriptions)
   ├─ Few-shot Examples (선택 전략에 따라)
   └─ Knowledge Base (관련 문서)

3. Build Prompt
   ├─ System Prompt (역할, 제약사항)
   ├─ Context (Schema, 예제)
   ├─ Few-shot Examples
   └─ User Question

4. LLM Call
   └─ Generate SQL

5. Post-processing
   ├─ SQL Validation
   ├─ SQL Execution
   └─ Result Formatting
```

### 4.3 Few-shot Selection Strategies

1. **Random Selection:** 랜덤하게 N개 선택
2. **Similarity-based Selection:** 질문과 유사한 예제 선택 (embedding 기반)
3. **Error-driven Selection:** 과거 에러가 발생한 유형의 예제 우선 선택
4. **Manual Selection:** 사용자가 직접 선택

---

## 5. Evaluation Architecture

### 5.1 Evaluation Flow

```
┌──────────────────┐
│ Start Evaluation │
└────────┬─────────┘
         │
         ▼
┌────────────────────┐
│ Load Testset       │
│ (Test Cases)       │
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│ For Each Test Case │◄─────────┐
└────────┬───────────┘          │
         │                      │
         ▼                      │
┌────────────────────┐          │
│ Generate SQL       │          │
│ (via Experiment)   │          │
└────────┬───────────┘          │
         │                      │
         ▼                      │
┌────────────────────┐          │
│ Compare SQL        │          │
│ (Exact/Semantic)   │          │
└────────┬───────────┘          │
         │                      │
         ▼                      │
┌────────────────────┐          │
│ Execute SQL        │          │
└────────┬───────────┘          │
         │                      │
         ▼                      │
┌────────────────────┐          │
│ Compare Results    │          │
└────────┬───────────┘          │
         │                      │
         ▼                      │
┌────────────────────┐          │
│ Record Result      │          │
│ (Pass/Fail/Error)  │          │
└────────┬───────────┘          │
         │                      │
         ├──────────────────────┘
         │ (more test cases)
         │
         ▼
┌────────────────────┐
│ Calculate Metrics  │
│ (Accuracy, F1, etc)│
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│ Analyze Errors     │
│ (Classify, Pattern)│
└────────┬───────────┘
         │
         ▼
┌────────────────────┐
│ Generate Report    │
└────────────────────┘
```

### 5.2 SQL Comparison Methods

1. **Exact Match:**
   - Normalize whitespace
   - Case-insensitive comparison
   - 빠르지만 정확도 낮음

2. **Semantic Match:**
   - Parse SQL to AST
   - Compare structure
   - 느리지만 정확도 높음

3. **Execution-based Match:**
   - 두 SQL을 모두 실행
   - 결과 비교
   - 가장 정확하지만 느림

### 5.3 Metrics

- **SQL Accuracy:** 정답 SQL과 일치하는 비율
- **Execution Accuracy:** 실행 결과가 정답과 일치하는 비율
- **Precision/Recall/F1:** (향후) Column/Row 단위 비교
- **Latency:** 평균/중앙값/P95 응답 시간
- **Token Usage:** 평균/합계 Token 사용량
- **Error Rate:** 에러 발생 비율
- **Error Distribution:** 에러 유형별 분포

---

## 6. Security Architecture

### 6.1 Authentication & Authorization

```
┌────────────┐
│   Client   │
└──────┬─────┘
       │ 1. Login (email/password)
       ▼
┌────────────────┐
│  Auth Service  │
└──────┬─────────┘
       │ 2. Verify credentials
       ▼
┌────────────────┐
│   Database     │
└──────┬─────────┘
       │ 3. Return user info
       ▼
┌────────────────┐
│  JWT Issuer    │
└──────┬─────────┘
       │ 4. Return JWT token
       ▼
┌────────────┐
│   Client   │
└──────┬─────┘
       │ 5. Request with token
       ▼
┌────────────────┐
│  API Endpoint  │
└──────┬─────────┘
       │ 6. Validate token
       ▼
┌────────────────┐
│ Auth Middleware│
└──────┬─────────┘
       │ 7. Check permissions
       ▼
┌────────────────┐
│  Process Req   │
└────────────────┘
```

### 6.2 Access Control Model

**Role-based Access Control (RBAC)**

| Role   | Permissions                                      |
|--------|--------------------------------------------------|
| Owner  | Full control (CRUD, manage members)              |
| Editor | Create/Read/Update (no delete, no member manage) |
| Viewer | Read-only                                        |

**Resource-level Permissions:**
- Lab-level: Lab 접근 권한
- Project-level: Project 및 하위 리소스 접근 권한
- Dataset-level: (향후) Dataset별 세밀한 권한 제어

### 6.3 Data Security

- **At Rest:** 데이터베이스 암호화 (PostgreSQL)
- **In Transit:** HTTPS/TLS
- **Secrets Management:** 환경 변수 또는 Secret Manager 사용
- **API Keys:** LLM API key는 서버에서만 관리, 클라이언트 노출 금지
- **SQL Injection Prevention:** Parameterized query 사용
- **File Upload Security:** 파일 타입 검증, 크기 제한, 바이러스 스캔 (향후)

---

## 7. Scalability & Performance

### 7.1 Performance Optimization

1. **Database Indexing:**
   - Primary keys
   - Foreign keys
   - 자주 조회되는 컬럼 (created_at, project_id 등)

2. **Query Optimization:**
   - N+1 query 방지 (eager loading)
   - Pagination
   - Selective field loading

3. **Caching:** (향후)
   - LLM 응답 캐싱 (동일 질문)
   - Metadata 캐싱
   - Dataset 샘플 캐싱

4. **Async Processing:**
   - Evaluation 비동기 실행 (Celery)
   - 파일 업로드 비동기 처리

### 7.2 Scalability Strategy

1. **Horizontal Scaling:**
   - Stateless API 서버 (여러 인스턴스)
   - Load balancer

2. **Database Scaling:**
   - Read replica
   - Connection pooling

3. **File Storage Scaling:**
   - Object Storage (S3, GCS) 사용

4. **LLM API Rate Limiting:**
   - Rate limiter 구현
   - Request queuing

---

## 8. Technology Stack

### 8.1 Backend
- **Language:** Python 3.11+
- **Web Framework:** FastAPI 0.100+
- **ORM:** SQLAlchemy 2.0+
- **Database:** PostgreSQL 15+ (Production), SQLite (Development)
- **Migration:** Alembic
- **Validation:** Pydantic V2
- **Authentication:** PyJWT
- **Testing:** pytest, pytest-asyncio

### 8.2 LLM Integration
- **OpenAI:** openai>=1.0.0
- **Google Cloud:** google-cloud-aiplatform
- **LangChain:** langchain, langchain-openai (선택적)

### 8.3 Data Processing
- **CSV:** pandas
- **Parquet:** pyarrow
- **SQL Parser:** sqlparse, sqlglot

### 8.4 CLI
- **Framework:** Click 8.0+
- **Output:** rich (테이블, progress bar)

### 8.5 Infrastructure
- **Containerization:** Docker, Docker Compose
- **CI/CD:** GitHub Actions
- **Monitoring:** (향후) Prometheus, Grafana

---

## 9. Directory Structure

```
bda-studio/
├── backend/
│   ├── alembic/                 # DB migration scripts
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app entry point
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── deps.py          # Dependencies (auth, db session)
│   │   │   └── v1/
│   │   │       ├── __init__.py
│   │   │       ├── labs.py
│   │   │       ├── projects.py
│   │   │       ├── datasets.py
│   │   │       ├── fewshots.py
│   │   │       ├── testsets.py
│   │   │       ├── experiments.py
│   │   │       ├── runs.py
│   │   │       └── evaluations.py
│   │   ├── core/
│   │   │   ├── __init__.py
│   │   │   ├── config.py        # Settings
│   │   │   ├── security.py      # Auth helpers
│   │   │   └── database.py      # DB connection
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── lab.py
│   │   │   ├── project.py
│   │   │   ├── dataset.py
│   │   │   ├── fewshot.py
│   │   │   ├── testset.py
│   │   │   ├── experiment.py
│   │   │   ├── run.py
│   │   │   └── evaluation.py
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   ├── lab.py           # Pydantic schemas
│   │   │   ├── project.py
│   │   │   └── ...
│   │   ├── services/
│   │   │   ├── __init__.py
│   │   │   ├── lab_service.py
│   │   │   ├── project_service.py
│   │   │   ├── dataset_service.py
│   │   │   ├── fewshot_service.py
│   │   │   ├── testset_service.py
│   │   │   ├── experiment_service.py
│   │   │   ├── run_service.py
│   │   │   ├── evaluation_service.py
│   │   │   └── llm/
│   │   │       ├── __init__.py
│   │   │       ├── base.py      # LLM provider interface
│   │   │       ├── openai_provider.py
│   │   │       └── vertex_provider.py
│   │   └── utils/
│   │       ├── __init__.py
│   │       ├── file_utils.py
│   │       ├── sql_utils.py
│   │       └── prompt_utils.py
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── conftest.py
│   │   ├── test_api/
│   │   ├── test_services/
│   │   └── test_models/
│   ├── requirements.txt
│   └── Dockerfile
├── cli/
│   ├── bda_cli/
│   │   ├── __init__.py
│   │   ├── main.py              # CLI entry point
│   │   ├── commands/
│   │   │   ├── __init__.py
│   │   │   ├── lab.py
│   │   │   ├── project.py
│   │   │   ├── dataset.py
│   │   │   ├── fewshot.py
│   │   │   ├── testset.py
│   │   │   ├── experiment.py
│   │   │   └── evaluation.py
│   │   ├── client.py            # API client
│   │   └── utils.py
│   ├── tests/
│   ├── requirements.txt
│   └── setup.py
├── docs/
│   ├── PRD.md
│   ├── JIRA_EPICS_AND_STORIES.md
│   ├── ARCHITECTURE.md
│   ├── API_REFERENCE.md
│   └── CLI_GUIDE.md
├── scripts/
│   ├── init_db.sh
│   ├── run_dev.sh
│   └── run_tests.sh
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

---

## 10. Deployment Architecture (향후)

### 10.1 Development
- Local Docker Compose
- SQLite database
- Mock LLM provider (테스트용)

### 10.2 Staging
- Kubernetes cluster
- PostgreSQL (managed)
- OpenAI API (dev key)

### 10.3 Production
- Kubernetes cluster (multi-zone)
- PostgreSQL (HA, read replica)
- Google Vertex AI
- Cloud Storage (GCS)
- VPC-SC, Cloud Armor

---

## 11. API Design Principles

### 11.1 RESTful API
- **Resource-based URLs:** `/api/v1/projects/{id}`
- **HTTP Methods:** GET, POST, PUT, DELETE
- **Status Codes:**
  - 200: OK
  - 201: Created
  - 400: Bad Request
  - 401: Unauthorized
  - 403: Forbidden
  - 404: Not Found
  - 500: Internal Server Error

### 11.2 Request/Response Format
- **Content-Type:** `application/json`
- **Pagination:** `?page=1&page_size=20`
- **Filtering:** `?status=active&created_after=2025-01-01`
- **Sorting:** `?sort_by=created_at&order=desc`

### 11.3 Error Response Format
```json
{
  "error": {
    "code": "RESOURCE_NOT_FOUND",
    "message": "Project with id 123 not found",
    "details": {}
  }
}
```

---

## 12. Testing Strategy

### 12.1 Unit Tests
- 각 service 함수 테스트
- Mock을 사용하여 외부 의존성 격리
- Coverage > 80%

### 12.2 Integration Tests
- API endpoint 테스트
- 실제 데이터베이스 사용 (test DB)
- LLM provider는 mock 사용

### 12.3 End-to-End Tests
- 전체 워크플로우 테스트
  - Project 생성 → Materials 업로드 → Experiment 실행 → Evaluation
- CLI 명령 테스트

### 12.4 Performance Tests
- Load testing (Locust)
- LLM API rate limiting 테스트
- Database query 성능 테스트

---

## 13. Monitoring & Logging

### 13.1 Logging
- **Level:** DEBUG, INFO, WARNING, ERROR, CRITICAL
- **Format:** JSON (structured logging)
- **Fields:** timestamp, level, message, user_id, request_id, trace_id

### 13.2 Metrics (향후)
- API latency (P50, P95, P99)
- Request rate
- Error rate
- LLM API usage (token, cost)
- Database connection pool

### 13.3 Alerting (향후)
- Error rate > threshold
- Latency > threshold
- LLM API cost > budget

---

이 아키텍처는 MVP 단계에서 시작하여 점진적으로 확장될 수 있도록 설계되었습니다.

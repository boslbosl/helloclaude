# BDA Studio - Database Schema Design

**작성일:** 2025-11-19
**버전:** v1.0

---

## 1. Schema Overview

BDA Studio는 LLMOps 플랫폼으로, 다음과 같은 주요 엔티티를 관리합니다:

- **Lab:** Assistant 개발을 위한 최상위 조직 단위
- **Project:** Lab 내의 독립된 작업 공간
- **Dataset:** 분석 대상 데이터
- **FewShot:** LLM 학습을 위한 예제 (질문-SQL 쌍)
- **Testset:** 평가용 테스트 케이스 묶음
- **TestCase:** Testset 내의 개별 테스트 케이스
- **Knowledge:** Domain-specific 문서
- **Experiment:** LLM 실험 설정
- **Run:** Experiment 실행 이력
- **Evaluation:** Testset 기반 평가
- **EvaluationResult:** 개별 TestCase 평가 결과

---

## 2. ERD (Entity-Relationship Diagram)

```
┌──────────────────────────────────────────────────────────────────────┐
│                           Database Schema                             │
└──────────────────────────────────────────────────────────────────────┘

┌─────────────┐
│    Lab      │
├─────────────┤
│ id          │ PK, UUID
│ name        │ VARCHAR(255), NOT NULL, UNIQUE
│ description │ TEXT
│ created_at  │ TIMESTAMP, NOT NULL
│ updated_at  │ TIMESTAMP, NOT NULL
└──────┬──────┘
       │ 1:N
       │
┌──────▼──────┐
│   Project   │
├─────────────┤
│ id          │ PK, UUID
│ lab_id      │ FK → Lab.id, NOT NULL
│ name        │ VARCHAR(255), NOT NULL
│ description │ TEXT
│ status      │ VARCHAR(50), DEFAULT 'active'
│ created_at  │ TIMESTAMP, NOT NULL
│ updated_at  │ TIMESTAMP, NOT NULL
└──────┬──────┘
       │
       ├────────────────┬────────────────┬────────────────┬────────────────┐
       │ 1:N            │ 1:N            │ 1:N            │ 1:N            │ 1:N
       │                │                │                │                │
┌──────▼──────┐  ┌──────▼──────┐  ┌──────▼──────┐  ┌──────▼──────┐  ┌──────▼──────┐
│   Dataset   │  │  FewShot    │  │   Testset   │  │  Knowledge  │  │ Experiment  │
├─────────────┤  ├─────────────┤  ├─────────────┤  ├─────────────┤  ├─────────────┤
│ id          │  │ id          │  │ id          │  │ id          │  │ id          │
│ project_id  │  │ project_id  │  │ project_id  │  │ project_id  │  │ project_id  │
│ name        │  │ question    │  │ name        │  │ title       │  │ name        │
│ file_path   │  │ sql         │  │ description │  │ content     │  │ description │
│ file_type   │  │ description │  │ version     │  │ category    │  │ config_json │
│ row_count   │  │ tags        │  │ created_at  │  │ tags        │  │ created_at  │
│ column_count│  │ created_at  │  │ updated_at  │  │ created_at  │  │ updated_at  │
│ schema_json │  │ updated_at  │  └──────┬──────┘  │ updated_at  │  └──────┬──────┘
│ version     │  └─────────────┘         │ 1:N     └─────────────┘         │
│ created_at  │                           │                                 │ 1:N
│ updated_at  │                    ┌──────▼──────┐                          │
└─────────────┘                    │  TestCase   │                   ┌──────▼──────┐
                                   ├─────────────┤                   │     Run     │
                                   │ id          │                   ├─────────────┤
                                   │ testset_id  │                   │ id          │
                                   │ question    │                   │ experiment_id
                                   │ expected_sql│                   │ question    │
                                   │ expected_result_json            │ generated_sql
                                   │ created_at  │                   │ execution_result_json
                                   │ updated_at  │                   │ status      │
                                   └─────────────┘                   │ latency_ms  │
                                                                     │ token_count │
                                                                     │ error_message
                                                                     │ created_at  │
                                                                     └──────┬──────┘
                                                                            │
                          ┌─────────────────────────────────────────────────┘
                          │ N:1
                   ┌──────▼──────┐
                   │ Evaluation  │
                   ├─────────────┤
                   │ id          │
                   │ experiment_id
                   │ testset_id  │
                   │ status      │
                   │ metrics_json│
                   │ started_at  │
                   │ completed_at│
                   │ created_at  │
                   │ updated_at  │
                   └──────┬──────┘
                          │ 1:N
                   ┌──────▼──────────┐
                   │EvaluationResult │
                   ├─────────────────┤
                   │ id              │
                   │ evaluation_id   │
                   │ testcase_id     │
                   │ run_id          │
                   │ passed          │
                   │ sql_match       │
                   │ result_match    │
                   │ error_type      │
                   │ error_message   │
                   │ created_at      │
                   └─────────────────┘
```

---

## 3. Table Definitions

### 3.1 Lab

Lab은 여러 Project를 포함하는 최상위 조직 단위입니다.

```sql
CREATE TABLE labs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(255) NOT NULL UNIQUE,
    description TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_labs_name ON labs(name);
CREATE INDEX idx_labs_created_at ON labs(created_at);
```

**Fields:**
- `id`: Primary key (UUID)
- `name`: Lab 이름 (unique)
- `description`: Lab 설명
- `created_at`: 생성 시간
- `updated_at`: 수정 시간

---

### 3.2 Project

Project는 Lab 내의 독립된 작업 공간입니다.

```sql
CREATE TABLE projects (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    lab_id UUID NOT NULL REFERENCES labs(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    status VARCHAR(50) NOT NULL DEFAULT 'active',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_project_name_per_lab UNIQUE (lab_id, name)
);

CREATE INDEX idx_projects_lab_id ON projects(lab_id);
CREATE INDEX idx_projects_status ON projects(status);
CREATE INDEX idx_projects_created_at ON projects(created_at);
```

**Fields:**
- `id`: Primary key (UUID)
- `lab_id`: Foreign key → Lab
- `name`: Project 이름 (Lab 내에서 unique)
- `description`: Project 설명
- `status`: 상태 (`active`, `archived`, `deleted`)
- `created_at`: 생성 시간
- `updated_at`: 수정 시간

---

### 3.3 Dataset

Dataset은 분석 대상 데이터를 나타냅니다.

```sql
CREATE TABLE datasets (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    file_path VARCHAR(500) NOT NULL,
    file_type VARCHAR(50) NOT NULL,
    row_count INTEGER,
    column_count INTEGER,
    schema_json JSONB,
    version INTEGER NOT NULL DEFAULT 1,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_dataset_name_per_project UNIQUE (project_id, name, version)
);

CREATE INDEX idx_datasets_project_id ON datasets(project_id);
CREATE INDEX idx_datasets_created_at ON datasets(created_at);
CREATE INDEX idx_datasets_version ON datasets(version);
```

**Fields:**
- `id`: Primary key (UUID)
- `project_id`: Foreign key → Project
- `name`: Dataset 이름
- `file_path`: 파일 저장 경로
- `file_type`: 파일 타입 (`csv`, `parquet`)
- `row_count`: 행 개수
- `column_count`: 열 개수
- `schema_json`: Schema 정보 (JSON)
  ```json
  {
    "columns": [
      {"name": "id", "type": "INTEGER", "nullable": false},
      {"name": "name", "type": "VARCHAR", "nullable": true}
    ]
  }
  ```
- `version`: 버전 번호
- `created_at`: 생성 시간
- `updated_at`: 수정 시간

---

### 3.4 FewShot

FewShot은 LLM이 학습할 질문-SQL 예제입니다.

```sql
CREATE TABLE fewshots (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    question TEXT NOT NULL,
    sql TEXT NOT NULL,
    description TEXT,
    tags TEXT[],
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_fewshots_project_id ON fewshots(project_id);
CREATE INDEX idx_fewshots_tags ON fewshots USING GIN(tags);
CREATE INDEX idx_fewshots_created_at ON fewshots(created_at);
```

**Fields:**
- `id`: Primary key (UUID)
- `project_id`: Foreign key → Project
- `question`: 자연어 질문
- `sql`: 정답 SQL
- `description`: 예제 설명
- `tags`: 태그 배열 (검색용)
- `created_at`: 생성 시간
- `updated_at`: 수정 시간

---

### 3.5 Testset

Testset은 평가용 테스트 케이스 묶음입니다.

```sql
CREATE TABLE testsets (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    version INTEGER NOT NULL DEFAULT 1,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_testset_name_per_project UNIQUE (project_id, name, version)
);

CREATE INDEX idx_testsets_project_id ON testsets(project_id);
CREATE INDEX idx_testsets_created_at ON testsets(created_at);
```

**Fields:**
- `id`: Primary key (UUID)
- `project_id`: Foreign key → Project
- `name`: Testset 이름
- `description`: Testset 설명
- `version`: 버전 번호
- `created_at`: 생성 시간
- `updated_at`: 수정 시간

---

### 3.6 TestCase

TestCase는 Testset 내의 개별 테스트 케이스입니다.

```sql
CREATE TABLE testcases (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    testset_id UUID NOT NULL REFERENCES testsets(id) ON DELETE CASCADE,
    question TEXT NOT NULL,
    expected_sql TEXT NOT NULL,
    expected_result_json JSONB,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_testcases_testset_id ON testcases(testset_id);
CREATE INDEX idx_testcases_created_at ON testcases(created_at);
```

**Fields:**
- `id`: Primary key (UUID)
- `testset_id`: Foreign key → Testset
- `question`: 자연어 질문
- `expected_sql`: 예상 정답 SQL
- `expected_result_json`: 예상 실행 결과 (JSON)
- `created_at`: 생성 시간
- `updated_at`: 수정 시간

---

### 3.7 Knowledge

Knowledge는 Domain-specific 문서입니다.

```sql
CREATE TABLE knowledge (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    category VARCHAR(100),
    tags TEXT[],
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_knowledge_project_id ON knowledge(project_id);
CREATE INDEX idx_knowledge_category ON knowledge(category);
CREATE INDEX idx_knowledge_tags ON knowledge USING GIN(tags);
CREATE INDEX idx_knowledge_created_at ON knowledge(created_at);
```

**Fields:**
- `id`: Primary key (UUID)
- `project_id`: Foreign key → Project
- `title`: 문서 제목
- `content`: 문서 내용
- `category`: 카테고리
- `tags`: 태그 배열
- `created_at`: 생성 시간
- `updated_at`: 수정 시간

---

### 3.8 Experiment

Experiment는 LLM 실험 설정을 나타냅니다.

```sql
CREATE TABLE experiments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    project_id UUID NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    config_json JSONB NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT unique_experiment_name_per_project UNIQUE (project_id, name)
);

CREATE INDEX idx_experiments_project_id ON experiments(project_id);
CREATE INDEX idx_experiments_created_at ON experiments(created_at);
```

**Fields:**
- `id`: Primary key (UUID)
- `project_id`: Foreign key → Project
- `name`: Experiment 이름 (Project 내에서 unique)
- `description`: Experiment 설명
- `config_json`: 실험 설정 (JSON)
  ```json
  {
    "prompt_template": "...",
    "fewshot_strategy": "random",
    "fewshot_count": 3,
    "llm_provider": "openai",
    "llm_model": "gpt-4",
    "temperature": 0.0,
    "max_tokens": 500
  }
  ```
- `created_at`: 생성 시간
- `updated_at`: 수정 시간

---

### 3.9 Run

Run은 Experiment 실행 이력입니다.

```sql
CREATE TABLE runs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    experiment_id UUID NOT NULL REFERENCES experiments(id) ON DELETE CASCADE,
    question TEXT NOT NULL,
    generated_sql TEXT,
    execution_result_json JSONB,
    status VARCHAR(50) NOT NULL,
    latency_ms INTEGER,
    token_count INTEGER,
    error_message TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_runs_experiment_id ON runs(experiment_id);
CREATE INDEX idx_runs_status ON runs(status);
CREATE INDEX idx_runs_created_at ON runs(created_at);
```

**Fields:**
- `id`: Primary key (UUID)
- `experiment_id`: Foreign key → Experiment
- `question`: 자연어 질문
- `generated_sql`: 생성된 SQL
- `execution_result_json`: 실행 결과 (JSON)
- `status`: 상태 (`success`, `failed`, `error`)
- `latency_ms`: 실행 시간 (밀리초)
- `token_count`: Token 사용량
- `error_message`: 에러 메시지 (실패 시)
- `created_at`: 생성 시간

---

### 3.10 Evaluation

Evaluation은 Testset 기반 평가를 나타냅니다.

```sql
CREATE TABLE evaluations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    experiment_id UUID NOT NULL REFERENCES experiments(id) ON DELETE CASCADE,
    testset_id UUID NOT NULL REFERENCES testsets(id) ON DELETE CASCADE,
    status VARCHAR(50) NOT NULL DEFAULT 'pending',
    metrics_json JSONB,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_evaluations_experiment_id ON evaluations(experiment_id);
CREATE INDEX idx_evaluations_testset_id ON evaluations(testset_id);
CREATE INDEX idx_evaluations_status ON evaluations(status);
CREATE INDEX idx_evaluations_created_at ON evaluations(created_at);
```

**Fields:**
- `id`: Primary key (UUID)
- `experiment_id`: Foreign key → Experiment
- `testset_id`: Foreign key → Testset
- `status`: 상태 (`pending`, `running`, `completed`, `failed`)
- `metrics_json`: 평가 지표 (JSON)
  ```json
  {
    "accuracy": 0.85,
    "sql_match_rate": 0.80,
    "result_match_rate": 0.85,
    "avg_latency_ms": 1200,
    "total_tokens": 15000,
    "error_rate": 0.05
  }
  ```
- `started_at`: 시작 시간
- `completed_at`: 완료 시간
- `created_at`: 생성 시간
- `updated_at`: 수정 시간

---

### 3.11 EvaluationResult

EvaluationResult는 개별 TestCase 평가 결과입니다.

```sql
CREATE TABLE evaluation_results (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    evaluation_id UUID NOT NULL REFERENCES evaluations(id) ON DELETE CASCADE,
    testcase_id UUID NOT NULL REFERENCES testcases(id) ON DELETE CASCADE,
    run_id UUID REFERENCES runs(id) ON DELETE SET NULL,
    passed BOOLEAN NOT NULL,
    sql_match BOOLEAN,
    result_match BOOLEAN,
    error_type VARCHAR(100),
    error_message TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_evaluation_results_evaluation_id ON evaluation_results(evaluation_id);
CREATE INDEX idx_evaluation_results_testcase_id ON evaluation_results(testcase_id);
CREATE INDEX idx_evaluation_results_passed ON evaluation_results(passed);
CREATE INDEX idx_evaluation_results_error_type ON evaluation_results(error_type);
```

**Fields:**
- `id`: Primary key (UUID)
- `evaluation_id`: Foreign key → Evaluation
- `testcase_id`: Foreign key → TestCase
- `run_id`: Foreign key → Run (nullable)
- `passed`: Pass 여부
- `sql_match`: SQL 일치 여부
- `result_match`: 실행 결과 일치 여부
- `error_type`: 에러 타입 (`schema_mismatch`, `join_error`, `syntax_error`, etc.)
- `error_message`: 에러 메시지
- `created_at`: 생성 시간

---

## 4. Indexes

효율적인 쿼리를 위해 다음 인덱스를 생성합니다:

### 4.1 Primary Key Indexes
모든 테이블의 `id` 컬럼에 자동 생성

### 4.2 Foreign Key Indexes
- `projects.lab_id`
- `datasets.project_id`
- `fewshots.project_id`
- `testsets.project_id`
- `testcases.testset_id`
- `knowledge.project_id`
- `experiments.project_id`
- `runs.experiment_id`
- `evaluations.experiment_id`
- `evaluations.testset_id`
- `evaluation_results.evaluation_id`
- `evaluation_results.testcase_id`

### 4.3 Query Optimization Indexes
- `labs.name`
- `labs.created_at`
- `projects.status`
- `projects.created_at`
- `datasets.created_at`
- `datasets.version`
- `fewshots.tags` (GIN index)
- `fewshots.created_at`
- `testsets.created_at`
- `testcases.created_at`
- `knowledge.category`
- `knowledge.tags` (GIN index)
- `experiments.created_at`
- `runs.status`
- `runs.created_at`
- `evaluations.status`
- `evaluations.created_at`
- `evaluation_results.passed`
- `evaluation_results.error_type`

---

## 5. Relationships

### 5.1 One-to-Many
- Lab → Projects (1:N)
- Project → Datasets (1:N)
- Project → FewShots (1:N)
- Project → Testsets (1:N)
- Project → Knowledge (1:N)
- Project → Experiments (1:N)
- Testset → TestCases (1:N)
- Experiment → Runs (1:N)
- Experiment → Evaluations (1:N)
- Evaluation → EvaluationResults (1:N)

### 5.2 Many-to-One
- EvaluationResult → TestCase (N:1)
- EvaluationResult → Run (N:1, optional)

---

## 6. Data Integrity Constraints

### 6.1 NOT NULL Constraints
필수 필드에 NOT NULL 제약 조건 적용

### 6.2 UNIQUE Constraints
- `labs.name`
- `(projects.lab_id, projects.name)`
- `(datasets.project_id, datasets.name, datasets.version)`
- `(testsets.project_id, testsets.name, testsets.version)`
- `(experiments.project_id, experiments.name)`

### 6.3 FOREIGN KEY Constraints
모든 FK에 `ON DELETE CASCADE` 또는 `ON DELETE SET NULL` 적용

### 6.4 CHECK Constraints (향후)
- `projects.status IN ('active', 'archived', 'deleted')`
- `runs.status IN ('success', 'failed', 'error')`
- `evaluations.status IN ('pending', 'running', 'completed', 'failed')`

---

## 7. JSON Fields Structure

### 7.1 datasets.schema_json
```json
{
  "columns": [
    {
      "name": "id",
      "type": "INTEGER",
      "nullable": false,
      "description": "Unique identifier"
    },
    {
      "name": "name",
      "type": "VARCHAR",
      "nullable": true,
      "description": "User name"
    }
  ],
  "primary_key": ["id"],
  "foreign_keys": [
    {
      "column": "user_id",
      "ref_table": "users",
      "ref_column": "id"
    }
  ]
}
```

### 7.2 experiments.config_json
```json
{
  "prompt_template": "Generate SQL based on the question: {question}",
  "fewshot_strategy": "random",
  "fewshot_count": 3,
  "fewshot_ids": ["uuid1", "uuid2"],
  "llm_provider": "openai",
  "llm_model": "gpt-4",
  "temperature": 0.0,
  "max_tokens": 500,
  "top_p": 1.0
}
```

### 7.3 runs.execution_result_json
```json
{
  "columns": ["id", "name", "count"],
  "rows": [
    [1, "Alice", 10],
    [2, "Bob", 20]
  ],
  "row_count": 2
}
```

### 7.4 evaluations.metrics_json
```json
{
  "total_cases": 100,
  "passed_cases": 85,
  "failed_cases": 10,
  "error_cases": 5,
  "accuracy": 0.85,
  "sql_match_rate": 0.80,
  "result_match_rate": 0.85,
  "avg_latency_ms": 1200,
  "p95_latency_ms": 2000,
  "total_tokens": 15000,
  "avg_tokens": 150,
  "error_rate": 0.05,
  "error_distribution": {
    "schema_mismatch": 3,
    "join_error": 2,
    "syntax_error": 0
  }
}
```

---

## 8. Migration Strategy

### 8.1 Initial Setup
Alembic을 사용하여 데이터베이스 마이그레이션 관리:

```bash
# 마이그레이션 초기화
alembic init alembic

# 마이그레이션 파일 생성
alembic revision --autogenerate -m "Initial schema"

# 마이그레이션 적용
alembic upgrade head

# 롤백
alembic downgrade -1
```

### 8.2 Version Control
- 모든 스키마 변경은 마이그레이션 파일로 관리
- 마이그레이션 파일은 Git으로 버전 관리

---

## 9. Backup & Recovery

### 9.1 Backup Strategy
- **Daily:** Full database backup
- **Hourly:** Incremental backup
- **Retention:** 30 days

### 9.2 Recovery
- PostgreSQL WAL (Write-Ahead Logging)
- Point-in-Time Recovery (PITR)

---

## 10. Performance Considerations

### 10.1 Query Optimization
- 적절한 인덱스 사용
- N+1 query 방지 (eager loading)
- Pagination 적용

### 10.2 Connection Pooling
- SQLAlchemy connection pool 설정
- Max connections: 20-50 (환경에 따라 조정)

### 10.3 JSON Query Optimization
- PostgreSQL JSONB 사용 (GIN index 지원)
- 자주 조회되는 JSON 필드는 별도 컬럼으로 추출 고려

---

## 11. Security

### 11.1 SQL Injection Prevention
- Parameterized queries (SQLAlchemy ORM 사용)
- User input validation

### 11.2 Data Encryption
- At rest: PostgreSQL encryption
- In transit: SSL/TLS

### 11.3 Access Control
- Row-level security (향후)
- Column-level encryption (민감 정보)

---

이 데이터베이스 스키마는 MVP 단계를 위한 설계이며, 향후 요구사항에 따라 확장될 수 있습니다.

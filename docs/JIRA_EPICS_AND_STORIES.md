# BDA Studio - JIRA Epic & Story Template

**프로젝트:** Big Data Assistant (BDA) Studio
**작성일:** 2025-11-19
**버전:** v1.0

---

## Epic Hierarchy

```
Epic 1: Lab & Project 관리 시스템
  ├─ Story 1.1: Lab 생성 및 관리
  ├─ Story 1.2: Project 생성 및 관리
  └─ Story 1.3: Project 접근 권한 관리

Epic 2: Materials 관리 시스템
  ├─ Story 2.1: Dataset 업로드 및 관리
  ├─ Story 2.2: Metadata 관리
  ├─ Story 2.3: Few-shot 예제 관리
  ├─ Story 2.4: Testset 관리
  └─ Story 2.5: Knowledge Base 관리

Epic 3: Experiment 실행 엔진
  ├─ Story 3.1: Experiment 설정 및 생성
  ├─ Story 3.2: LLM 기반 Text-to-SQL 실행
  ├─ Story 3.3: Streaming 응답 지원
  └─ Story 3.4: Experiment 결과 저장

Epic 4: Evaluation & Feedback 시스템
  ├─ Story 4.1: Testset 기반 자동 평가
  ├─ Story 4.2: 성능 지표 계산 (Accuracy, F1)
  ├─ Story 4.3: Error 분석 및 분류
  └─ Story 4.4: 개선안 자동 제안

Epic 5: CLI & SDK
  ├─ Story 5.1: CLI 기본 구조 및 Project 관리 명령
  ├─ Story 5.2: Materials 업로드 명령
  ├─ Story 5.3: Experiment 실행 명령
  └─ Story 5.4: Evaluation 명령
```

---

## 📦 Epic 1: Lab & Project 관리 시스템

### Epic 정보
- **Epic ID:** BDA-EPIC-001
- **Priority:** Highest
- **Phase:** MVP (Phase 1)
- **Description:** Assistant 개발을 위한 Lab 및 Project 구조를 제공하고, Project 단위로 Materials, Experiments, Evaluation을 관리

---

### 🎯 Story 1.1: Lab 생성 및 관리

**Story ID:** BDA-001
**Priority:** High
**Story Points:** 3

#### User Story
```
As a 데이터 분석가
I want to Lab을 생성하고 관리할 수 있기를 원한다
So that 여러 Assistant 개발 프로젝트를 조직화할 수 있다
```

#### Acceptance Criteria
- [ ] Lab을 생성할 수 있다 (이름, 설명, 소유자)
- [ ] Lab 목록을 조회할 수 있다
- [ ] Lab 상세 정보를 조회할 수 있다
- [ ] Lab 정보를 수정할 수 있다
- [ ] Lab을 삭제할 수 있다 (soft delete)
- [ ] Lab 생성 시 자동으로 고유 ID가 부여된다
- [ ] Lab 생성/수정/삭제 이력이 기록된다

#### Technical Tasks
- [ ] Lab 데이터 모델 설계
- [ ] Lab CRUD API 엔드포인트 구현
- [ ] Lab 관리 CLI 명령 구현
- [ ] Lab 단위 테스트 작성

---

### 🎯 Story 1.2: Project 생성 및 관리

**Story ID:** BDA-002
**Priority:** Highest
**Story Points:** 5

#### User Story
```
As a 개발자
I want to Lab 내에 Project를 생성하고 관리할 수 있기를 원한다
So that Assistant 개발을 위한 독립된 작업 공간을 가질 수 있다
```

#### Acceptance Criteria
- [ ] Lab 내에 Project를 생성할 수 있다
- [ ] Project는 이름, 설명, 목표를 가진다
- [ ] Project 목록을 조회할 수 있다 (Lab별)
- [ ] Project 상세 정보를 조회할 수 있다
- [ ] Project 정보를 수정할 수 있다
- [ ] Project를 삭제할 수 있다 (cascade delete 옵션)
- [ ] Project는 고유한 workspace를 가진다
- [ ] Project 상태를 관리할 수 있다 (active, archived, deleted)

#### Technical Tasks
- [ ] Project 데이터 모델 설계
- [ ] Project CRUD API 엔드포인트 구현
- [ ] Lab-Project 관계 설정
- [ ] Project workspace 디렉토리 구조 설계
- [ ] Project 관리 CLI 명령 구현
- [ ] Project 단위 테스트 작성

---

### 🎯 Story 1.3: Project 접근 권한 관리

**Story ID:** BDA-003
**Priority:** Medium
**Story Points:** 5

#### User Story
```
As a 관리자
I want to Project별로 사용자 접근 권한을 설정할 수 있기를 원한다
So that 데이터 보안과 협업을 동시에 지원할 수 있다
```

#### Acceptance Criteria
- [ ] Project에 사용자를 추가할 수 있다 (role: owner, editor, viewer)
- [ ] Project 멤버 목록을 조회할 수 있다
- [ ] Project 멤버의 권한을 변경할 수 있다
- [ ] Project 멤버를 제거할 수 있다
- [ ] Role에 따라 API 접근이 제어된다
- [ ] Service Account 기반 접근을 지원한다

#### Technical Tasks
- [ ] User 및 Role 데이터 모델 설계
- [ ] ProjectMember 관계 테이블 설계
- [ ] 권한 체크 미들웨어 구현
- [ ] 접근 권한 API 엔드포인트 구현
- [ ] 권한 관리 CLI 명령 구현
- [ ] 권한 테스트 작성

---

## 📚 Epic 2: Materials 관리 시스템

### Epic 정보
- **Epic ID:** BDA-EPIC-002
- **Priority:** Highest
- **Phase:** MVP (Phase 1)
- **Description:** Assistant 학습에 필요한 다양한 재료(Data, Metadata, Few-shot, Testset, Knowledge)를 업로드하고 관리

---

### 🎯 Story 2.1: Dataset 업로드 및 관리

**Story ID:** BDA-004
**Priority:** High
**Story Points:** 8

#### User Story
```
As a 데이터 분석가
I want to CSV/Parquet 파일을 업로드하여 Dataset으로 등록할 수 있기를 원한다
So that LLM이 분석할 데이터를 제공할 수 있다
```

#### Acceptance Criteria
- [ ] CSV/Parquet 파일을 업로드할 수 있다
- [ ] 업로드된 파일은 내부 데이터베이스에 저장된다
- [ ] Dataset 메타정보를 조회할 수 있다 (테이블명, 컬럼, 행 수)
- [ ] Dataset 샘플 데이터를 조회할 수 있다
- [ ] Dataset 목록을 조회할 수 있다 (Project별)
- [ ] Dataset을 삭제할 수 있다
- [ ] Dataset 버전 관리를 지원한다
- [ ] 대용량 파일 업로드를 지원한다 (streaming)

#### Technical Tasks
- [ ] Dataset 데이터 모델 설계
- [ ] 파일 업로드 처리 로직 구현 (CSV/Parquet parser)
- [ ] Dataset 저장소 구현 (file system + metadata DB)
- [ ] Dataset CRUD API 엔드포인트 구현
- [ ] Dataset 버전 관리 로직 구현
- [ ] Dataset CLI 명령 구현
- [ ] Dataset 단위 테스트 작성

---

### 🎯 Story 2.2: Metadata 관리

**Story ID:** BDA-005
**Priority:** High
**Story Points:** 5

#### User Story
```
As a 개발자
I want to Dataset의 Schema 및 Column 설명을 등록할 수 있기를 원한다
So that LLM이 데이터 구조를 이해하고 정확한 SQL을 생성할 수 있다
```

#### Acceptance Criteria
- [ ] Dataset별 Schema 정보를 등록할 수 있다
- [ ] Column별 설명을 추가할 수 있다
- [ ] Column 타입 및 제약조건을 정의할 수 있다
- [ ] Table 간 관계(Foreign Key)를 정의할 수 있다
- [ ] Metadata를 JSON 형식으로 import/export할 수 있다
- [ ] Metadata 변경 이력을 조회할 수 있다

#### Technical Tasks
- [ ] Metadata 데이터 모델 설계
- [ ] Schema 자동 추출 로직 구현
- [ ] Metadata CRUD API 엔드포인트 구현
- [ ] Metadata 버전 관리 구현
- [ ] Metadata CLI 명령 구현
- [ ] Metadata 단위 테스트 작성

---

### 🎯 Story 2.3: Few-shot 예제 관리

**Story ID:** BDA-006
**Priority:** Highest
**Story Points:** 5

#### User Story
```
As a 개발자
I want to 질문-SQL 쌍의 Few-shot 예제를 등록하고 관리할 수 있기를 원한다
So that LLM이 더 정확한 SQL을 생성하도록 학습시킬 수 있다
```

#### Acceptance Criteria
- [ ] Few-shot 예제를 개별적으로 등록할 수 있다 (question, sql, description)
- [ ] JSON/CSV 파일로 Few-shot 예제를 일괄 업로드할 수 있다
- [ ] Few-shot 예제 목록을 조회할 수 있다 (Project별)
- [ ] Few-shot 예제를 수정할 수 있다
- [ ] Few-shot 예제를 삭제할 수 있다
- [ ] Few-shot 예제에 태그를 추가할 수 있다
- [ ] Few-shot 예제를 검색할 수 있다 (키워드, 태그)
- [ ] Few-shot 예제의 사용 통계를 조회할 수 있다

#### Technical Tasks
- [ ] FewShot 데이터 모델 설계
- [ ] FewShot CRUD API 엔드포인트 구현
- [ ] JSON/CSV 파일 파싱 및 일괄 등록 구현
- [ ] FewShot 검색 기능 구현
- [ ] FewShot CLI 명령 구현
- [ ] FewShot 단위 테스트 작성

---

### 🎯 Story 2.4: Testset 관리

**Story ID:** BDA-007
**Priority:** Highest
**Story Points:** 5

#### User Story
```
As a 개발자
I want to 평가용 Testset(질문-정답SQL)을 등록하고 관리할 수 있기를 원한다
So that Assistant의 성능을 객관적으로 평가할 수 있다
```

#### Acceptance Criteria
- [ ] Testset을 생성할 수 있다 (이름, 설명)
- [ ] Testset에 Test Case를 추가할 수 있다 (question, expected_sql, expected_result)
- [ ] JSON/CSV 파일로 Test Case를 일괄 업로드할 수 있다
- [ ] Testset 목록을 조회할 수 있다 (Project별)
- [ ] Testset 상세 정보를 조회할 수 있다 (Test Case 포함)
- [ ] Test Case를 수정할 수 있다
- [ ] Test Case를 삭제할 수 있다
- [ ] Testset 버전 관리를 지원한다

#### Technical Tasks
- [ ] Testset 데이터 모델 설계
- [ ] TestCase 데이터 모델 설계
- [ ] Testset CRUD API 엔드포인트 구현
- [ ] JSON/CSV 파일 파싱 및 일괄 등록 구현
- [ ] Testset 버전 관리 구현
- [ ] Testset CLI 명령 구현
- [ ] Testset 단위 테스트 작성

---

### 🎯 Story 2.5: Knowledge Base 관리

**Story ID:** BDA-008
**Priority:** Medium
**Story Points:** 5

#### User Story
```
As a 데이터 분석가
I want to Domain-specific 문서/FAQ를 등록할 수 있기를 원한다
So that LLM이 도메인 지식을 활용하여 더 정확한 분석을 할 수 있다
```

#### Acceptance Criteria
- [ ] 텍스트 문서를 업로드할 수 있다 (txt, md, pdf)
- [ ] 문서를 chunking하여 저장한다
- [ ] 문서에 메타데이터를 추가할 수 있다 (제목, 카테고리, 태그)
- [ ] 문서 목록을 조회할 수 있다
- [ ] 문서 내용을 검색할 수 있다 (키워드, semantic search)
- [ ] 문서를 수정/삭제할 수 있다

#### Technical Tasks
- [ ] Knowledge 데이터 모델 설계
- [ ] 문서 파싱 및 chunking 로직 구현
- [ ] Knowledge CRUD API 엔드포인트 구현
- [ ] 문서 검색 기능 구현
- [ ] Knowledge CLI 명령 구현
- [ ] Knowledge 단위 테스트 작성

---

## 🧪 Epic 3: Experiment 실행 엔진

### Epic 정보
- **Epic ID:** BDA-EPIC-003
- **Priority:** Highest
- **Phase:** MVP (Phase 1)
- **Description:** LLM 기반 Text-to-SQL 실험을 실행하고 결과를 저장

---

### 🎯 Story 3.1: Experiment 설정 및 생성

**Story ID:** BDA-009
**Priority:** Highest
**Story Points:** 5

#### User Story
```
As a 개발자
I want to Experiment를 생성하고 설정할 수 있기를 원한다
So that 다양한 Prompt, Few-shot, LLM 조합을 실험할 수 있다
```

#### Acceptance Criteria
- [ ] Experiment를 생성할 수 있다 (이름, 설명)
- [ ] Experiment 설정을 정의할 수 있다
  - Prompt template
  - Few-shot 선택 (개수, 선택 방식)
  - LLM model 선택
  - Temperature, max_tokens 등 파라미터
- [ ] Experiment 목록을 조회할 수 있다 (Project별)
- [ ] Experiment 상세 정보를 조회할 수 있다
- [ ] Experiment 설정을 수정할 수 있다
- [ ] Experiment를 복제할 수 있다

#### Technical Tasks
- [ ] Experiment 데이터 모델 설계
- [ ] ExperimentConfig 데이터 모델 설계
- [ ] Experiment CRUD API 엔드포인트 구현
- [ ] Experiment CLI 명령 구현
- [ ] Experiment 단위 테스트 작성

---

### 🎯 Story 3.2: LLM 기반 Text-to-SQL 실행

**Story ID:** BDA-010
**Priority:** Highest
**Story Points:** 13

#### User Story
```
As a 개발자
I want to 자연어 질문을 입력하여 SQL을 생성할 수 있기를 원한다
So that LLM Assistant의 성능을 테스트할 수 있다
```

#### Acceptance Criteria
- [ ] 자연어 질문을 입력받는다
- [ ] Experiment 설정에 따라 Prompt를 구성한다
- [ ] Few-shot 예제를 선택하여 Prompt에 포함한다
- [ ] LLM을 호출하여 SQL을 생성한다
- [ ] 생성된 SQL을 검증한다 (syntax check)
- [ ] SQL을 실행하고 결과를 반환한다
- [ ] 실행 로그를 저장한다 (입력, 출력, latency, token 수)
- [ ] 에러 발생 시 에러 메시지를 반환한다

#### Technical Tasks
- [ ] LLM 인터페이스 설계 (추상화)
- [ ] Prompt 구성 엔진 구현
- [ ] Few-shot 선택 로직 구현 (random, similarity-based)
- [ ] LLM 호출 로직 구현 (OpenAI/Vertex AI)
- [ ] SQL validation 및 실행 엔진 구현
- [ ] Run 데이터 모델 설계 (실행 이력)
- [ ] Run API 엔드포인트 구현
- [ ] Run CLI 명령 구현
- [ ] Run 단위 테스트 작성

---

### 🎯 Story 3.3: Streaming 응답 지원

**Story ID:** BDA-011
**Priority:** Medium
**Story Points:** 5

#### User Story
```
As a 사용자
I want to LLM 응답을 실시간으로 받아볼 수 있기를 원한다
So that 긴 응답을 기다리지 않고 즉시 피드백을 받을 수 있다
```

#### Acceptance Criteria
- [ ] Streaming mode로 Experiment를 실행할 수 있다
- [ ] LLM 응답이 chunk 단위로 전달된다
- [ ] 클라이언트가 streaming 응답을 받을 수 있다
- [ ] Streaming 중 에러가 발생하면 중단되고 에러 메시지가 전달된다

#### Technical Tasks
- [ ] Streaming API 엔드포인트 구현 (SSE or WebSocket)
- [ ] LLM streaming 호출 로직 구현
- [ ] Streaming CLI 명령 구현
- [ ] Streaming 테스트 작성

---

### 🎯 Story 3.4: Experiment 결과 저장

**Story ID:** BDA-012
**Priority:** High
**Story Points:** 3

#### User Story
```
As a 개발자
I want to Experiment 실행 결과를 자동으로 저장할 수 있기를 원한다
So that 나중에 결과를 분석하고 비교할 수 있다
```

#### Acceptance Criteria
- [ ] 각 Run의 결과가 자동으로 저장된다
- [ ] Run 결과에는 다음 정보가 포함된다
  - 입력 질문
  - 생성된 SQL
  - 실행 결과 (성공/실패)
  - 실행 시간
  - Token 사용량
  - LLM 모델 정보
- [ ] Run 목록을 조회할 수 있다 (Experiment별, 시간순)
- [ ] Run 상세 정보를 조회할 수 있다

#### Technical Tasks
- [ ] Run 결과 저장 로직 구현
- [ ] Run 조회 API 엔드포인트 구현
- [ ] Run 통계 조회 기능 구현
- [ ] Run 조회 CLI 명령 구현

---

## 📊 Epic 4: Evaluation & Feedback 시스템

### Epic 정보
- **Epic ID:** BDA-EPIC-004
- **Priority:** High
- **Phase:** MVP (Phase 1)
- **Description:** Testset 기반 자동 평가 및 성능 분석

---

### 🎯 Story 4.1: Testset 기반 자동 평가

**Story ID:** BDA-013
**Priority:** High
**Story Points:** 8

#### User Story
```
As a 개발자
I want to Testset으로 Experiment를 자동 평가할 수 있기를 원한다
So that Assistant의 성능을 정량적으로 측정할 수 있다
```

#### Acceptance Criteria
- [ ] Testset을 선택하여 Experiment를 실행할 수 있다
- [ ] 각 Test Case에 대해 SQL을 생성하고 실행한다
- [ ] 생성된 SQL과 정답 SQL을 비교한다
- [ ] 실행 결과와 예상 결과를 비교한다
- [ ] 평가 결과를 저장한다 (pass/fail, error type)
- [ ] 평가 진행 상황을 모니터링할 수 있다
- [ ] 평가 완료 후 리포트를 생성한다

#### Technical Tasks
- [ ] Evaluation 데이터 모델 설계
- [ ] EvaluationResult 데이터 모델 설계
- [ ] SQL 비교 로직 구현 (exact match, semantic match)
- [ ] 결과 비교 로직 구현
- [ ] Evaluation 실행 엔진 구현
- [ ] Evaluation API 엔드포인트 구현
- [ ] Evaluation CLI 명령 구현
- [ ] Evaluation 단위 테스트 작성

---

### 🎯 Story 4.2: 성능 지표 계산

**Story ID:** BDA-014
**Priority:** High
**Story Points:** 5

#### User Story
```
As a 개발자
I want to Evaluation 결과에 대한 성능 지표를 확인할 수 있기를 원한다
So that 다양한 Experiment를 비교하고 최적의 설정을 찾을 수 있다
```

#### Acceptance Criteria
- [ ] Accuracy를 계산할 수 있다 (SQL 정확도, 실행 결과 정확도)
- [ ] Precision, Recall, F1 Score를 계산할 수 있다
- [ ] 평균 실행 시간을 계산할 수 있다
- [ ] Token 사용량 통계를 제공한다
- [ ] 에러율 및 에러 유형별 분포를 제공한다
- [ ] 지표를 시각화할 수 있다 (JSON 형식)

#### Technical Tasks
- [ ] Metrics 계산 로직 구현
- [ ] Metrics API 엔드포인트 구현
- [ ] Metrics CLI 명령 구현
- [ ] Metrics 단위 테스트 작성

---

### 🎯 Story 4.3: Error 분석 및 분류

**Story ID:** BDA-015
**Priority:** Medium
**Story Points:** 5

#### User Story
```
As a 개발자
I want to 평가 중 발생한 에러를 자동으로 분류하고 분석할 수 있기를 원한다
So that 어떤 부분을 개선해야 하는지 파악할 수 있다
```

#### Acceptance Criteria
- [ ] 에러를 자동으로 분류한다
  - Schema mismatch
  - Join error
  - Aggregation error
  - Syntax error
  - Execution error
- [ ] 에러별 예시를 제공한다
- [ ] 에러 발생 빈도를 계산한다
- [ ] 에러 분석 리포트를 생성한다

#### Technical Tasks
- [ ] Error classification 로직 구현
- [ ] Error analysis 리포트 생성 구현
- [ ] Error analysis API 엔드포인트 구현
- [ ] Error analysis CLI 명령 구현

---

### 🎯 Story 4.4: 개선안 자동 제안

**Story ID:** BDA-016
**Priority:** Low
**Story Points:** 8

#### User Story
```
As a 개발자
I want to 평가 결과를 기반으로 개선안을 자동으로 제안받을 수 있기를 원한다
So that 더 빠르게 Assistant를 개선할 수 있다
```

#### Acceptance Criteria
- [ ] Error 분석 결과를 기반으로 개선안을 제안한다
  - Few-shot 예제 추가 제안
  - Prompt 수정 제안
  - Metadata 보완 제안
- [ ] 제안된 개선안을 저장한다
- [ ] 제안된 개선안을 적용할 수 있다 (선택적)
- [ ] 개선안 적용 이력을 추적한다

#### Technical Tasks
- [ ] Suggestion 데이터 모델 설계
- [ ] Suggestion 생성 로직 구현
- [ ] Suggestion 적용 로직 구현
- [ ] Suggestion API 엔드포인트 구현
- [ ] Suggestion CLI 명령 구현

---

## 🛠️ Epic 5: CLI & SDK

### Epic 정보
- **Epic ID:** BDA-EPIC-005
- **Priority:** Highest
- **Phase:** MVP (Phase 1)
- **Description:** 개발자가 CLI 또는 SDK를 통해 BDA Studio의 모든 기능을 사용할 수 있도록 지원

---

### 🎯 Story 5.1: CLI 기본 구조 및 Project 관리 명령

**Story ID:** BDA-017
**Priority:** Highest
**Story Points:** 5

#### User Story
```
As a 개발자
I want to CLI를 통해 Lab과 Project를 관리할 수 있기를 원한다
So that 터미널에서 빠르게 작업할 수 있다
```

#### Acceptance Criteria
- [ ] `bda` 명령어를 실행할 수 있다
- [ ] `bda lab create <name>` 명령으로 Lab을 생성할 수 있다
- [ ] `bda lab list` 명령으로 Lab 목록을 조회할 수 있다
- [ ] `bda project create <lab_id> <name>` 명령으로 Project를 생성할 수 있다
- [ ] `bda project list <lab_id>` 명령으로 Project 목록을 조회할 수 있다
- [ ] `bda project show <project_id>` 명령으로 Project 상세 정보를 조회할 수 있다
- [ ] 명령 실행 결과를 보기 좋게 출력한다
- [ ] `--help` 옵션을 지원한다

#### Technical Tasks
- [ ] CLI 기본 구조 설계 (Click 사용)
- [ ] Lab 관리 명령 구현
- [ ] Project 관리 명령 구현
- [ ] Output formatter 구현
- [ ] CLI 테스트 작성

---

### 🎯 Story 5.2: Materials 업로드 명령

**Story ID:** BDA-018
**Priority:** High
**Story Points:** 5

#### User Story
```
As a 개발자
I want to CLI를 통해 Materials를 업로드할 수 있기를 원한다
So that 빠르게 데이터를 준비할 수 있다
```

#### Acceptance Criteria
- [ ] `bda dataset upload <project_id> <file_path>` 명령으로 Dataset을 업로드할 수 있다
- [ ] `bda fewshot upload <project_id> <file_path>` 명령으로 Few-shot을 업로드할 수 있다
- [ ] `bda testset upload <project_id> <file_path>` 명령으로 Testset을 업로드할 수 있다
- [ ] `bda metadata import <project_id> <file_path>` 명령으로 Metadata를 import할 수 있다
- [ ] 업로드 진행 상황을 표시한다
- [ ] 업로드 완료 후 요약 정보를 출력한다

#### Technical Tasks
- [ ] Dataset 업로드 명령 구현
- [ ] FewShot 업로드 명령 구현
- [ ] Testset 업로드 명령 구현
- [ ] Metadata import 명령 구현
- [ ] Progress bar 구현
- [ ] 명령 테스트 작성

---

### 🎯 Story 5.3: Experiment 실행 명령

**Story ID:** BDA-019
**Priority:** Highest
**Story Points:** 5

#### User Story
```
As a 개발자
I want to CLI를 통해 Experiment를 실행할 수 있기를 원한다
So that 터미널에서 즉시 테스트할 수 있다
```

#### Acceptance Criteria
- [ ] `bda experiment create <project_id> <name>` 명령으로 Experiment를 생성할 수 있다
- [ ] `bda experiment run <experiment_id> "<question>"` 명령으로 단일 질의를 실행할 수 있다
- [ ] `bda experiment list <project_id>` 명령으로 Experiment 목록을 조회할 수 있다
- [ ] `bda run list <experiment_id>` 명령으로 실행 이력을 조회할 수 있다
- [ ] `bda run show <run_id>` 명령으로 실행 상세 정보를 조회할 수 있다
- [ ] Streaming mode를 지원한다 (`--stream` 옵션)

#### Technical Tasks
- [ ] Experiment 관리 명령 구현
- [ ] Run 실행 명령 구현
- [ ] Run 조회 명령 구현
- [ ] Streaming 출력 처리 구현
- [ ] 명령 테스트 작성

---

### 🎯 Story 5.4: Evaluation 명령

**Story ID:** BDA-020
**Priority:** High
**Story Points:** 5

#### User Story
```
As a 개발자
I want to CLI를 통해 Evaluation을 실행하고 결과를 확인할 수 있기를 원한다
So that 빠르게 성능을 평가할 수 있다
```

#### Acceptance Criteria
- [ ] `bda eval run <experiment_id> <testset_id>` 명령으로 평가를 실행할 수 있다
- [ ] `bda eval list <experiment_id>` 명령으로 평가 목록을 조회할 수 있다
- [ ] `bda eval show <evaluation_id>` 명령으로 평가 결과를 조회할 수 있다
- [ ] `bda eval metrics <evaluation_id>` 명령으로 성능 지표를 조회할 수 있다
- [ ] 평가 진행 상황을 실시간으로 표시한다
- [ ] 평가 완료 후 요약 리포트를 출력한다

#### Technical Tasks
- [ ] Evaluation 실행 명령 구현
- [ ] Evaluation 조회 명령 구현
- [ ] Metrics 조회 명령 구현
- [ ] 평가 진행 상황 표시 구현
- [ ] 요약 리포트 포맷 구현
- [ ] 명령 테스트 작성

---

## 📈 MVP 우선순위

### Phase 1 - Core MVP (2025 Q4)
**Target:** 기본적인 Assistant 생성/실험/평가 워크플로우 완성

#### Must Have (P0)
- [x] Epic 1: Lab & Project 관리 시스템
  - Story 1.1, 1.2 (권한 제외)
- [x] Epic 2: Materials 관리 시스템
  - Story 2.1 (Dataset), 2.3 (Few-shot), 2.4 (Testset)
- [x] Epic 3: Experiment 실행 엔진
  - Story 3.1, 3.2, 3.4
- [x] Epic 4: Evaluation & Feedback 시스템
  - Story 4.1, 4.2
- [x] Epic 5: CLI & SDK
  - Story 5.1, 5.2, 5.3, 5.4

#### Should Have (P1)
- [ ] Story 1.3: Project 접근 권한 관리
- [ ] Story 2.2: Metadata 관리
- [ ] Story 3.3: Streaming 응답 지원
- [ ] Story 4.3: Error 분석 및 분류

#### Could Have (P2)
- [ ] Story 2.5: Knowledge Base 관리
- [ ] Story 4.4: 개선안 자동 제안

### Phase 2 - Advanced Features (2026 H1)
- Row-level Security
- LangGraph Remote Graph 연동
- Feedback Loop 자동화

### Phase 3 - Production Ready (2026 H2)
- Multi-Agent Orchestration
- GitHub/Slack 연동
- AI-driven Auto-Prompting

---

## 🏗️ Technical Architecture Overview

### Tech Stack
- **Backend:** Python 3.11+, FastAPI
- **Database:** PostgreSQL (Production) / SQLite (Development)
- **LLM:** OpenAI API / Google Vertex AI
- **CLI:** Click
- **Testing:** pytest
- **Containerization:** Docker

### Component Structure
```
bda-studio/
├── backend/           # FastAPI 서버
│   ├── api/          # REST API endpoints
│   ├── models/       # 데이터 모델
│   ├── services/     # 비즈니스 로직
│   └── core/         # LLM, DB 등 핵심 기능
├── cli/              # CLI 도구
├── sdk/              # Python SDK (향후)
├── tests/            # 테스트
└── docs/             # 문서
```

---

## 📝 Definition of Done

각 Story는 다음 조건을 모두 만족해야 완료로 간주됩니다:

- [ ] 모든 Acceptance Criteria가 충족됨
- [ ] 단위 테스트 작성 및 통과 (코드 커버리지 > 80%)
- [ ] API 문서 업데이트 (Swagger/OpenAPI)
- [ ] CLI 명령 문서 업데이트
- [ ] 코드 리뷰 완료
- [ ] 통합 테스트 통과
- [ ] 성능 테스트 통과 (해당하는 경우)

---

이 JIRA Epic/Story 템플릿을 기반으로 Jira에 Epic과 Story를 생성하고 Sprint Planning을 진행할 수 있습니다.

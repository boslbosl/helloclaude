# BDA Studio - Big Data Assistant Studio

**LLMOps Platform for Data Assistants**

BDA Studio는 LLM 기반 Data Assistant를 생성하고 개선하는 통합 플랫폼입니다.

## 🚀 Features

- **Lab & Project 관리**: Assistant 개발을 위한 조직화된 작업 공간
- **Materials 관리**: Dataset, Few-shot, Testset, Knowledge 관리
- **Experiment 실행**: LLM 기반 Text-to-SQL 생성 및 실행
- **Evaluation**: Testset 기반 자동 평가 및 성능 분석
- **CLI 도구**: 터미널에서 모든 기능 사용 가능

## 📋 Requirements

- Python 3.11+
- OpenAI API Key (for LLM provider)

## 🔧 Installation

### 1. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

### 2. CLI Setup

```bash
cd cli

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install CLI
pip install -e .
```

## 🏃 Running the Application

### Start Backend Server

```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

### Using the CLI

```bash
# Activate CLI virtual environment
cd cli
source venv/bin/activate

# Check if CLI is working
bda --help
```

## 📚 Quick Start Guide

### 1. Create a Lab

```bash
bda lab create "My Lab" --description "My first lab"
bda lab list
```

### 2. Create a Project

```bash
# Use the lab_id from previous step
bda project create <lab_id> "My Project" --description "Text-to-SQL project"
bda project list
```

### 3. Add Few-shot Examples

```bash
# Add few-shot examples for better LLM performance
bda fewshot create <project_id> \
  "How many users are there?" \
  "SELECT COUNT(*) FROM users"

bda fewshot create <project_id> \
  "Show me top 10 users by revenue" \
  "SELECT name, SUM(revenue) as total FROM users GROUP BY name ORDER BY total DESC LIMIT 10"
```

### 4. Create a Testset

```bash
# Create a testset for evaluation
bda testset create <project_id> "Basic Testset" --description "Basic test cases"

# Testcases can be added via API or by uploading JSON
```

### 5. Create an Experiment

```bash
bda experiment create <project_id> "GPT-4 Experiment" --description "Using GPT-4 with 3 few-shots"
bda experiment list --project-id <project_id>
```

### 6. Run Experiment

```bash
# Run a single query
bda experiment run <experiment_id> "What is the total revenue?"

# The output will show:
# - Generated SQL
# - Execution time
# - Token count
```

### 7. Run Evaluation

```bash
# Evaluate experiment against testset
bda evaluation run <experiment_id> <testset_id>

# View results
bda evaluation show <evaluation_id>
```

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         User Interface                           │
│                     CLI Tool (Click)                             │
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
│  │ Lab/Proj │ Materials│Experiment│Evaluation│  LLM     │      │
│  │ Manager  │ Manager  │  Engine  │  Engine  │ Provider │      │
│  └──────────┴──────────┴──────────┴──────────┴──────────┘      │
├─────────────────────────────────────────────────────────────────┤
│                      Data Access Layer                           │
│                     (SQLAlchemy)                                 │
└─────────────────────────────────────────────────────────────────┘
                         │
                         ▼
                  ┌──────────────┐
                  │   SQLite     │
                  │  (Dev Mode)  │
                  └──────────────┘
```

## 📂 Project Structure

```
bda-studio/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/v1/         # API endpoints
│   │   ├── core/           # Core functionality (config, db)
│   │   ├── models/         # SQLAlchemy models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── services/       # Business logic
│   │   └── main.py         # FastAPI app entry point
│   └── requirements.txt
├── cli/                     # CLI tool
│   ├── bda_cli/
│   │   ├── commands/       # CLI commands
│   │   ├── client.py       # API client
│   │   └── main.py         # CLI entry point
│   └── requirements.txt
├── docs/                    # Documentation
│   ├── PRD.md
│   ├── JIRA_EPICS_AND_STORIES.md
│   ├── ARCHITECTURE.md
│   └── DATABASE_SCHEMA.md
└── README.md
```

## 🔑 API Endpoints

### Labs
- `POST /api/v1/labs/` - Create lab
- `GET /api/v1/labs/` - List labs
- `GET /api/v1/labs/{lab_id}` - Get lab

### Projects
- `POST /api/v1/projects/` - Create project
- `GET /api/v1/projects/` - List projects
- `GET /api/v1/projects/{project_id}` - Get project

### FewShots
- `POST /api/v1/fewshots/` - Create few-shot
- `GET /api/v1/fewshots/` - List few-shots

### Testsets
- `POST /api/v1/testsets/` - Create testset
- `GET /api/v1/testsets/` - List testsets
- `POST /api/v1/testsets/{testset_id}/testcases` - Add test case

### Experiments
- `POST /api/v1/experiments/` - Create experiment
- `GET /api/v1/experiments/` - List experiments

### Runs
- `POST /api/v1/runs/{experiment_id}/run` - Run experiment
- `GET /api/v1/runs/{experiment_id}/runs` - List runs

### Evaluations
- `POST /api/v1/evaluations/` - Create evaluation
- `GET /api/v1/evaluations/` - List evaluations
- `GET /api/v1/evaluations/{evaluation_id}/results` - Get results

## 🧪 Example Workflow

```bash
# 1. Setup
bda lab create "Sales Analytics Lab"
bda project create <lab_id> "Sales Q4 2024"

# 2. Add training materials
bda fewshot create <project_id> \
  "Show total sales" \
  "SELECT SUM(amount) FROM sales"

# 3. Create experiment
bda experiment create <project_id> "GPT-4 Baseline"

# 4. Test a query
bda experiment run <experiment_id> "What are the top 5 products?"

# 5. Create testset and evaluate
bda testset create <project_id> "Sales Testset"
bda evaluation run <experiment_id> <testset_id>
```

## 🛠️ Development

### Running Tests

```bash
cd backend
pytest
```

### Code Style

```bash
# Format code
black app/

# Lint
flake8 app/
```

## 📝 Configuration

### Environment Variables

Create a `.env` file in the `backend` directory:

```bash
# Application
APP_NAME=BDA Studio
DEBUG=True

# Database
DATABASE_URL=sqlite:///./bda_studio.db

# LLM Provider
LLM_PROVIDER=openai
OPENAI_API_KEY=your_api_key_here

# Storage
UPLOAD_DIR=./uploads
```

## 🚧 Roadmap

### Phase 1 (MVP) ✅
- [x] Lab & Project management
- [x] Materials management (FewShot, Testset)
- [x] Experiment execution engine
- [x] Evaluation system
- [x] CLI tool

### Phase 2 (Future)
- [ ] Dataset upload and management
- [ ] Knowledge base integration
- [ ] Advanced few-shot selection strategies
- [ ] Error analysis and suggestions
- [ ] Web UI
- [ ] Multi-user support with authentication
- [ ] PostgreSQL support
- [ ] LangGraph integration

## 📖 Documentation

- [PRD](docs/PRD.md) - Product Requirements Document
- [JIRA Stories](docs/JIRA_EPICS_AND_STORIES.md) - Detailed user stories
- [Architecture](docs/ARCHITECTURE.md) - System architecture
- [Database Schema](docs/DATABASE_SCHEMA.md) - Database design

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License

## 👥 Authors

GenAI Lab, Big Data Center

## 🙏 Acknowledgments

- FastAPI for the excellent web framework
- LangChain for LLM integration patterns
- Click for the CLI framework

---

For more information, please refer to the documentation in the `docs/` directory.

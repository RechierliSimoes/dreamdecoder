# 📁 Estrutura Completa do Projeto DreamDecoder

## Visão Geral da Estrutura

```
dreamdecoder/
├── 📄 README.md
├── 📄 CONTRIBUTING.md
├── 📄 SETUP.md
├── 📄 POETRY_SETUP.md
├── 📄 ARCHITECTURE.md
├── 📄 PROJECT_STRUCTURE.md
├── 📄 GIT_INIT_GUIDE.md
├── 📄 LICENSE
├── 📄 .gitignore
├── 📄 docker-compose.yml
├── 📄 Makefile
│
├── 🐍 backend/                    # Backend Python/FastAPI
│   ├── 📄 pyproject.toml         # Poetry config
│   ├── 📄 poetry.lock            # Lock file
│   ├── 📄 .env.example
│   ├── 📄 README.md
│   │
│   ├── 📂 backend/
│   │   ├── __init__.py
│   │   ├── main.py               # FastAPI app
│   │   │
│   │   ├── 📂 api/
│   │   │   ├── __init__.py
│   │   │   ├── dependencies.py   # Injeção de dependências
│   │   │   ├── middleware.py     # Middlewares customizados
│   │   │   │
│   │   │   └── 📂 routes/
│   │   │       ├── __init__.py
│   │   │       ├── auth.py       # Autenticação
│   │   │       ├── dreams.py     # CRUD de sonhos
│   │   │       ├── eeg.py        # Endpoints EEG
│   │   │       ├── ai.py         # IA e análise
│   │   │       └── websocket.py  # WebSocket
│   │   │
│   │   ├── 📂 models/
│   │   │   ├── __init__.py
│   │   │   ├── database.py       # Models SQLAlchemy
│   │   │   ├── schemas.py        # Pydantic schemas
│   │   │   └── enums.py          # Enums
│   │   │
│   │   ├── 📂 services/
│   │   │   ├── __init__.py
│   │   │   ├── eeg_service.py    # Processamento EEG
│   │   │   ├── ai_service.py     # Integração IA
│   │   │   ├── audio_service.py  # Áudio/STT
│   │   │   ├── dream_service.py  # Lógica de sonhos
│   │   │   └── ml_service.py     # Machine Learning
│   │   │
│   │   ├── 📂 core/
│   │   │   ├── __init__.py
│   │   │   ├── config.py         # Configurações
│   │   │   ├── security.py       # JWT, hashing
│   │   │   └── logging.py        # Logger setup
│   │   │
│   │   └── 📂 utils/
│   │       ├── __init__.py
│   │       ├── signal_processing.py
│   │       ├── feature_extraction.py
│   │       └── validators.py
│   │
│   ├── 📂 migrations/            # Alembic migrations
│   │   ├── env.py
│   │   └── versions/
│   │
│   ├── 📂 tests/
│   │   ├── __init__.py
│   │   ├── conftest.py
│   │   ├── 📂 unit/
│   │   ├── 📂 integration/
│   │   └── 📂 e2e/
│   │
│   └── 📂 scripts/
│       ├── init_db.py
│       └── seed_data.py
│
├── ⚛️ frontend/                   # Frontend React/TypeScript
│   ├── 📄 package.json
│   ├── 📄 tsconfig.json
│   ├── 📄 vite.config.ts
│   ├── 📄 tailwind.config.js
│   ├── 📄 postcss.config.js
│   ├── 📄 .env.example
│   ├── 📄 README.md
│   │
│   ├── 📂 public/
│   │   ├── favicon.ico
│   │   └── assets/
│   │
│   ├── 📂 src/
│   │   ├── main.tsx
│   │   ├── App.tsx
│   │   ├── index.css
│   │   │
│   │   ├── 📂 components/
│   │   │   ├── 📂 ui/            # Componentes base
│   │   │   │   ├── Button.tsx
│   │   │   │   ├── Card.tsx
│   │   │   │   ├── Input.tsx
│   │   │   │   └── Modal.tsx
│   │   │   │
│   │   │   ├── 📂 charts/        # Visualizações
│   │   │   │   ├── EEGChart.tsx
│   │   │   │   ├── SleepPhaseChart.tsx
│   │   │   │   └── DreamStats.tsx
│   │   │   │
│   │   │   ├── 📂 forms/         # Formulários
│   │   │   │   ├── DreamForm.tsx
│   │   │   │   └── LoginForm.tsx
│   │   │   │
│   │   │   └── 📂 layout/        # Layout
│   │   │       ├── Header.tsx
│   │   │       ├── Sidebar.tsx
│   │   │       └── Footer.tsx
│   │   │
│   │   ├── 📂 pages/
│   │   │   ├── Dashboard.tsx
│   │   │   ├── Monitor.tsx
│   │   │   ├── Dreams.tsx
│   │   │   ├── DreamDetail.tsx
│   │   │   ├── Analysis.tsx
│   │   │   └── Settings.tsx
│   │   │
│   │   ├── 📂 services/
│   │   │   ├── api.ts            # HTTP client
│   │   │   ├── websocket.ts      # WebSocket
│   │   │   └── storage.ts        # LocalStorage
│   │   │
│   │   ├── 📂 stores/            # Zustand stores
│   │   │   ├── authStore.ts
│   │   │   ├── dreamStore.ts
│   │   │   └── eegStore.ts
│   │   │
│   │   ├── 📂 hooks/             # Custom hooks
│   │   │   ├── useEEG.ts
│   │   │   ├── useAudio.ts
│   │   │   └── useWebSocket.ts
│   │   │
│   │   ├── 📂 utils/
│   │   │   ├── signal-processing.ts
│   │   │   ├── visualization.ts
│   │   │   └── formatters.ts
│   │   │
│   │   └── 📂 types/
│   │       ├── api.ts
│   │       ├── eeg.ts
│   │       └── dream.ts
│   │
│   └── 📂 tests/
│       ├── setup.ts
│       └── __tests__/
│
├── 🔌 hardware/                   # Hardware Integration
│   ├── 📄 README.md
│   │
│   ├── 📂 drivers/
│   │   ├── openbci_driver.py
│   │   ├── muse_driver.py
│   │   └── base_driver.py
│   │
│   ├── 📂 processing/
│   │   ├── filter.py
│   │   ├── artifact_detection.py
│   │   └── sleep_detection.py
│   │
│   ├── 📂 calibration/
│   │   ├── calibrate.py
│   │   └── baseline.py
│   │
│   └── 📂 tests/
│       ├── test_openbci.py
│       └── test_muse.py
│
├── 🤖 ml/                         # Machine Learning
│   ├── 📄 README.md
│   │
│   ├── 📂 datasets/
│   │   ├── .gitkeep
│   │   └── README.md
│   │
│   ├── 📂 models/                # Modelos treinados
│   │   ├── .gitkeep
│   │   └── README.md
│   │
│   ├── 📂 training/
│   │   ├── train_classifier.py
│   │   ├── train_embeddings.py
│   │   └── evaluate.py
│   │
│   ├── 📂 inference/
│   │   ├── predict.py
│   │   └── embeddings.py
│   │
│   └── 📂 notebooks/             # Jupyter notebooks
│       ├── exploration.ipynb
│       └── experiments.ipynb
│
├── 📚 docs/                       # Documentação
│   ├── 📄 README.md
│   │
│   ├── 📂 api/
│   │   ├── openapi.yaml
│   │   └── endpoints.md
│   │
│   ├── 📂 hardware/
│   │   ├── openbci-setup.md
│   │   └── muse-setup.md
│   │
│   ├── 📂 research/
│   │   ├── papers.md
│   │   └── references.bib
│   │
│   └── 📂 guides/
│       ├── development.md
│       └── deployment.md
│
├── 🧪 tests/                      # Testes E2E
│   ├── 📄 pytest.ini
│   └── 📂 e2e/
│
├── 🛠️ scripts/                    # Scripts utilitários
│   ├── setup.sh
│   ├── start.sh
│   ├── test.sh
│   ├── deploy.sh
│   └── backup.sh
│
└── 🐙 .github/                    # GitHub Actions
    ├── 📂 workflows/
    │   ├── ci.yml
    │   ├── deploy.yml
    │   └── tests.yml
    │
    ├── ISSUE_TEMPLATE/
    └── PULL_REQUEST_TEMPLATE.md
```

## Arquivos Principais

### 🐍 Backend

| Arquivo | Descrição |
|---------|-----------|
| `main.py` | Ponto de entrada FastAPI |
| `config.py` | Configurações da aplicação |
| `database.py` | Modelos do banco de dados |
| `schemas.py` | Schemas Pydantic para validação |
| `*_service.py` | Lógica de negócio |
| `*_router.py` | Endpoints da API |

### ⚛️ Frontend

| Arquivo | Descrição |
|---------|-----------|
| `main.tsx` | Ponto de entrada React |
| `App.tsx` | Componente principal |
| `vite.config.ts` | Configuração Vite |
| `api.ts` | Cliente HTTP |
| `*Store.ts` | Estado global Zustand |
| `use*.ts` | Custom hooks |

### 🔌 Hardware

| Arquivo | Descrição |
|---------|-----------|
| `*_driver.py` | Drivers de dispositivos EEG |
| `filter.py` | Filtros de sinal |
| `sleep_detection.py` | Detecção de fases do sono |

### 🤖 ML

| Arquivo | Descrição |
|---------|-----------|
| `train_*.py` | Scripts de treinamento |
| `predict.py` | Inferência |
| `*.ipynb` | Notebooks de exploração |

## Convenções de Nomenclatura

### Python
- **Arquivos**: `snake_case.py`
- **Classes**: `PascalCase`
- **Funções**: `snake_case()`
- **Constantes**: `UPPER_CASE`
- **Privado**: `_leading_underscore`

### TypeScript/React
- **Arquivos**: `PascalCase.tsx` (componentes), `camelCase.ts` (utils)
- **Componentes**: `PascalCase`
- **Funções**: `camelCase()`
- **Constantes**: `UPPER_CASE`
- **Tipos**: `PascalCase`
- **Interfaces**: `PascalCase` ou `IPascalCase`

## Padrões de Diretórios

### `__init__.py`
Todos os diretórios Python devem ter `__init__.py`

### `.gitkeep`
Para manter diretórios vazios no Git

### `README.md`
Cada módulo principal deve ter seu README

## Scripts de Criação Rápida

Veja `scripts/create_structure.sh` para criar toda a estrutura automaticamente.

## Dependências por Módulo

### Backend Core
- FastAPI, Uvicorn, Pydantic
- SQLAlchemy, Alembic
- Python-Jose, Passlib

### EEG Processing
- Brainflow, MNE-Python
- NumPy, SciPy, PyWavelets

### AI Integration
- Anthropic, OpenAI
- Transformers, Torch

### Frontend Core
- React, React Router
- Axios, Zustand
- Lucide React, Recharts

## Tamanho Estimado

```
Total: ~2.5GB
├── node_modules/: ~500MB
├── venv/ ou .venv/: ~1.5GB
├── models/: ~500MB
└── src/ e docs/: ~50MB
```

## Próximos Passos

1. Execute `scripts/setup.sh` para criar toda a estrutura
2. Siga `SETUP.md` para instalar dependências
3. Consulte `ARCHITECTURE.md` para entender o fluxo

---
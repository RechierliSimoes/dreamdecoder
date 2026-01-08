# 🏗️ Arquitetura do DreamDecoder

## Visão Geral

O DreamDecoder é construído com uma arquitetura modular de microsserviços que separa responsabilidades e permite escalabilidade.

```
┌─────────────────────────────────────────────────────────────┐
│                        FRONTEND                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │   UI     │  │  Charts  │  │  Audio   │  │  WebGL   │   │
│  │Components│  │ & Graphs │  │Recording │  │3D Visual │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
│         │            │            │            │            │
│         └────────────┴────────────┴────────────┘            │
│                      │                                       │
│                  API Client                                  │
└──────────────────────┼──────────────────────────────────────┘
                       │
                  WebSocket + REST
                       │
┌──────────────────────┼──────────────────────────────────────┐
│                  API GATEWAY                                 │
│              (FastAPI + Auth)                                │
└──────────────────────┼──────────────────────────────────────┘
                       │
        ┌──────────────┼──────────────┐
        │              │               │
┌───────▼───────┐ ┌───▼──────┐ ┌─────▼──────┐
│  EEG SERVICE  │ │AI SERVICE│ │DATA SERVICE│
│               │ │          │ │            │
│ • Brainflow   │ │• Claude  │ │• SQLAlchemy│
│ • MNE-Python  │ │• OpenAI  │ │• Redis     │
│ • Filtering   │ │• Whisper │ │• Storage   │
└───────┬───────┘ └───┬──────┘ └─────┬──────┘
        │             │               │
        └─────────────┼───────────────┘
                      │
              ┌───────▼────────┐
              │   ML PIPELINE   │
              │                 │
              │ • Training      │
              │ • Inference     │
              │ • Models        │
              └─────────────────┘
```

## Componentes Principais

### 1. Frontend (React + TypeScript)

#### Estrutura de Pastas
```
frontend/
├── src/
│   ├── components/          # Componentes reutilizáveis
│   │   ├── ui/             # Componentes base (Button, Card)
│   │   ├── charts/         # Visualizações de dados
│   │   ├── forms/          # Formulários
│   │   └── layout/         # Layout (Header, Sidebar)
│   │
│   ├── pages/              # Páginas da aplicação
│   │   ├── Dashboard/      # Dashboard principal
│   │   ├── Monitor/        # Monitoramento em tempo real
│   │   ├── Dreams/         # Histórico de sonhos
│   │   └── Settings/       # Configurações
│   │
│   ├── services/           # Serviços e APIs
│   │   ├── api.ts         # Cliente HTTP
│   │   ├── websocket.ts   # Cliente WebSocket
│   │   └── storage.ts     # LocalStorage/IndexedDB
│   │
│   ├── stores/            # Estado global (Zustand)
│   │   ├── authStore.ts
│   │   ├── dreamStore.ts
│   │   └── eegStore.ts
│   │
│   ├── hooks/             # Custom hooks
│   │   ├── useEEG.ts
│   │   ├── useAudio.ts
│   │   └── useWebSocket.ts
│   │
│   ├── utils/             # Utilitários
│   │   ├── signal-processing.ts
│   │   ├── visualization.ts
│   │   └── formatters.ts
│   │
│   └── types/             # TypeScript types
│       ├── api.ts
│       ├── eeg.ts
│       └── dream.ts
```

#### Fluxo de Dados
```typescript
// Store (Zustand) → Components → UI
const useDreamStore = create((set) => ({
  dreams: [],
  addDream: (dream) => set((state) => ({
    dreams: [...state.dreams, dream]
  })),
  fetchDreams: async () => {
    const data = await api.getDreams();
    set({ dreams: data });
  }
}));
```

### 2. Backend (FastAPI + Python)

#### Estrutura de Pastas
```
backend/
├── api/
│   ├── routes/
│   │   ├── auth.py           # Autenticação
│   │   ├── dreams.py         # CRUD de sonhos
│   │   ├── eeg.py            # Endpoints EEG
│   │   ├── ai.py             # IA e análise
│   │   └── websocket.py      # WebSocket
│   │
│   ├── dependencies.py       # Injeção de dependências
│   └── middleware.py         # CORS, Auth, Logging
│
├── models/
│   ├── database.py          # Modelos SQLAlchemy
│   ├── schemas.py           # Pydantic schemas
│   └── enums.py             # Enums
│
├── services/
│   ├── eeg_service.py       # Processamento EEG
│   ├── ai_service.py        # Integração IA
│   ├── audio_service.py     # Processamento de áudio
│   └── ml_service.py        # Machine Learning
│
├── core/
│   ├── config.py            # Configurações
│   ├── security.py          # JWT, hashing
│   └── logging.py           # Logger
│
└── utils/
    ├── signal_processing.py
    ├── feature_extraction.py
    └── validators.py
```

#### Exemplo de Endpoint
```python
from fastapi import APIRouter, Depends, WebSocket
from services.eeg_service import EEGService

router = APIRouter()

@router.websocket("/ws/eeg")
async def eeg_stream(websocket: WebSocket):
    await websocket.accept()
    eeg_service = EEGService()
    
    async for data in eeg_service.stream():
        await websocket.send_json({
            "timestamp": data.timestamp,
            "channels": data.channels,
            "phase": data.sleep_phase
        })
```

### 3. Hardware Integration

#### Brainflow Architecture
```python
from brainflow import BoardShim, BrainFlowInputParams

class EEGDevice:
    def __init__(self, board_id: int):
        self.params = BrainFlowInputParams()
        self.board = BoardShim(board_id, self.params)
        
    async def start_stream(self):
        self.board.prepare_session()
        self.board.start_stream()
        
    async def get_data(self) -> np.ndarray:
        return self.board.get_board_data()
        
    def process_data(self, data: np.ndarray) -> dict:
        # Filtragem, FFT, detecção de artefatos
        filtered = self.apply_filters(data)
        features = self.extract_features(filtered)
        return features
```

### 4. AI Integration

#### Claude API Service
```python
import anthropic

class ClaudeService:
    def __init__(self, api_key: str):
        self.client = anthropic.Anthropic(api_key=api_key)
        
    async def analyze_dream(self, text: str) -> dict:
        message = self.client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1000,
            messages=[{
                "role": "user",
                "content": f"Analise este sonho: {text}"
            }]
        )
        return self.parse_analysis(message.content)
```

#### OpenAI DALL-E Service
```python
import openai

class ImageGenerationService:
    async def generate_from_dream(self, description: str):
        response = await openai.Image.acreate(
            prompt=f"Dream visualization: {description}",
            n=1,
            size="1024x1024"
        )
        return response['data'][0]['url']
```

### 5. Machine Learning Pipeline

#### Training Pipeline
```python
class DreamClassifier:
    def __init__(self):
        self.model = self.build_model()
        
    def build_model(self):
        # CNN para classificação de padrões EEG
        model = Sequential([
            Conv1D(64, 3, activation='relu'),
            MaxPooling1D(2),
            LSTM(128, return_sequences=True),
            Dropout(0.3),
            Dense(num_classes, activation='softmax')
        ])
        return model
        
    def train(self, X_train, y_train):
        self.model.fit(
            X_train, y_train,
            epochs=100,
            validation_split=0.2,
            callbacks=[early_stopping, checkpoint]
        )
```

## Fluxo de Dados Completo

### 1. Captura de EEG
```
Hardware → Brainflow → Filtering → Feature Extraction → Storage
    ↓
WebSocket → Frontend (Real-time visualization)
```

### 2. Registro de Sonho
```
Usuário → Audio Recording → Whisper (STT) → Text
    ↓
Claude API (Analysis) → Categorization → Storage
    ↓
DALL-E (Image Generation) → Visualization
```

### 3. Machine Learning
```
Historical Data → Feature Engineering → Model Training
    ↓
New EEG Data → Model Inference → Prediction → UI
```

## Segurança

### Autenticação
```python
# JWT Tokens
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm="HS256")
```

### Criptografia de Dados
```python
from cryptography.fernet import Fernet

class DataEncryption:
    def encrypt_eeg_data(self, data: bytes) -> bytes:
        f = Fernet(self.key)
        return f.encrypt(data)
```

## Escalabilidade

### Horizontal Scaling
- Frontend: CDN + múltiplos servidores
- Backend: Load balancer + múltiplas instâncias
- Database: Read replicas + sharding

### Caching Strategy
```python
# Redis para cache
@cache(expire=3600)
async def get_dream_analysis(dream_id: str):
    return await db.dreams.find_one({"id": dream_id})
```

### Task Queue (Celery)
```python
@celery_app.task
def process_dream_analysis(dream_id: str):
    # Long-running task
    dream = get_dream(dream_id)
    analysis = claude_service.analyze(dream.text)
    image = dalle_service.generate(analysis)
    save_results(dream_id, analysis, image)
```

## Monitoring & Logging

### Structured Logging
```python
from loguru import logger

logger.add(
    "logs/app.log",
    rotation="500 MB",
    format="{time} {level} {message}",
    level="INFO"
)
```

### Metrics
- Prometheus para métricas
- Grafana para dashboards
- Sentry para error tracking

## Performance

### Frontend Optimization
- Code splitting
- Lazy loading
- Service Workers
- WebAssembly para processamento pesado

### Backend Optimization
- Async/await everywhere
- Connection pooling
- Query optimization
- Caching agressivo

## Deployment

### Docker Compose
```yaml
version: '3.8'
services:
  frontend:
    build: ./frontend
    ports: ["3000:3000"]
    
  backend:
    build: ./backend
    ports: ["8000:8000"]
    depends_on: [db, redis]
    
  db:
    image: postgres:15
    
  redis:
    image: redis:7
```

### CI/CD Pipeline
```yaml
# GitHub Actions
- Test (pytest, vitest)
- Lint (flake8, eslint)
- Build (Docker images)
- Deploy (to staging/production)
```

## Próximas Melhorias

- [ ] GraphQL API
- [ ] Kubernetes deployment
- [ ] Real-time collaboration
- [ ] Mobile apps (React Native)
- [ ] Edge computing para EEG
- [ ] Federated learning
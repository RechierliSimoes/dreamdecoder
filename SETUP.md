# 🚀 Guia de Setup do DreamDecoder

Este guia irá te ajudar a configurar o ambiente completo do projeto usando Poetry e npm.

## 📋 Pré-requisitos

### Software Necessário

1. **Python 3.9 ou superior**
```bash
# Verificar versão
python --version  # ou python3 --version

# Instalar (Ubuntu/Debian)
sudo apt update
sudo apt install python3.9 python3-pip

# Instalar (macOS com Homebrew)
brew install python@3.9

# Windows: baixar de python.org
```

2. **Poetry** (gerenciador de dependências Python)
```bash
# Linux / macOS / WSL
curl -sSL https://install.python-poetry.org | python3 -

# Windows (PowerShell como Admin)
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -

# Adicione ao PATH e verifique
poetry --version

# Configure Poetry
poetry config virtualenvs.in-project true
```

3. **Node.js 18 ou superior**
```bash
# Verificar versão
node --version

# Instalar (Ubuntu/Debian)
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# Instalar (macOS com Homebrew)
brew install node@18

# Windows: baixar de nodejs.org
```

4. **Git**
```bash
# Verificar versão
git --version

# Instalar (Ubuntu/Debian)
sudo apt install git

# Instalar (macOS)
brew install git

# Windows: baixar de git-scm.com
```

## 📦 Instalação Passo a Passo

### 1. Clone o Repositório

```bash
# Via HTTPS
git clone https://github.com/seu-usuario/dreamdecoder.git

# Ou via SSH (recomendado)
git clone git@github.com:seu-usuario/dreamdecoder.git

# Entre no diretório
cd dreamdecoder
```

### 2. Configure o Backend (Poetry)

```bash
# Entre na pasta do backend
cd backend

# Instale todas as dependências (produção + desenvolvimento)
poetry install

# Ou apenas produção (para servidor)
poetry install --only main

# Ative o ambiente virtual
poetry shell

# Volte para raiz
cd ..
```

### 3. Configure o Frontend (npm)

```bash
# Entre na pasta do frontend
cd frontend

# Instale dependências
npm install

# Volte para raiz
cd ..
```

### 4. Configure Variáveis de Ambiente

```bash
# Backend
cp backend/.env.example backend/.env

# Edite backend/.env e adicione suas chaves de API
nano backend/.env  # ou use seu editor preferido
```

Exemplo de `.env`:
```env
# API Keys
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...

# Database
DATABASE_URL=sqlite:///./dreamdecoder.db

# Server
HOST=0.0.0.0
PORT=8000

# CORS
CORS_ORIGINS=http://localhost:3000,http://localhost:5173

# Security
SECRET_KEY=sua-chave-secreta-aqui
```

```bash
# Frontend
cp frontend/.env.example frontend/.env

# Edite frontend/.env
nano frontend/.env
```

Exemplo de `.env` frontend:
```env
VITE_API_URL=http://localhost:8000
VITE_WS_URL=ws://localhost:8000/ws
```

### 5. Inicialize o Banco de Dados

```bash
cd backend
poetry shell

# Execute migrations
poetry run alembic upgrade head

# Ou crie o banco diretamente
poetry run init-db
```

## 🏃 Executando o Projeto

### Método 1: Terminais Separados (Recomendado)

**Terminal 1 - Backend:**
```bash
cd backend
poetry shell
poetry run python main.py

# Ou diretamente sem shell
poetry run uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

Acesse: `http://localhost:5173`

### Método 2: Script de Inicialização

```bash
# Linux/macOS
chmod +x start.sh
./start.sh

# Windows
start.bat
```

## 🔧 Comandos Úteis do Poetry

```bash
cd backend

# Adicionar nova dependência
poetry add nome-biblioteca
poetry add --group dev pytest  # dependência de dev

# Atualizar dependências
poetry update

# Ver dependências instaladas
poetry show
poetry show --tree  # árvore de dependências

# Executar comandos sem ativar shell
poetry run python script.py
poetry run pytest
poetry run black .

# Informações do ambiente
poetry env info
poetry env list
```

## 🔧 Configuração de Hardware (Opcional)

### OpenBCI

1. **Instale drivers:**
```bash
cd backend
poetry add pyserial brainflow
```

2. **Configure permissões (Linux):**
```bash
sudo usermod -a -G dialout $USER
# Faça logout e login novamente
```

3. **Teste conexão:**
```bash
cd hardware
poetry run python test_openbci.py
```

### Muse

1. **Instale Bluemuse (Windows):**
- Baixe de: https://github.com/kowalej/BlueMuse

2. **Instale muselsl (Linux/macOS):**
```bash
poetry add muselsl
poetry run muselsl list  # Lista dispositivos
```

3. **Teste conexão:**
```bash
cd hardware
poetry run python test_muse.py
```

## 🧪 Verificando a Instalação

```bash
# Backend - testes
cd backend
poetry run pytest
poetry run pytest --cov  # com coverage

# Backend - linting
poetry run black --check .
poetry run flake8 .
poetry run mypy .

# Frontend - testes
cd frontend
npm test
npm run test:coverage

# Frontend - linting
npm run lint
```

## 🐛 Problemas Comuns

### Poetry não encontrado após instalação
```bash
# Adicione ao PATH
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### Erro: "Poetry could not find a pyproject.toml"
```bash
# Certifique-se de estar na pasta backend/
cd backend
poetry install
```

### Erro: "Port already in use"
```bash
# Mude a porta no .env ou mate o processo
# Linux/macOS:
lsof -ti:8000 | xargs kill -9

# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

### Erro: "ENOENT: no such file" (Frontend)
```bash
# Instale dependências novamente
rm -rf node_modules package-lock.json
npm install
```

### Problemas com USB/Serial (EEG)
```bash
# Linux - adicione permissões
sudo chmod 666 /dev/ttyUSB0

# Windows - instale drivers CH340/FTDI
```

### Poetry install lento
```bash
# Ative instalação paralela
poetry config installer.parallel true
```

## 🐳 Docker (Opcional)

```bash
# Build
docker-compose build

# Run
docker-compose up

# Stop
docker-compose down
```

## 🔒 Segurança

**NUNCA commite:**
- Arquivos `.env`
- Chaves de API
- Dados pessoais de EEG
- Credenciais
- `poetry.lock` está no git, `.env` NÃO!

Use o `.gitignore` fornecido!

## 📚 Próximos Passos

1. Leia o [README.md](README.md) para visão geral
2. Veja [POETRY_SETUP.md](POETRY_SETUP.md) para detalhes do Poetry
3. Veja [CONTRIBUTING.md](CONTRIBUTING.md) para contribuir
4. Explore a [documentação da API](docs/api/README.md)
5. Execute os exemplos em `examples/`

## 💬 Ajuda

- Issues: https://github.com/seu-usuario/dreamdecoder/issues
- Discussões: https://github.com/seu-usuario/dreamdecoder/discussions
- Email: seu-email@exemplo.com

---

Instalação completa! 🎉 Agora você está pronto para começar a desenvolver.

**Comandos mais usados:**
```bash
# Backend
cd backend
poetry install        # instalar deps
poetry shell          # ativar ambiente
poetry run python main.py  # executar
poetry add biblioteca  # adicionar dep

# Frontend
cd frontend
npm install           # instalar deps
npm run dev          # executar dev server
npm test             # testes
```
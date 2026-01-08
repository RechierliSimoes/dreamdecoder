# 🚀 Guia de Setup do DreamDecoder

Este guia irá te ajudar a configurar o ambiente completo do projeto.

## 📋 Pré-requisitos

### Software Necessário

1. **Python 3.9 ou superior**
```bash
# Verificar versão
python --version  # ou python3 --version

# Instalar (Ubuntu/Debian)
sudo apt update
sudo apt install python3.9 python3.9-venv python3-pip

# Instalar (macOS com Homebrew)
brew install python@3.9

# Windows: baixar de python.org
```

2. **Node.js 18 ou superior**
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

3. **Git**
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

### 2. Configure o Backend

```bash
# Entre na pasta do backend
cd backend

# Crie ambiente virtual
python -m venv venv

# Ative o ambiente virtual
# Linux/macOS:
source venv/bin/activate

# Windows:
venv\Scripts\activate

# Atualize pip
pip install --upgrade pip

# Instale dependências
pip install -r requirements.txt

# Volte para raiz
cd ..
```

### 3. Configure o Frontend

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
source venv/bin/activate  # Windows: venv\Scripts\activate

# Execute migrations
python -m alembic upgrade head

# Ou crie o banco diretamente
python init_db.py
```

## 🏃 Executando o Projeto

### Método 1: Terminais Separados

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
python main.py
# ou
uvicorn main:app --reload --host 0.0.0.0 --port 8000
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

## 🔧 Configuração de Hardware (Opcional)

### OpenBCI

1. **Instale drivers:**
```bash
pip install pyserial brainflow
```

2. **Configure permissões (Linux):**
```bash
sudo usermod -a -G dialout $USER
# Faça logout e login novamente
```

3. **Teste conexão:**
```bash
cd hardware
python test_openbci.py
```

### Muse

1. **Instale Bluemuse (Windows):**
- Baixe de: https://github.com/kowalej/BlueMuse

2. **Instale muselsl (Linux/macOS):**
```bash
pip install muselsl
muselsl list  # Lista dispositivos
```

3. **Teste conexão:**
```bash
cd hardware
python test_muse.py
```

## 🧪 Verificando a Instalação

```bash
# Backend
cd backend
source venv/bin/activate
pytest

# Frontend
cd frontend
npm test

# Lint
cd backend && flake8 .
cd frontend && npm run lint
```

## 🐛 Problemas Comuns

### Erro: "ModuleNotFoundError"
```bash
# Certifique-se que o venv está ativado
source venv/bin/activate
pip install -r requirements.txt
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

### Erro: "ENOENT: no such file"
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

## 🔒 Segurança

**NUNCA commite:**
- Arquivos `.env`
- Chaves de API
- Dados pessoais de EEG
- Credenciais

Use o `.gitignore` fornecido!

## 📚 Próximos Passos

1. Leia o [README.md](README.md) para visão geral
2. Veja [CONTRIBUTING.md](CONTRIBUTING.md) para contribuir
3. Explore a [documentação da API](docs/api/README.md)
4. Execute os exemplos em `examples/`

## 💬 Ajuda

- Issues: https://github.com/rechierli-simoes/dreamdecoder/issues
- Discussões: https://github.com/rechierli-simoes/dreamdecoder/discussions
- Email: rechierliwork14@outlook.com

---

Instalação completa! 🎉 Agora você está pronto para começar a desenvolver.
#!/bin/bash

# DreamDecoder - Script de Setup Automático
# Este script configura todo o ambiente de desenvolvimento

set -e  # Exit on error

# Cores para output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Funções auxiliares
print_header() {
    echo -e "${BLUE}========================================${NC}"
    echo -e "${BLUE}$1${NC}"
    echo -e "${BLUE}========================================${NC}"
}

print_success() {
    echo -e "${GREEN}✅ $1${NC}"
}

print_warning() {
    echo -e "${YELLOW}⚠️  $1${NC}"
}

print_error() {
    echo -e "${RED}❌ $1${NC}"
}

check_command() {
    if command -v $1 &> /dev/null; then
        print_success "$1 está instalado"
        return 0
    else
        print_error "$1 não está instalado"
        return 1
    fi
}

# Banner
echo -e "${BLUE}"
cat << "EOF"
    ____                            ____                      __          
   / __ \________  ____ _____ ___  / __ \___  _________  ____/ /__  _____
  / / / / ___/ _ \/ __ `/ __ `__ \/ / / / _ \/ ___/ __ \/ __  / _ \/ ___/
 / /_/ / /  /  __/ /_/ / / / / / / /_/ /  __/ /__/ /_/ / /_/ /  __/ /    
/_____/_/   \___/\__,_/_/ /_/ /_/_____/\___/\___/\____/\__,_/\___/_/     
                                                                          
EOF
echo -e "${NC}"

print_header "Verificando Pré-requisitos"

# Verificar comandos necessários
MISSING_DEPS=0

if ! check_command "python3"; then
    print_error "Python 3.9+ é necessário"
    MISSING_DEPS=1
fi

if ! check_command "poetry"; then
    print_error "Poetry não está instalado"
    echo "Instale com: curl -sSL https://install.python-poetry.org | python3 -"
    MISSING_DEPS=1
fi

if ! check_command "node"; then
    print_error "Node.js 18+ é necessário"
    MISSING_DEPS=1
fi

if ! check_command "git"; then
    print_error "Git é necessário"
    MISSING_DEPS=1
fi

if [ $MISSING_DEPS -eq 1 ]; then
    print_error "Instale as dependências faltantes e execute novamente"
    exit 1
fi

# Verificar versões
PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
NODE_VERSION=$(node --version | cut -d'v' -f2)

echo ""
print_success "Python: $PYTHON_VERSION"
print_success "Poetry: $(poetry --version)"
print_success "Node.js: $NODE_VERSION"
print_success "Git: $(git --version)"

# Criar estrutura de diretórios
print_header "Criando Estrutura de Diretórios"

create_directory() {
    if [ ! -d "$1" ]; then
        mkdir -p "$1"
        echo "  📁 Criado: $1"
    else
        echo "  ✓ Existe: $1"
    fi
}

# Backend
create_directory "backend/backend/api/routes"
create_directory "backend/backend/models"
create_directory "backend/backend/services"
create_directory "backend/backend/core"
create_directory "backend/backend/utils"
create_directory "backend/migrations/versions"
create_directory "backend/tests/unit"
create_directory "backend/tests/integration"
create_directory "backend/tests/e2e"
create_directory "backend/scripts"
create_directory "backend/logs"

# Frontend
create_directory "frontend/src/components/ui"
create_directory "frontend/src/components/charts"
create_directory "frontend/src/components/forms"
create_directory "frontend/src/components/layout"
create_directory "frontend/src/pages"
create_directory "frontend/src/services"
create_directory "frontend/src/stores"
create_directory "frontend/src/hooks"
create_directory "frontend/src/utils"
create_directory "frontend/src/types"
create_directory "frontend/public/assets"
create_directory "frontend/tests/__tests__"

# Hardware
create_directory "hardware/drivers"
create_directory "hardware/processing"
create_directory "hardware/calibration"
create_directory "hardware/tests"

# ML
create_directory "ml/datasets"
create_directory "ml/models"
create_directory "ml/training"
create_directory "ml/inference"
create_directory "ml/notebooks"

# Docs
create_directory "docs/api"
create_directory "docs/hardware"
create_directory "docs/research"
create_directory "docs/guides"

# Tests & Scripts
create_directory "tests/e2e"
create_directory "scripts"
create_directory ".github/workflows"
create_directory ".github/ISSUE_TEMPLATE"

print_success "Estrutura de diretórios criada"

# Criar arquivos __init__.py
print_header "Criando arquivos __init__.py"

find backend -type d -name "__pycache__" -prune -o -type d -print | while read dir; do
    if [[ $dir == backend/* ]] && [ ! -f "$dir/__init__.py" ]; then
        touch "$dir/__init__.py"
        echo "  ✓ $dir/__init__.py"
    fi
done

print_success "Arquivos __init__.py criados"

# Criar .gitkeep para diretórios vazios
print_header "Criando .gitkeep para diretórios vazios"

for dir in ml/datasets ml/models backend/logs; do
    if [ ! -f "$dir/.gitkeep" ]; then
        touch "$dir/.gitkeep"
        echo "  ✓ $dir/.gitkeep"
    fi
done

# Setup Backend
print_header "Configurando Backend (Poetry)"

cd backend

if [ ! -f "pyproject.toml" ]; then
    print_error "pyproject.toml não encontrado!"
    exit 1
fi

# Configurar Poetry
print_warning "Configurando Poetry..."
poetry config virtualenvs.in-project true

# Instalar dependências
print_warning "Instalando dependências do backend..."
poetry install

print_success "Backend configurado"

cd ..

# Setup Frontend
print_header "Configurando Frontend (npm)"

cd frontend

if [ ! -f "package.json" ]; then
    print_error "package.json não encontrado!"
    exit 1
fi

# Instalar dependências
print_warning "Instalando dependências do frontend..."
npm install

print_success "Frontend configurado"

cd ..

# Criar arquivos .env
print_header "Criando arquivos de configuração"

# Backend .env
if [ ! -f "backend/.env" ] && [ -f "backend/.env.example" ]; then
    cp backend/.env.example backend/.env
    print_success "backend/.env criado (configure suas API keys!)"
else
    print_warning "backend/.env já existe ou .env.example não encontrado"
fi

# Frontend .env
if [ ! -f "frontend/.env" ] && [ -f "frontend/.env.example" ]; then
    cp frontend/.env.example frontend/.env
    print_success "frontend/.env criado"
else
    print_warning "frontend/.env já existe ou .env.example não encontrado"
fi

# Criar banco de dados
print_header "Inicializando Banco de Dados"

cd backend
if [ -f "backend/scripts/init_db.py" ]; then
    poetry run python backend/scripts/init_db.py
    print_success "Banco de dados inicializado"
else
    print_warning "Script de inicialização do banco não encontrado"
fi
cd ..

# Git hooks (opcional)
if check_command "pre-commit"; then
    print_header "Configurando Git Hooks"
    cd backend
    poetry run pre-commit install
    print_success "Pre-commit hooks instalados"
    cd ..
fi

# Resumo
print_header "Setup Completo! 🎉"

echo ""
echo -e "${GREEN}Próximos passos:${NC}"
echo ""
echo "1️⃣  Configure as API keys em backend/.env"
echo "   - ANTHROPIC_API_KEY"
echo "   - OPENAI_API_KEY"
echo ""
echo "2️⃣  Inicie o backend:"
echo "   cd backend"
echo "   poetry shell"
echo "   poetry run python -m backend.main"
echo ""
echo "3️⃣  Em outro terminal, inicie o frontend:"
echo "   cd frontend"
echo "   npm run dev"
echo ""
echo "4️⃣  Acesse http://localhost:5173"
echo ""
echo -e "${BLUE}Documentação:${NC}"
echo "   README.md        - Visão geral"
echo "   SETUP.md         - Setup manual"
echo "   POETRY_SETUP.md  - Guia do Poetry"
echo "   ARCHITECTURE.md  - Arquitetura"
echo ""
echo -e "${YELLOW}Lembre-se:${NC}"
echo "   - Nunca commite arquivos .env"
echo "   - Execute 'poetry run pytest' para testes"
echo "   - Use branches para features"
echo ""
echo -e "${GREEN}Happy coding! 🚀${NC}"
# 🎭 Guia de Setup com Poetry

Este guia explica como configurar o ambiente usando Poetry para gerenciamento de dependências.

## 📦 Por que Poetry?

Poetry oferece vantagens significativas sobre venv + pip tradicional:

✅ **Gerenciamento unificado** - Dependências, venv e build em uma ferramenta
✅ **Lock file** - `poetry.lock` garante instalações idênticas
✅ **Resolução de dependências** - Resolve conflitos automaticamente
✅ **Separação clara** - deps de produção vs desenvolvimento
✅ **Publicação fácil** - Build e publish no PyPI simplificado
✅ **pyproject.toml** - Padrão PEP 518, substitui setup.py, requirements.txt, etc

## 🚀 Instalação do Poetry

### Linux / macOS / WSL

```bash
# Método oficial (recomendado)
curl -sSL https://install.python-poetry.org | python3 -

# Adicione ao PATH (adicione ao ~/.bashrc ou ~/.zshrc)
export PATH="$HOME/.local/bin:$PATH"

# Recarregue o shell
source ~/.bashrc  # ou source ~/.zshrc

# Verifique instalação
poetry --version
```

### Windows (PowerShell)

```powershell
# Execute como Administrador
(Invoke-WebRequest -Uri https://install.python-poetry.org -UseBasicParsing).Content | py -

# Adicione ao PATH manualmente ou reinicie o terminal

# Verifique instalação
poetry --version
```

### Via pip (alternativa)

```bash
pip install poetry
poetry --version
```

## ⚙️ Configuração do Poetry

### Configurações Recomendadas

```bash
# Criar venv dentro do projeto (facilita IDEs)
poetry config virtualenvs.in-project true

# Verificar configuração
poetry config --list

# Outras configurações úteis
poetry config virtualenvs.prefer-active-python true
poetry config installer.parallel true
```

## 🏗️ Setup do Projeto DreamDecoder

### 1. Clone e entre no projeto

```bash
git clone https://github.com/seu-usuario/dreamdecoder.git
cd dreamdecoder/backend
```

### 2. Instale dependências

```bash
# Instala TODAS as dependências (produção + dev)
poetry install

# Apenas produção (para deploy)
poetry install --only main

# Apenas dev
poetry install --only dev
```

### 3. Ative o ambiente virtual

```bash
# Ativar shell com venv
poetry shell

# Ou execute comandos diretamente
poetry run python main.py
poetry run pytest
```

## 📝 Comandos Essenciais

### Gerenciando Dependências

```bash
# Adicionar dependência de produção
poetry add fastapi
poetry add numpy scipy

# Adicionar dependência de desenvolvimento
poetry add --group dev pytest black

# Adicionar com versão específica
poetry add "fastapi>=0.104.0,<0.105.0"

# Remover dependência
poetry remove numpy

# Atualizar dependências
poetry update  # todas
poetry update fastapi  # específica

# Ver dependências desatualizadas
poetry show --outdated

# Ver árvore de dependências
poetry show --tree
```

### Executando Comandos

```bash
# Ativar shell
poetry shell

# Executar comando sem ativar shell
poetry run python script.py
poetry run pytest
poetry run black .
poetry run uvicorn main:app --reload

# Executar script definido em pyproject.toml
poetry run dreamdecoder
poetry run init-db
```

### Informações do Ambiente

```bash
# Ver informações do ambiente
poetry env info

# Listar ambientes
poetry env list

# Remover ambiente
poetry env remove python3.9

# Usar Python específico
poetry env use python3.11
```

## 🔄 Workflow Diário

### Desenvolvendo

```bash
# 1. Entre no projeto
cd dreamdecoder/backend

# 2. Ative o ambiente (opcional)
poetry shell

# 3. Desenvolva normalmente
python main.py
pytest

# 4. Adicione nova dependência se necessário
poetry add nova-biblioteca

# 5. Commit do poetry.lock junto com código
git add pyproject.toml poetry.lock
git commit -m "feat: adiciona nova funcionalidade"
```

### Colaborando

```bash
# Quando clonar ou fazer pull
cd backend
poetry install  # Instala deps do poetry.lock

# Ambiente estará idêntico ao de outros devs!
```

## 📦 Estrutura de Arquivos Poetry

```
dreamdecoder/
├── backend/
│   ├── pyproject.toml     # Configuração e dependências
│   ├── poetry.lock        # Lock file (SEMPRE commitar!)
│   ├── README.md
│   └── backend/           # Código fonte
│       ├── __init__.py
│       └── main.py
```

## 🎯 pyproject.toml Explicado

```toml
[tool.poetry]
name = "dreamdecoder"
version = "0.1.0"
description = "..."
authors = ["..."]

[tool.poetry.dependencies]
# Dependências de PRODUÇÃO
python = "^3.9"  # ^3.9 = >=3.9.0, <4.0.0
fastapi = "^0.104.1"

[tool.poetry.group.dev.dependencies]
# Dependências de DESENVOLVIMENTO apenas
pytest = "^7.4.3"
black = "^23.12.0"

[tool.poetry.scripts]
# Define comandos executáveis
dreamdecoder = "backend.main:main"
```

## 🔧 Integração com IDEs

### VS Code

1. Instale extensão Python
2. Poetry criará venv em `.venv/`
3. VS Code detectará automaticamente
4. Ou selecione manualmente: `Cmd/Ctrl + Shift + P` → "Python: Select Interpreter"

### PyCharm

1. Settings → Project → Python Interpreter
2. Add Interpreter → Poetry Environment
3. PyCharm usará o ambiente Poetry automaticamente

## 🐳 Docker com Poetry

```dockerfile
FROM python:3.9-slim

# Instalar Poetry
RUN pip install poetry

# Configurar Poetry
RUN poetry config virtualenvs.create false

WORKDIR /app

# Copiar apenas arquivos de dependências primeiro (cache)
COPY pyproject.toml poetry.lock ./

# Instalar dependências
RUN poetry install --only main --no-interaction --no-ansi

# Copiar resto do código
COPY . .

CMD ["poetry", "run", "uvicorn", "main:app", "--host", "0.0.0.0"]
```

## 🚀 Deploy e Build

```bash
# Build do projeto
poetry build

# Gera dist/dreamdecoder-0.1.0.tar.gz e .whl

# Publicar no PyPI (se for pacote público)
poetry publish

# Ou PyPI privado
poetry publish --repository private-repo
```

## 🆚 Poetry vs pip/venv

| Feature | pip + venv | Poetry |
|---------|-----------|--------|
| Gerenciamento deps | Manual | Automático |
| Lock file | Não (pip freeze) | Sim (poetry.lock) |
| Resolução conflitos | Manual | Automático |
| Dev vs Prod | Arquivos separados | Um arquivo |
| Build/Publish | setup.py complexo | `poetry build/publish` |
| Venv | Manual | Automático |

## 🐛 Troubleshooting

### Poetry não encontrado após instalação

```bash
# Adicione ao PATH
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### Erro ao instalar dependências

```bash
# Limpe cache
poetry cache clear pypi --all

# Reinstale
poetry install
```

### Conflito de dependências

```bash
# Ver árvore de dependências
poetry show --tree

# Atualizar lock file
poetry lock --no-update

# Forçar resolução
poetry update
```

### Venv em local errado

```bash
# Configure para criar no projeto
poetry config virtualenvs.in-project true

# Remova venv antigo
poetry env remove python3.9

# Recrie
poetry install
```

### Slow install

```bash
# Ative instalação paralela
poetry config installer.parallel true

# Use cache
poetry config cache-dir /custom/cache/dir
```

## 📚 Comandos Úteis Resumidos

```bash
# Setup inicial
poetry install

# Adicionar deps
poetry add biblioteca
poetry add --group dev pytest

# Executar
poetry run python script.py
poetry shell  # ativa ambiente

# Atualizar
poetry update
poetry update biblioteca

# Info
poetry show
poetry show --tree
poetry env info

# Build
poetry build
poetry publish
```

## 🔗 Recursos

- [Poetry Docs](https://python-poetry.org/docs/)
- [pyproject.toml Spec](https://peps.python.org/pep-0518/)
- [Poetry Cheatsheet](https://gist.github.com/CarlosDomingues/b88df15749af23a463148bd2c2b9b3fb)

## ⚡ Dicas Pro

1. **Sempre commite poetry.lock** - Garante reprodutibilidade
2. **Use grupos de dependências** - `--group dev`, `--group test`
3. **Configure venv no projeto** - `virtualenvs.in-project true`
4. **Use poetry shell** - Mais conveniente que ativar manualmente
5. **poetry.lock no CI** - Use `poetry install --no-root` no CI/CD
6. **Pre-commit hooks** - Automatize black, flake8, etc

---

Pronto! Agora você tem um ambiente Python moderno e profissional com Poetry! 🎉
# 🚀 Guia: Inicializando o Projeto no Git e GitHub

Este guia te levará passo a passo para configurar o repositório local e remoto.

## 📋 Pré-requisitos

1. Git instalado: `git --version`
2. Conta no GitHub: https://github.com
3. SSH configurado (opcional mas recomendado)

## 🔧 Configuração Inicial do Git

### 1. Configure suas credenciais (se ainda não fez)

```bash
# Configure seu nome
git config --global user.name "Seu Nome"

# Configure seu email (use o mesmo do GitHub)
git config --global user.email "seu-email@exemplo.com"

# Configure editor padrão (opcional)
git config --global core.editor "code --wait"  # VS Code
# ou
git config --global core.editor "nano"  # Nano

# Verifique configurações
git config --list
```

### 2. Configure SSH no GitHub (Recomendado)

```bash
# Gere uma chave SSH (se não tiver)
ssh-keygen -t ed25519 -C "seu-email@exemplo.com"

# Pressione Enter para aceitar o local padrão
# Digite uma senha (ou deixe em branco)

# Copie a chave pública
# Linux/macOS:
cat ~/.ssh/id_ed25519.pub

# Windows:
type %USERPROFILE%\.ssh\id_ed25519.pub

# Adicione a chave no GitHub:
# 1. Vá para: https://github.com/settings/keys
# 2. Clique em "New SSH key"
# 3. Cole a chave e salve

# Teste a conexão
ssh -T git@github.com
# Você deve ver: "Hi username! You've successfully authenticated"
```

## 📁 Estrutura Inicial do Projeto

### 1. Crie a estrutura de pastas

```bash
# Crie o diretório principal
mkdir dreamdecoder
cd dreamdecoder

# Crie a estrutura completa
mkdir -p frontend/src/{components,pages,services,stores,hooks,utils,types}
mkdir -p frontend/public
mkdir -p backend/{api,models,services,core,utils,tests}
mkdir -p backend/api/routes
mkdir -p hardware/{drivers,processing,calibration}
mkdir -p ml/{datasets,models,training,inference}
mkdir -p docs/{api,hardware,research}
mkdir -p tests/{unit,integration,e2e}
mkdir -p scripts
mkdir -p .github/workflows
```

### 2. Crie arquivos iniciais

```bash
# Arquivos de documentação (você já tem os conteúdos)
touch README.md
touch CONTRIBUTING.md
touch LICENSE
touch SETUP.md
touch ARCHITECTURE.md
touch .gitignore

# Arquivos de configuração
touch .env.example
touch backend/.env.example
touch frontend/.env.example

# Python
touch backend/requirements.txt
touch backend/main.py
touch backend/__init__.py

# Frontend
touch frontend/package.json
touch frontend/vite.config.ts
touch frontend/tsconfig.json
touch frontend/tailwind.config.js

# CI/CD
touch .github/workflows/ci.yml
touch .github/workflows/deploy.yml

# Scripts utilitários
touch scripts/setup.sh
touch scripts/start.sh
touch scripts/test.sh

# Docker
touch Dockerfile
touch docker-compose.yml
touch .dockerignore
```

## 🎯 Inicializando o Git Local

### 1. Inicialize o repositório

```bash
# Entre na pasta do projeto (se não estiver)
cd dreamdecoder

# Inicialize o repositório Git
git init

# Verifique o status
git status
```

### 2. Faça o primeiro commit

```bash
# Adicione todos os arquivos
git add .

# Verifique o que será commitado
git status

# Faça o primeiro commit
git commit -m "feat: estrutura inicial do projeto DreamDecoder

- Adiciona README.md com documentação completa
- Adiciona CONTRIBUTING.md com guias de contribuição
- Adiciona SETUP.md com instruções de instalação
- Adiciona ARCHITECTURE.md com arquitetura técnica
- Adiciona .gitignore com exclusões necessárias
- Adiciona estrutura de pastas do projeto
- Adiciona arquivos de configuração inicial"

# Verifique o histórico
git log
```

## 🌐 Criando Repositório no GitHub

### Método 1: Via Interface Web (Mais Fácil)

1. **Acesse GitHub**: https://github.com
2. **Clique em "New repository"** (botão verde)
3. **Preencha os dados**:
   - Repository name: `dreamdecoder`
   - Description: "Sistema de análise e reconstrução de sonhos usando IA"
   - Visibilidade: Public ou Private
   - **NÃO** marque "Initialize with README" (já temos local)
   - **NÃO** adicione .gitignore ou license (já temos)
4. **Clique em "Create repository"**

### Método 2: Via GitHub CLI

```bash
# Instale GitHub CLI se necessário
# https://cli.github.com/

# Autentique
gh auth login

# Crie o repositório
gh repo create dreamdecoder \
  --public \
  --description "Sistema de análise e reconstrução de sonhos usando IA" \
  --source=. \
  --remote=origin \
  --push
```

## 🔗 Conectando Local ao Remoto

### Se criou via Interface Web:

```bash
# Adicione o remote (substitua SEU-USUARIO)
git remote add origin git@github.com:SEU-USUARIO/dreamdecoder.git

# Ou se preferir HTTPS:
git remote add origin https://github.com/SEU-USUARIO/dreamdecoder.git

# Verifique o remote
git remote -v

# Renomeie branch para main (se necessário)
git branch -M main

# Faça o primeiro push
git push -u origin main
```

### Se usou GitHub CLI:

Já está tudo configurado! ✨

## 📝 Workflow Diário de Git

### Antes de começar a trabalhar

```bash
# Certifique-se de estar na branch main
git checkout main

# Atualize com últimas mudanças
git pull origin main

# Crie uma nova branch para sua feature
git checkout -b feature/nova-funcionalidade
```

### Durante o desenvolvimento

```bash
# Veja arquivos modificados
git status

# Veja as mudanças específicas
git diff

# Adicione arquivos específicos
git add arquivo1.py arquivo2.js

# Ou adicione tudo
git add .

# Faça commits frequentes e descritivos
git commit -m "feat: adiciona integração com OpenBCI"

# Veja histórico
git log --oneline --graph
```

### Ao finalizar uma feature

```bash
# Certifique-se que tudo está commitado
git status

# Push da branch
git push origin feature/nova-funcionalidade

# No GitHub, abra um Pull Request
# Ou via CLI:
gh pr create --title "Adiciona integração OpenBCI" --body "Descrição detalhada"
```

### Após merge do PR

```bash
# Volte para main
git checkout main

# Atualize main
git pull origin main

# Delete a branch local
git branch -d feature/nova-funcionalidade

# Delete a branch remota (se não foi automático)
git push origin --delete feature/nova-funcionalidade
```

## 🏷️ Criando Releases

```bash
# Crie uma tag
git tag -a v0.1.0 -m "Release inicial - Protótipo funcional"

# Envie a tag
git push origin v0.1.0

# Ou envie todas as tags
git push --tags

# Via GitHub CLI para criar release completo
gh release create v0.1.0 \
  --title "v0.1.0 - Protótipo Inicial" \
  --notes "Primeira versão funcional com interface básica"
```

## 🔄 Comandos Úteis do Git

### Visualização

```bash
# Log bonito
git log --oneline --graph --decorate --all

# Ver diferenças
git diff HEAD~1  # Compara com commit anterior
git diff main feature/branch  # Compara branches

# Ver histórico de um arquivo
git log --follow arquivo.py

# Quem modificou cada linha
git blame arquivo.py
```

### Desfazendo Mudanças

```bash
# Desfazer mudanças não commitadas
git checkout -- arquivo.py

# Desfazer último commit (mantém mudanças)
git reset --soft HEAD~1

# Desfazer último commit (descarta mudanças)
git reset --hard HEAD~1

# Reverter um commit específico
git revert <hash-do-commit>

# Limpar arquivos não rastreados
git clean -fd
```

### Branches

```bash
# Listar branches
git branch -a

# Deletar branch local
git branch -d nome-branch

# Renomear branch atual
git branch -m novo-nome

# Ver último commit de cada branch
git branch -v
```

### Stash (Guardar temporariamente)

```bash
# Guardar mudanças temporariamente
git stash

# Ver stashes
git stash list

# Aplicar último stash
git stash pop

# Aplicar stash específico
git stash apply stash@{0}
```

## 🎯 Dicas de Boas Práticas

1. **Commits pequenos e frequentes** - Facilita debug e rollback
2. **Mensagens descritivas** - Use Conventional Commits
3. **Nunca commite segredos** - Use .env e .gitignore
4. **Pull antes de Push** - Evita conflitos
5. **Feature branches** - Nunca trabalhe direto na main
6. **Code review** - Use Pull Requests
7. **Teste antes de commitar** - Execute testes localmente

## 🆘 Resolvendo Problemas Comuns

### Conflitos de Merge

```bash
# Ao fazer pull e ter conflitos
git pull origin main

# Git marcará arquivos com conflito
# Edite os arquivos, procure por <<<<<<< e >>>>>>>
# Resolva manualmente

# Depois marque como resolvido
git add arquivo-com-conflito.py

# Finalize o merge
git commit -m "merge: resolve conflitos com main"
```

### Commitou algo errado

```bash
# Se ainda não fez push
git reset --soft HEAD~1  # Desfaz commit, mantém mudanças
# Ou
git commit --amend  # Modifica último commit

# Se já fez push (cuidado!)
git revert HEAD  # Cria novo commit revertendo
```

### Esqueceu de criar branch

```bash
# Você está na main mas já fez mudanças
git stash  # Guarda mudanças
git checkout -b feature/nova-branch  # Cria branch
git stash pop  # Recupera mudanças
```

## 📚 Recursos Adicionais

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Oh My Git!](https://ohmygit.org/) - Jogo para aprender Git

---

Pronto!
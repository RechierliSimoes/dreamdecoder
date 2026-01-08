# 🧠 DreamDecoder

Sistema avançado de análise e reconstrução de sonhos usando interfaces cérebro-computador, inteligência artificial e aprendizado de máquina.

![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)
![License](https://img.shields.io/badge/license-MIT-blue)
![Python](https://img.shields.io/badge/python-3.9+-blue)
![React](https://img.shields.io/badge/react-18+-blue)

## 📋 Sobre o Projeto

DreamDecoder é um projeto experimental que visa criar uma ponte entre neurociência e tecnologia para:
- Monitorar atividade cerebral durante o sono
- Detectar e analisar fases REM
- Registrar e processar relatos de sonhos
- Correlacionar padrões de EEG com conteúdo onírico
- Gerar reconstruções visuais de sonhos

## 🎯 Objetivos

### Fase 1: Fundação (Atual)
- [x] Protótipo conceitual da interface
- [ ] Estrutura do projeto
- [ ] Documentação inicial
- [ ] Setup do ambiente de desenvolvimento

### Fase 2: Hardware Integration
- [ ] Integração com dispositivos EEG (OpenBCI/Muse)
- [ ] Pipeline de processamento de sinais cerebrais
- [ ] Detecção automática de fases do sono
- [ ] Armazenamento de dados biométricos

### Fase 3: IA Generativa
- [ ] Integração com Claude API para análise de texto
- [ ] Geração de imagens com DALL-E/Stable Diffusion
- [ ] Reconstrução visual baseada em relatos
- [ ] Sistema de embeddings para similaridade de sonhos

### Fase 4: Machine Learning
- [ ] Dataset de correlação EEG ↔ elementos oníricos
- [ ] Treinamento de modelos preditivos
- [ ] Classificação automática de conteúdo
- [ ] Personalização por usuário

### Fase 5: Reconhecimento de Voz
- [ ] Captura automática ao despertar
- [ ] Transcrição em tempo real
- [ ] Processamento de linguagem natural
- [ ] Integração com análise semântica

### Fase 6: Análise de Padrões
- [ ] Identificação de temas recorrentes
- [ ] Análise temporal de sonhos
- [ ] Correlação com eventos da vida
- [ ] Visualizações e insights

## 🏗️ Arquitetura

```
dreamdecoder/
├── frontend/              # Interface React
│   ├── src/
│   │   ├── components/   # Componentes reutilizáveis
│   │   ├── pages/        # Páginas da aplicação
│   │   ├── services/     # APIs e serviços
│   │   └── utils/        # Funções utilitárias
│   └── public/
├── backend/              # API Python/FastAPI
│   ├── api/             # Endpoints REST
│   ├── models/          # Modelos ML
│   ├── services/        # Lógica de negócio
│   └── utils/           # Utilitários
├── hardware/            # Integração com EEG
│   ├── drivers/        # Drivers de dispositivos
│   ├── processing/     # Processamento de sinais
│   └── calibration/    # Calibração
├── ml/                 # Machine Learning
│   ├── datasets/       # Dados de treinamento
│   ├── models/         # Modelos treinados
│   ├── training/       # Scripts de treino
│   └── inference/      # Inferência
├── docs/               # Documentação
│   ├── api/           # Docs da API
│   ├── hardware/      # Guias de hardware
│   └── research/      # Papers e referências
└── tests/             # Testes automatizados
```

## 🚀 Começando

### Pré-requisitos

```bash
# Python 3.9+
python --version

# Node.js 18+
node --version

# Git
git --version
```

### Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/dreamdecoder.git
cd dreamdecoder

# Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Frontend
cd ../frontend
npm install
```

### Executando

```bash
# Backend (terminal 1)
cd backend
python main.py

# Frontend (terminal 2)
cd frontend
npm run dev
```

## 🛠️ Tecnologias

### Frontend
- React 18
- Tailwind CSS
- Lucide React (ícones)
- Recharts (visualizações)
- Web Audio API (processamento de áudio)

### Backend
- Python 3.9+
- FastAPI (API REST)
- NumPy/SciPy (processamento de sinais)
- MNE-Python (análise de EEG)
- TensorFlow/PyTorch (ML)
- SQLAlchemy (banco de dados)

### IA e ML
- OpenAI API (Claude, DALL-E)
- Anthropic Claude API
- Hugging Face Transformers
- Scikit-learn

### Hardware
- OpenBCI (EEG de alta qualidade)
- Muse (EEG consumer)
- Brainflow (biblioteca unificada)

## 📊 Dados e Privacidade

Este projeto lida com dados sensíveis de atividade cerebral. Comprometemo-nos a:
- ✅ Armazenamento local por padrão
- ✅ Criptografia de dados pessoais
- ✅ Consentimento explícito para compartilhamento
- ✅ Anonimização para pesquisa
- ✅ Conformidade com LGPD/GDPR

## 🤝 Contribuindo

Contribuições são bem-vindas! Por favor:

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add: nova funcionalidade incrível'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

Veja [CONTRIBUTING.md](CONTRIBUTING.md) para detalhes.

## 📝 Convenções

### Commits
Seguimos [Conventional Commits](https://www.conventionalcommits.org/):
- `feat:` nova funcionalidade
- `fix:` correção de bug
- `docs:` documentação
- `style:` formatação
- `refactor:` refatoração
- `test:` testes
- `chore:` manutenção

### Branches
- `main` - produção estável
- `develop` - desenvolvimento
- `feature/*` - novas funcionalidades
- `fix/*` - correções
- `docs/*` - documentação

## 📚 Recursos e Referências

### Papers
- [Neural Decoding of Visual Imagery During Sleep](https://www.science.org/doi/10.1126/science.1234330)
- [Brain-Computer Interfaces for Communication](https://www.nature.com/articles/nrn.2016.113)

### Hardware
- [OpenBCI Documentation](https://docs.openbci.com/)
- [Muse Developer](https://choosemuse.com/developers/)
- [Brainflow](https://brainflow.readthedocs.io/)

### ML Resources
- [MNE-Python Tutorials](https://mne.tools/stable/auto_tutorials/index.html)
- [EEG Signal Processing](https://www.frontiersin.org/articles/10.3389/fnhum.2015.00055/full)

## 🎓 Pesquisa e Ética

Este é um projeto experimental de pesquisa. Todos os dados são coletados com consentimento explícito e seguem diretrizes éticas de pesquisa em neurociência.

### Comitê de Ética
Para uso em pesquisa formal, aprovação de comitê de ética é necessária.

## 📄 Licença

Este projeto está sob a licença MIT - veja [LICENSE](LICENSE) para detalhes.

## 👥 Autores

- **Seu Nome** - *Desenvolvimento inicial* - [seu-github](https://github.com/seu-usuario)

## 🙏 Agradecimentos

- Comunidade OpenBCI
- Pesquisadores em neurociência do sono
- Contribuidores open-source

## 📞 Contato

- Email: rechierliwork14@outlook.com
- Twitter: [@RechierliC](https://x.com/RechierliC)
- LinkedIn: [Rechierli Simões](linkedin.com/in/rechierli-simões-993436205)

---

**Nota**: Este é um projeto experimental. Não substitui consulta médica ou diagnóstico profissional de distúrbios do sono.

⭐ Se este projeto foi útil, considere dar uma estrela!
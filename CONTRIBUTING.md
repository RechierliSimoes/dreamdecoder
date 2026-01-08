# Contribuindo para o DreamDecoder

Obrigado por considerar contribuir para o DreamDecoder! 🎉

## 📋 Código de Conduta

Este projeto adere a um código de conduta. Ao participar, espera-se que você mantenha um ambiente respeitoso e inclusivo.

## 🚀 Como Contribuir

### Reportando Bugs

Antes de criar um issue:
1. Verifique se o bug já não foi reportado
2. Inclua informações detalhadas:
   - Versão do Python/Node.js
   - Sistema operacional
   - Passos para reproduzir
   - Comportamento esperado vs atual
   - Screenshots se aplicável

### Sugerindo Melhorias

Issues para novas funcionalidades são bem-vindas! Inclua:
- Descrição clara da funcionalidade
- Justificativa (por que é útil?)
- Exemplos de uso
- Possível implementação

### Pull Requests

1. **Fork o repositório**
```bash
git clone https://github.com/seu-usuario/dreamdecoder.git
cd dreamdecoder
git remote add upstream https://github.com/original/dreamdecoder.git
```

2. **Crie uma branch**
```bash
git checkout -b feature/minha-feature
# ou
git checkout -b fix/meu-bugfix
```

3. **Faça suas alterações**
- Escreva código limpo e documentado
- Siga as convenções do projeto
- Adicione testes quando apropriado
- Atualize a documentação

4. **Commit suas mudanças**
```bash
git add .
git commit -m "feat: adiciona reconhecimento de voz"
```

Siga [Conventional Commits](https://www.conventionalcommits.org/):
- `feat:` nova funcionalidade
- `fix:` correção de bug
- `docs:` apenas documentação
- `style:` formatação, ponto e vírgula, etc
- `refactor:` refatoração de código
- `test:` adiciona testes
- `chore:` atualização de build, etc

5. **Push e crie Pull Request**
```bash
git push origin feature/minha-feature
```

Então abra um PR no GitHub com:
- Título descritivo
- Descrição detalhada das mudanças
- Issues relacionadas (se houver)
- Screenshots/GIFs se relevante

## 🎨 Padrões de Código

### Python
```python
# Use type hints
def processar_eeg(dados: np.ndarray, taxa: int = 256) -> dict:
    """
    Processa dados de EEG brutos.
    
    Args:
        dados: Array numpy com dados EEG
        taxa: Taxa de amostragem em Hz
        
    Returns:
        Dicionário com métricas processadas
    """
    pass

# Docstrings em português
# Nomes de variáveis em inglês quando técnico, português quando contextual
# Black para formatação: black .
# Flake8 para linting: flake8 .
# mypy para type checking: mypy .
```

### JavaScript/React
```javascript
// Use TypeScript quando possível
interface DreamData {
  id: string;
  timestamp: Date;
  report: string;
  analysis: Analysis;
}

// Componentes funcionais com hooks
const DreamCard: React.FC<{dream: DreamData}> = ({dream}) => {
  const [expanded, setExpanded] = useState(false);
  
  return (
    // JSX aqui
  );
};

// Prettier para formatação
// ESLint para linting
```

## 🧪 Testes

### Backend
```bash
# Instale dependências de teste
pip install pytest pytest-cov

# Execute testes
pytest

# Com cobertura
pytest --cov=backend tests/
```

### Frontend
```bash
# Execute testes
npm test

# Com cobertura
npm test -- --coverage
```

## 📚 Documentação

- Documente todas as funções públicas
- Atualize README.md se necessário
- Adicione exemplos de uso
- Mantenha a documentação da API atualizada

## 🔍 Revisão de Código

Todos os PRs passam por revisão. Espere:
- Feedback construtivo
- Possíveis solicitações de mudanças
- Discussão sobre implementação

## 🏷️ Versionamento

Seguimos [Semantic Versioning](https://semver.org/):
- MAJOR: mudanças incompatíveis
- MINOR: novas funcionalidades compatíveis
- PATCH: correções de bugs

## 📊 Dados e Privacidade

**IMPORTANTE**: NUNCA commite:
- Dados pessoais de EEG
- Relatos de sonhos de usuários reais
- Chaves de API
- Credenciais
- Informações identificáveis

Use `.gitignore` e seja vigilante!

## 🎯 Áreas que Precisam de Ajuda

- [ ] Integração com novos dispositivos EEG
- [ ] Melhorias no pipeline de ML
- [ ] Testes automatizados
- [ ] Documentação
- [ ] Tradução para outros idiomas
- [ ] Otimização de performance
- [ ] Acessibilidade

## 💡 Primeiros Passos

Boas issues para iniciantes são marcadas com `good first issue`.

### Sugestões:
1. Melhorar documentação
2. Adicionar testes
3. Corrigir bugs pequenos
4. Melhorar UI/UX

## 📞 Dúvidas?

- Abra uma issue com a tag `question`
- Entre em contato via email
- Participe das discussões

## 🙏 Reconhecimento

Todos os contribuidores serão creditados no README.md!

---

Obrigado por contribuir para o DreamDecoder! 🧠✨
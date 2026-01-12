# PRP Commands - RAG Tabletop

Comandos PRP (Product Requirement Prompt) para automação de desenvolvimento via Claude Code.

## 📋 Comandos Disponíveis

### `/prp-auto-commit`
Comando principal para auto-commit e criação de merge requests.

**Uso:**
```
/prp-auto-commit
```

**Funcionalidades:**
- Detecta mudanças não commitadas
- Gera mensagens de commit inteligentes
- Gerencia branches automaticamente
- Cria merge requests quando apropriado

**Como funciona:**
Claude Code executa comandos git diretamente, analisando mudanças e gerando commits inteligentes seguindo o padrão Conventional Commits.

### `/prp-smart-commit`
Versão avançada com mais opções e configurações.

**Uso:**
```
/prp-smart-commit
```

**Funcionalidades adicionais:**
- Análise mais profunda das mudanças
- Mensagens de commit mais detalhadas
- Melhor detecção de escopo e tipo
- Descrições de MR/PR mais completas

## 🚀 Como Usar

### Via Claude Code

1. Abra o Claude Code no projeto
2. Digite o comando: `/prp-auto-commit` ou `/prp-smart-commit`
3. Claude executará automaticamente:
   - Detecção de mudanças (`git status`)
   - Análise de arquivos alterados
   - Geração de mensagem de commit inteligente
   - Criação de commit (`git commit`)
   - Gerenciamento de branch (se necessário)
   - Push para remote (`git push`)
   - Criação de MR/PR (se aplicável)

### Pré-requisitos

- Git instalado e configurado
- Repositório git inicializado
- Remote configurado (para push e MR/PR)
- `glab` (GitLab) ou `gh` (GitHub) instalado para MR/PR (opcional)

## 📁 Estrutura

```
.claude/
├── commands/
│   └── prp-core/
│       ├── prp-auto-commit.md      # Comando principal
│       └── prp-smart-commit.md      # Versão avançada
└── PRPs/
    ├── templates/
    │   └── prp_auto_commit.md       # Template PRP
    └── plans/
        └── auto-commit-system.plan.md  # Plano de implementação
```

## 🔧 Como Funciona

O sistema funciona inteiramente através de comandos git executados pelo Claude Code:

1. **Análise**: Claude executa `git status` e `git diff` para entender mudanças
2. **Geração**: Claude analisa os arquivos e gera mensagem de commit inteligente
3. **Execução**: Claude executa comandos git para commit, branch e push
4. **MR/PR**: Claude usa `glab` ou `gh` para criar merge requests

**Não há código Python** - tudo é executado via comandos shell pelo Claude.

## 📚 Documentação

- [Comando Principal](.claude/commands/prp-core/prp-auto-commit.md)
- [Comando Avançado](.claude/commands/prp-core/prp-smart-commit.md)
- [Template PRP](.claude/PRPs/templates/prp_auto_commit.md)
- [Plano de Implementação](.claude/PRPs/plans/auto-commit-system.plan.md)

## 🔗 Referências

Baseado no padrão do repositório [PRPs-agentic-eng](https://github.com/Wirasm/PRPs-agentic-eng).

## 💡 Exemplo de Uso

```
Usuário: /prp-auto-commit

Claude:
📝 Analisando mudanças...
✅ Detectadas 5 arquivos modificados
💬 Gerando mensagem de commit...
💾 Criando commit: feat(vectorization): add batch processing support
🌿 Criando branch: auto-commit/20250115-143022-abc1234
🚀 Fazendo push para origin...
🔗 Criando merge request...
✅ Merge request criado: https://gitlab.com/user/repo/-/merge_requests/123
```

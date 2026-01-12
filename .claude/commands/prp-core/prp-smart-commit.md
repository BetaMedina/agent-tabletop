# PRP Smart Commit

Intelligent commit creation with automatic branch management and MR/PR generation.

## Goal

Create a production-ready commit workflow that automatically:
- Commits all changes with intelligent messages
- Manages branches appropriately
- Creates merge requests when needed
- Follows project conventions

## Justification

Manual git operations are error-prone and time-consuming. This command automates the entire workflow while maintaining best practices.

## Context

### Repository Structure
```
rag-tabletop/
├── src/                    # Source code
├── step1_vectorize_pdf.py  # Main scripts
├── step2_query_agent.py
├── requirements.txt
├── README.md
└── .env.example
```

### Git Conventions
- Main branch: `main` or `master`
- Feature branches: `feature/{description}` or `auto-commit/{timestamp}`
- Commit format: Conventional Commits
- MR/PR: Required for non-main branches

### File Patterns
- Python files: `*.py`
- Config files: `*.toml`, `*.yaml`, `*.yml`, `.env*`
- Documentation: `*.md`
- Requirements: `requirements.txt`

## Implementation

### Phase 1: Analysis
1. Check git repository status
2. Identify changed files
3. Categorize changes (features, fixes, docs, config)
4. Determine commit type (feat, fix, docs, refactor, etc.)

### Phase 2: Commit Creation
1. Stage all changes
2. Generate commit message based on:
   - Changed files
   - Type of changes (additions, modifications, deletions)
   - File patterns and locations
3. Create commit

### Phase 3: Branch Management
1. Check current branch
2. If on main/master:
   - Create feature branch
   - Move commit to new branch
3. If on feature branch:
   - Use existing branch

### Phase 4: Remote Sync
1. Push branch to remote
2. Set upstream tracking

### Phase 5: Merge Request
1. If not on main/master:
   - Create MR/PR
   - Generate title from commit message
   - Create description with:
     - Commit message
     - Changed files summary
     - Type of changes
2. If on main/master:
   - Skip MR creation (direct commit)

## Validation Commands

```bash
# Verify git is initialized
git rev-parse --git-dir

# Check for changes
git status --porcelain

# Verify remote exists
git remote -v

# Check branch protection (if applicable)
git config --get branch.main.protected
```

## Execution Commands

Execute these commands step by step, analyzing results between steps:

```bash
# 1. Get repository state
CURRENT_BRANCH=$(git branch --show-current)
HAS_CHANGES=$(git status --porcelain)

# 2. Analyze changes (review file contents)
git diff --stat
git diff --name-status

# 3. Stage changes
git add -A

# 4. Generate commit message (analyze changes and create intelligent message)
# Review changed files, understand context, generate appropriate message
git diff --cached --name-status
git diff --cached --stat

# 5. Create commit with generated message
git commit -m "{generated_commit_message}"

# 6. Handle branch
CURRENT_BRANCH=$(git branch --show-current)
if [ "$CURRENT_BRANCH" = "main" ] || [ "$CURRENT_BRANCH" = "master" ]; then
    TIMESTAMP=$(date +%Y%m%d-%H%M%S)
    HASH=$(git rev-parse --short HEAD)
    NEW_BRANCH="auto-commit/${TIMESTAMP}-${HASH}"
    git checkout -b "$NEW_BRANCH"
    CURRENT_BRANCH="$NEW_BRANCH"
fi

# 7. Push
git push -u origin "$CURRENT_BRANCH"

# 8. Create MR/PR
if [ "$CURRENT_BRANCH" != "main" ] && [ "$CURRENT_BRANCH" != "master" ]; then
    # Try GitLab first
    glab mr create --title "{commit_message}" --description "{mr_description}" --target-branch main || \
    # Fallback to GitHub
    gh pr create --title "{commit_message}" --body "{pr_description}" --base main
fi
```

## Commit Message Generation Rules

1. **Analyze changed files**:
   - `src/**/*.py` → Feature or fix
   - `step*.py` → Main functionality
   - `requirements.txt` → Dependencies
   - `*.md` → Documentation
   - `.env*`, `*.toml`, `*.yaml` → Configuration

2. **Determine type**:
   - New files → `feat`
   - Modified logic → `fix` or `refactor`
   - Documentation → `docs`
   - Dependencies → `chore` or `build`
   - Configuration → `config`

3. **Generate scope**:
   - Extract module/component from path
   - Use meaningful scope (e.g., `vectorization`, `agent`, `database`)

4. **Create description**:
   - Summarize key changes
   - Mention affected components
   - Keep under 72 characters for subject line

## Examples

### Example 1: Feature Addition
```
feat(vectorization): add map reduce batch processing

- Implement batch processing in MapReduceVectorizer
- Add progress tracking for large document sets
- Update documentation with batch size recommendations
```

### Example 2: Bug Fix
```
fix(agent): correct retriever context formatting

- Fix context formatting in RAG chain
- Ensure proper document concatenation
- Update prompt template
```

### Example 3: Documentation
```
docs: add debug guide and usage examples

- Create DEBUG.md with breakpoint guide
- Add USAGE.md with practical examples
- Update README with debug section
```

## Error Handling

- **No git repo**: Error message, skip execution
- **No changes**: Inform user, exit gracefully
- **Git errors**: Capture and display error, suggest fixes
- **Remote errors**: Continue with local commit, warn about MR
- **MR creation fails**: Log error, provide manual instructions

## Success Output

```
✅ Changes committed successfully
📝 Commit: abc1234 - feat(vectorization): add batch processing
🌿 Branch: auto-commit/20250115-143022-abc1234
🚀 Pushed to: origin/auto-commit/20250115-143022-abc1234
🔗 Merge Request: https://gitlab.com/user/repo/-/merge_requests/123
```

## Dependencies

- `git` (required)
- `glab` (GitLab CLI, optional for GitLab)
- `gh` (GitHub CLI, optional for GitHub)

## Notes

- Always respect `.gitignore`
- Never force push to main/master
- Create descriptive branch names
- Follow conventional commits for consistency
- MR descriptions should be informative and actionable

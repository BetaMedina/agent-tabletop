# PRP: Auto-Commit & Merge Request System

## Product Requirement Document

### Goal

Create an automated git workflow system that commits changes and creates merge requests automatically when invoked, following project conventions and best practices.

### Justification

Manual git operations are:
- Time-consuming for frequent small changes
- Error-prone (forgetting to commit, wrong branch, etc.)
- Inconsistent (different commit message formats)
- Require multiple manual steps

An automated system ensures:
- All changes are properly committed
- Consistent commit message format
- Proper branch management
- Automatic MR/PR creation
- Reduced cognitive load on developers

## Context

### Current State
- Project uses git for version control
- Manual commit process
- No automated MR/PR creation
- Conventional commits format preferred

### Target State
- Single command triggers full workflow
- Intelligent commit message generation
- Automatic branch management
- MR/PR creation when appropriate
- Consistent with project conventions

## Implementation Phases

| # | Phase | Description | Status | Parallel | Depends | PRP Plan |
|---|-------|-------------|--------|---------|---------|----------|
| 1 | Core Commit | Basic commit functionality | pending | - | - | - |
| 2 | Message Generation | AI-powered commit messages | pending | - | 1 | - |
| 3 | Branch Management | Auto branch creation/management | pending | - | 1 | - |
| 4 | MR/PR Creation | GitLab/GitHub MR/PR integration | pending | - | 2,3 | - |
| 5 | Validation | Pre-commit checks and validation | pending | - | 1 | - |

## Technical Requirements

### Functional Requirements

1. **Change Detection**
   - Detect all uncommitted changes (staged and unstaged)
   - Exclude files in `.gitignore`
   - Handle deleted, modified, and new files

2. **Commit Message Generation**
   - Analyze changed files to determine type
   - Generate conventional commit format
   - Include relevant scope and description
   - Support multi-line commit messages

3. **Branch Management**
   - Detect current branch
   - Create feature branch if on main/master
   - Use descriptive branch names
   - Handle branch switching gracefully

4. **Remote Operations**
   - Push changes to remote
   - Set upstream tracking
   - Handle authentication

5. **Merge Request Creation**
   - Detect repository type (GitLab/GitHub)
   - Create MR/PR with appropriate title
   - Generate descriptive MR/PR body
   - Set target branch correctly

### Non-Functional Requirements

1. **Performance**
   - Complete workflow in < 30 seconds
   - Minimal git operations
   - Efficient change detection

2. **Reliability**
   - Handle edge cases gracefully
   - Provide clear error messages
   - Rollback on critical failures

3. **Usability**
   - Single command invocation
   - Clear output messages
   - Helpful error guidance

## Validation

### Pre-Commit Checks
Execute these commands to validate state before proceeding:

```bash
# Verify git repository
git rev-parse --git-dir

# Check for changes
git status --porcelain

# Verify remote exists
git remote get-url origin

# Check git credentials
git config --get user.name
git config --get user.email
```

### Post-Commit Validation
Verify operations completed successfully:

```bash
# Verify commit was created
git log -1 --oneline

# Verify branch exists
git branch --show-current

# Verify remote push (if remote exists)
git log origin/$(git branch --show-current) -1 2>/dev/null || echo "Remote not accessible"
```

### MR/PR Validation
Check if MR/PR was created:

```bash
# Verify MR/PR was created (GitLab)
glab mr list --state opened | head -1 || echo "glab not available or no MR created"

# Verify PR was created (GitHub)
gh pr list --state open | head -1 || echo "gh not available or no PR created"
```

## Patterns

### Commit Message Pattern
```
type(scope): subject

body (optional)

footer (optional)
```

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `config`

### Branch Naming Pattern
- Feature: `feature/{descriptive-name}`
- Auto-commit: `auto-commit/{timestamp}-{short-hash}`
- Fix: `fix/{issue-description}`

### MR/PR Title Pattern
- Same as commit message subject line
- Max 72 characters

### MR/PR Description Pattern
```
## Changes
{commit message body}

## Files Changed
{list of changed files with summary}

## Type
{type of change: feature, fix, docs, etc.}
```

## Edge Cases

1. **No Changes**
   - Detect and inform user
   - Skip commit, exit gracefully

2. **Already Committed**
   - Check if needs push
   - Check if needs MR creation
   - Handle appropriately

3. **Merge Conflicts**
   - Detect conflicts
   - Inform user
   - Skip commit, provide guidance

4. **Detached HEAD**
   - Create branch from current commit
   - Continue with workflow

5. **No Remote**
   - Complete local commit
   - Skip push and MR
   - Inform user

6. **Protected Branch**
   - Detect protection
   - Create MR even if on main (if allowed)
   - Or inform user of restriction

7. **Large Changeset**
   - Warn if > 50 files changed
   - Suggest breaking into smaller commits
   - Continue if user confirms

## Success Criteria

1. ✅ All uncommitted changes are committed
2. ✅ Commit message follows conventional format
3. ✅ Branch is created if on main/master
4. ✅ Changes are pushed to remote
5. ✅ MR/PR is created when appropriate
6. ✅ Clear output with next steps

## Dependencies

- Git (required) - must be installed and configured
- GitLab CLI (`glab`) or GitHub CLI (`gh`) for MR/PR creation (optional)
- Access to remote repository (optional, for push and MR/PR)
- Claude Code with terminal access to execute git commands

## Notes

- Respect `.gitignore` always
- Never force push to protected branches
- Provide rollback instructions on errors
- Log all operations for debugging
- Support both GitLab and GitHub workflows

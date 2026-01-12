# Implementation Plan: Auto-Commit & Merge Request System (Claude Code)

## Overview

Implement an automated git workflow that commits changes and creates merge requests automatically, executed entirely through Claude Code using git commands.

## Tasks

### Task 1: Change Detection & Analysis
**Status**: complete  
**Estimated Time**: 30 minutes

#### Steps
1. Execute `git status --porcelain` to detect changes
2. Use `git diff --stat` to analyze change scope
3. Review changed files using `git diff --name-status`
4. Categorize changes (features, fixes, docs, config)

#### Commands
```bash
git status --porcelain
git diff --stat
git diff --name-status
```

#### Validation
- Verify all uncommitted changes are detected
- Confirm file categorization is accurate

### Task 2: Commit Message Generation
**Status**: complete  
**Estimated Time**: 1 hour

#### Steps
1. Analyze changed files and their contents
2. Determine commit type (feat, fix, docs, etc.)
3. Extract scope from file paths
4. Generate descriptive message following conventional commits
5. Format message appropriately

#### Commands
```bash
git diff --cached --name-status
git diff --cached --stat
# Review file contents to understand changes
```

#### Validation
- Commit message follows conventional commits format
- Message accurately describes changes
- Scope is meaningful and relevant

### Task 3: Staging & Commit Creation
**Status**: complete  
**Estimated Time**: 30 minutes

#### Steps
1. Stage all changes using `git add -A`
2. Verify staging with `git status`
3. Create commit with generated message
4. Verify commit was created

#### Commands
```bash
git add -A
git status
git commit -m "{generated_message}"
git log -1 --oneline
```

#### Validation
- All changes are staged
- Commit is created successfully
- Commit message is correct

### Task 4: Branch Management
**Status**: complete  
**Estimated Time**: 30 minutes

#### Steps
1. Check current branch using `git branch --show-current`
2. If on main/master, create feature branch
3. Generate branch name with timestamp and hash
4. Switch to new branch
5. Verify branch creation

#### Commands
```bash
git branch --show-current
# If main/master:
TIMESTAMP=$(date +%Y%m%d-%H%M%S)
HASH=$(git rev-parse --short HEAD)
git checkout -b "auto-commit/${TIMESTAMP}-${HASH}"
```

#### Validation
- Branch is created if on main/master
- Branch name follows convention
- Successfully switched to new branch

### Task 5: Remote Push
**Status**: complete  
**Estimated Time**: 30 minutes

#### Steps
1. Verify remote exists
2. Push branch to remote
3. Set upstream tracking
4. Verify push success

#### Commands
```bash
git remote -v
git push -u origin $(git branch --show-current)
git log origin/$(git branch --show-current) -1
```

#### Validation
- Branch is pushed to remote
- Upstream is set correctly
- Remote branch exists

### Task 6: MR/PR Creation
**Status**: complete  
**Estimated Time**: 1 hour

#### Steps
1. Detect repository type (GitLab/GitHub)
2. Check for CLI tools (glab/gh)
3. Generate MR/PR title from commit message
4. Create MR/PR description with details
5. Create MR/PR via CLI
6. Return MR/PR URL

#### Commands
```bash
# GitLab
glab mr create --title "{title}" --description "{description}" --target-branch main

# GitHub
gh pr create --title "{title}" --body "{description}" --base main
```

#### Validation
- MR/PR is created successfully
- Title and description are appropriate
- MR/PR URL is returned

### Task 7: Documentation & Testing
**Status**: complete  
**Estimated Time**: 1 hour

#### Steps
1. Document workflow in PRP commands
2. Create usage examples
3. Document edge cases
4. Add troubleshooting information

#### Files
- `.claude/commands/prp-core/prp-auto-commit.md`
- `.claude/commands/prp-core/prp-smart-commit.md`
- `.claude/PRPs/templates/prp_auto_commit.md`

## Implementation Order

1. Task 1 (Change Detection) ✅
2. Task 2 (Message Generation) ✅
3. Task 3 (Staging & Commit) ✅
4. Task 4 (Branch Management) ✅
5. Task 5 (Remote Push) ✅
6. Task 6 (MR/PR Creation) ✅
7. Task 7 (Documentation) ✅

## Testing Strategy

### Manual Testing via Claude Code
- Test with real repository changes
- Test change detection accuracy
- Test commit message quality
- Test branch creation logic
- Test push functionality
- Test MR/PR creation (GitLab and GitHub)
- Test edge cases (no changes, conflicts, etc.)

### Validation Commands
Execute validation commands after each step to ensure correctness:
- `git status` - Verify state
- `git log -1` - Verify commit
- `git branch --show-current` - Verify branch
- `git remote -v` - Verify remote
- `glab mr list` or `gh pr list` - Verify MR/PR

## Success Criteria

- ✅ All tasks completed
- ✅ PRP commands documented
- ✅ Workflow tested manually
- ✅ Edge cases handled
- ✅ MR/PR creation functional
- ✅ Clear error messages and guidance

# PRP Auto-Commit & Merge Request

Automatically commit changes and create merge requests when invoked via Claude Code.

## Context

This PRP command instructs Claude to analyze the current git repository state, commit all uncommitted changes with intelligent commit messages, and create merge requests when appropriate. Claude will execute git commands directly without requiring Python scripts.

## Workflow

1. **Analyze Repository State**
   - Check current branch
   - Detect uncommitted changes (staged and unstaged)
   - Check if remote tracking branch exists
   - Determine if MR/PR is needed

2. **Stage Changes**
   - Stage all modified, added, and deleted files
   - Exclude files in `.gitignore`
   - Handle conflicts gracefully

3. **Generate Commit Message**
   - Analyze changed files to understand the scope
   - Generate descriptive commit message following conventional commits format
   - Include relevant file paths and change summary

4. **Create Commit**
   - Create commit with generated message
   - Handle empty commit scenarios

5. **Create Branch (if needed)**
   - If on main/master, create feature branch
   - Branch name format: `auto-commit/{timestamp}-{short-hash}` or descriptive name based on changes

6. **Push Changes**
   - Push to remote repository
   - Set upstream if needed

7. **Create Merge Request**
   - If not on main/master branch, create MR/PR
   - Generate MR title and description from commit message
   - Set appropriate labels and assignees if configured

## Validation

- Verify git repository exists
- Check for uncommitted changes
- Validate git credentials are configured
- Ensure remote repository is accessible

## Patterns

- Use conventional commits format: `type(scope): description`
- Branch naming: `auto-commit/YYYYMMDD-HHMMSS-{short-hash}` or `feature/{descriptive-name}`
- MR title: Same as commit message
- MR description: Include commit message + file change summary

## Commands to Execute

```bash
# Check git status
git status --porcelain

# Stage all changes
git add -A

# Get changed files summary
git diff --cached --stat

# Create commit (message will be generated)
git commit -m "{generated_message}"

# Check current branch
git branch --show-current

# Create branch if on main/master
git checkout -b auto-commit/{timestamp}-{hash}

# Push changes
git push -u origin {branch_name}

# Create MR/PR (GitLab)
glab mr create --title "{title}" --description "{description}" --target-branch main

# Create PR (GitHub)
gh pr create --title "{title}" --body "{description}" --base main
```

## Edge Cases

- **No changes**: Inform user, skip commit
- **Already committed**: Check if needs push/MR
- **Merge conflicts**: Detect and inform user
- **Detached HEAD**: Create branch from current commit
- **No remote**: Skip MR creation, inform user
- **Protected branch**: Create MR even if on main (if allowed)

## Output

- Summary of committed files
- Commit hash and message
- Branch name (if created)
- MR/PR URL (if created)
- Next steps or warnings

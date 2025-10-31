# GitHub Setup Instructions

Follow these steps to push the MacBook Productivity Automation Suite to GitHub:

## Method 1: Using GitHub CLI (Recommended)

### Step 1: Install GitHub CLI (if not already installed)
```bash
brew install gh
```

### Step 2: Authenticate with GitHub
```bash
gh auth login
```

### Step 3: Navigate to project directory
```bash
cd "/Users/shaurya/Cursor Projects"
```

### Step 4: Initialize Git (if not already done)
```bash
git init
git add .
git commit -m "Initial commit: MacBook Pro Productivity Automation Suite"
```

### Step 5: Create and push to GitHub
```bash
gh repo create macbook-productivity-automations --public --source=. --remote=origin --push
```

If you want to use a different branch name:
```bash
git branch -M main
gh repo create macbook-productivity-automations --public --source=. --remote=origin --push
```

## Method 2: Manual Setup

### Step 1: Create Repository on GitHub
1. Go to https://github.com/new
2. Repository name: `macbook-productivity-automations`
3. Description: "AI-powered productivity automation suite for MacBook Pro with 5 specialized apps"
4. Set to **Public** (or Private if you prefer)
5. **DO NOT** initialize with README, .gitignore, or license
6. Click "Create repository"

### Step 2: Initialize Git (if not already done)
```bash
cd "/Users/shaurya/Cursor Projects"
git init
git add .
git commit -m "Initial commit: MacBook Pro Productivity Automation Suite

- 5 AI-powered productivity apps using local Ollama
- Task Manager with Notion integration
- Document Processor with OCR and PDF summarization
- Communication Assistant for emails and meetings
- Research & Learning Assistant with math solver
- Data Analysis & Lab Work Assistant with visualization

All apps use local LLM (Ollama) for privacy and performance."
```

### Step 3: Add Remote and Push
```bash
# Replace YOUR_USERNAME with your GitHub username
git remote add origin https://github.com/YOUR_USERNAME/macbook-productivity-automations.git
git branch -M main
git push -u origin main
```

If you're using SSH:
```bash
git remote add origin git@github.com:YOUR_USERNAME/macbook-productivity-automations.git
git branch -M main
git push -u origin main
```

## Verify Setup

After pushing, verify your repository:
1. Go to: `https://github.com/YOUR_USERNAME/macbook-productivity-automations`
2. Check that all files are present
3. Verify the README displays correctly

## Troubleshooting

### Git not configured
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Authentication issues
```bash
# For HTTPS (will prompt for credentials)
git remote set-url origin https://github.com/YOUR_USERNAME/macbook-productivity-automations.git

# For SSH (recommended)
ssh-keygen -t ed25519 -C "your.email@example.com"
# Then add the key to GitHub: https://github.com/settings/keys
git remote set-url origin git@github.com:YOUR_USERNAME/macbook-productivity-automations.git
```

### Push rejected
```bash
# If remote has files you don't have locally
git pull origin main --allow-unrelated-histories
git push -u origin main
```

### Change branch name
```bash
git branch -M main  # Rename current branch to main
git push -u origin main
```

## Next Steps After Pushing

1. **Add topics/tags** to your repository on GitHub for discoverability:
   - macos
   - productivity
   - ai
   - ollama
   - automation
   - notion-integration
   - berkeley

2. **Update README** with your repository-specific information

3. **Set up GitHub Actions** (optional) for automated testing

4. **Add LICENSE file** (optional) - MIT or Apache 2.0 recommended

5. **Add CONTRIBUTING.md** (optional) if you want contributions

## Repository URL

Once pushed, your repository will be available at:
```
https://github.com/YOUR_USERNAME/macbook-productivity-automations
```

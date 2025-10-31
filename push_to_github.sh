#!/bin/bash

# Script to push MacBook Productivity Automation Suite to GitHub

echo "🚀 Setting up GitHub repository..."

# Get GitHub username
GITHUB_USER=$(git config --global user.name 2>/dev/null || echo "")

if [ -z "$GITHUB_USER" ]; then
    echo "⚠️  Git username not found. Please run:"
    echo "   git config --global user.name 'YourUsername'"
    echo "   git config --global user.email 'your.email@example.com'"
    exit 1
fi

# Check if git is initialized
if [ ! -d ".git" ]; then
    echo "📦 Initializing git repository..."
    git init
fi

# Check if remote already exists
if git remote get-url origin &>/dev/null; then
    echo "✅ Remote 'origin' already exists"
    REMOTE_URL=$(git remote get-url origin)
    echo "   Current remote: $REMOTE_URL"
else
    # Create GitHub repository name
    REPO_NAME="macbook-productivity-automations"
    
    echo "🔗 Setting up GitHub repository..."
    echo "   Repository name: $REPO_NAME"
    echo "   GitHub username: $GITHUB_USER"
    
    # Check if GitHub CLI is available
    if command -v gh &> /dev/null; then
        echo "✅ GitHub CLI found. Creating repository..."
        gh repo create "$REPO_NAME" --public --source=. --remote=origin --push 2>&1
    else
        echo "⚠️  GitHub CLI not found. Please:"
        echo "   1. Create a new repository on GitHub: https://github.com/new"
        echo "   2. Repository name: $REPO_NAME"
        echo "   3. Set it as Public"
        echo "   4. Then run:"
        echo "      git remote add origin https://github.com/$GITHUB_USER/$REPO_NAME.git"
        echo "      git branch -M main"
        echo "      git push -u origin main"
        exit 1
    fi
fi

# Stage all files
echo "📝 Staging files..."
git add .

# Check if there are changes to commit
if git diff --staged --quiet; then
    echo "ℹ️  No changes to commit"
else
    echo "💾 Committing changes..."
    git commit -m "Initial commit: MacBook Pro Productivity Automation Suite

- 5 AI-powered productivity apps using local Ollama
- Task Manager with Notion integration
- Document Processor with OCR and PDF summarization
- Communication Assistant for emails and meetings
- Research & Learning Assistant with math solver
- Data Analysis & Lab Work Assistant with visualization

All apps use local LLM (Ollama) for privacy and performance."
fi

# Push to GitHub
echo "🚀 Pushing to GitHub..."
if git push -u origin main 2>&1 || git push -u origin master 2>&1; then
    echo "✅ Successfully pushed to GitHub!"
    echo "🔗 Repository URL: $(git remote get-url origin | sed 's/\.git$//')"
else
    echo "❌ Push failed. Please check your GitHub credentials and try again."
    echo "   You may need to authenticate with: gh auth login"
    exit 1
fi

echo ""
echo "🎉 Repository setup complete!"

#!/bin/bash
set -e  # Exit on error

cd "/Users/shaurya/Cursor Projects"

echo "🚀 MacBook Productivity Automation Suite - GitHub Setup"
echo "========================================================"
echo ""

# Check if git is configured
if ! git config user.name &>/dev/null; then
    echo "❌ Git is not configured. Please run:"
    echo "   git config --global user.name 'Your Name'"
    echo "   git config --global user.email 'your.email@example.com'"
    exit 1
fi

GITHUB_USER=$(git config user.name)
echo "✅ Git configured for: $GITHUB_USER"
echo ""

# Initialize git if needed
if [ ! -d ".git" ]; then
    echo "📦 Initializing git repository..."
    git init
    git branch -M main
else
    echo "✅ Git repository already initialized"
fi

# Add all files
echo "📝 Staging files..."
git add .

# Commit if there are changes
if ! git diff --staged --quiet; then
    echo "💾 Creating commit..."
    git commit -m "Initial commit: MacBook Pro Productivity Automation Suite

- 5 AI-powered productivity apps using local Ollama
- Task Manager with Notion integration
- Document Processor with OCR and PDF summarization
- Communication Assistant for emails and meetings
- Research & Learning Assistant with math solver
- Data Analysis & Lab Work Assistant with visualization

All apps use local LLM (Ollama) for privacy and performance."
    echo "✅ Commit created"
else
    echo "ℹ️  No changes to commit"
fi

echo ""
echo "🔗 Setting up GitHub repository..."
echo ""

# Check if GitHub CLI is available
if command -v gh &> /dev/null; then
    echo "✅ GitHub CLI found"
    
    # Check if authenticated
    if gh auth status &>/dev/null; then
        echo "✅ GitHub CLI authenticated"
        
        # Check if remote already exists
        if git remote get-url origin &>/dev/null 2>&1; then
            echo "ℹ️  Remote 'origin' already exists"
            REMOTE_URL=$(git remote get-url origin)
            echo "   Current remote: $REMOTE_URL"
            echo ""
            echo "🚀 Pushing to existing remote..."
            git push -u origin main || git push -u origin master
        else
            echo "📦 Creating new GitHub repository..."
            gh repo create macbook-productivity-automations \
                --public \
                --source=. \
                --remote=origin \
                --push \
                --description "AI-powered productivity automation suite for MacBook Pro with 5 specialized apps"
            echo "✅ Repository created and pushed to GitHub"
        fi
    else
        echo "⚠️  GitHub CLI not authenticated. Please run:"
        echo "   gh auth login"
        echo ""
        echo "After authentication, you can run this script again, or see GITHUB_SETUP.md for manual setup."
        exit 1
    fi
else
    echo "⚠️  GitHub CLI not found. Installing..."
    if command -v brew &> /dev/null; then
        brew install gh
        echo "✅ GitHub CLI installed. Please run:"
        echo "   gh auth login"
        echo "   Then run this script again"
    else
        echo "❌ Homebrew not found. Please install GitHub CLI manually or use manual setup."
        echo ""
        echo "See GITHUB_SETUP.md for manual setup instructions."
        exit 1
    fi
fi

echo ""
echo "🎉 Setup complete!"
if git remote get-url origin &>/dev/null 2>&1; then
    REPO_URL=$(git remote get-url origin | sed 's/\.git$//' | sed 's/git@github.com:/https:\/\/github.com\//')
    echo "🔗 Repository URL: $REPO_URL"
fi

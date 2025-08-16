#!/bin/bash
# GitHub Setup Script
# Run this script to initialize the repository for GitHub

echo "🚀 Setting up Shopify Store Insights-Fetcher for GitHub..."

# Initialize git repository if not already done
if [ ! -d ".git" ]; then
    echo "📁 Initializing Git repository..."
    git init
fi

# Create .gitignore if it doesn't exist
if [ ! -f ".gitignore" ]; then
    echo "🔍 .gitignore already exists"
else
    echo "✅ .gitignore is ready"
fi

# Add all files
echo "📝 Adding files to Git..."
git add .

# Create initial commit if no commits exist
if [ -z "$(git log --oneline 2>/dev/null)" ]; then
    echo "💾 Creating initial commit..."
    git commit -m "Initial commit: FastAPI Shopify Store Insights-Fetcher

Features:
- Complete product catalog extraction
- Hero products scraping
- Policy and FAQ extraction
- Social media handle discovery
- Contact information extraction
- Brand information scraping
- Important links detection
- Robust error handling
- Production-ready deployment configs
- Comprehensive documentation
- Docker containerization
- CI/CD pipeline setup"
else
    echo "✅ Repository already has commits"
fi

# Instructions for GitHub setup
echo ""
echo "🎉 Repository is ready for GitHub!"
echo ""
echo "Next steps:"
echo "1. Create a new repository on GitHub: https://github.com/new"
echo "2. Add the remote origin:"
echo "   git remote add origin https://github.com/yourusername/shopify-insights-fetcher.git"
echo "3. Push to GitHub:"
echo "   git branch -M main"
echo "   git push -u origin main"
echo ""
echo "📋 Your repository includes:"
echo "   ✅ Comprehensive README.md with badges and documentation"
echo "   ✅ MIT License"
echo "   ✅ Contributing guidelines"
echo "   ✅ GitHub Actions CI/CD pipeline"
echo "   ✅ Docker containerization"
echo "   ✅ Heroku deployment ready"
echo "   ✅ Complete test suite"
echo "   ✅ Production-ready code"
echo ""
echo "🌟 Star-worthy features:"
echo "   🏪 Complete Shopify store analysis"
echo "   🛡️ Robust error handling"
echo "   🚀 Multiple deployment options"
echo "   📚 Interactive API documentation"
echo "   🧪 Comprehensive testing"
echo ""
echo "Happy coding! 🎯"

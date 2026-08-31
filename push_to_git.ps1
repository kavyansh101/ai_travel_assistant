# Git push automation script for AI Travel Agent Recommender

Write-Host "Initializing Git Repository..." -ForegroundColor Cyan
git init

Write-Host "Adding remote origin URL..." -ForegroundColor Cyan
$originExists = git remote | Select-String "origin"
if ($originExists) {
    git remote set-url origin https://github.com/kavyansh101/ai_travel_assistant.git
} else {
    git remote add origin https://github.com/kavyansh101/ai_travel_assistant.git
}

# Create a local .gitignore for backend files
if (-not (Test-Path .gitignore)) {
    Write-Host "Creating .gitignore..." -ForegroundColor Cyan
    @"
__pycache__/
*.pyc
.env
.idea/
.vscode/
venv/
"@ | Out-File -Encoding ascii .gitignore
}

Write-Host "Adding files..." -ForegroundColor Cyan
git add .

Write-Host "Creating commit..." -ForegroundColor Cyan
git commit -m "feat: Add AI Travel Agent Recommender project with glassmorphic UI, SVG charting, and login authentication portal"

Write-Host "Pushing to GitHub repo (main branch)..." -ForegroundColor Cyan
git branch -M main
git push -u origin main -f

Write-Host "Push process finished! Check your GitHub repository." -ForegroundColor Green

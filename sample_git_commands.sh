#!/bin/bash
# Sample step-by-step commands for Tasks 1-3
# 1) Configure git (Task 1)
git --version
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
git config --list               # take screenshot -> git_config.png

# 2) Create local repository (Task 2)
mkdir data-analytics-version-control
cd data-analytics-version-control
# copy the provided files into this folder, or create new ones:
# e.g., echo "# My Project" > README.md
git init
git add README.md data_cleaning.py reflection.md
git status                      # take screenshot -> git_status.png
git commit -m "Initial commit: add README, data_cleaning.py, reflection" 
git log --oneline               # take screenshot -> git_log.png

# 3) Push to GitHub (Task 3)
# Create a repository on GitHub named data-analytics-version-control (public).
# Then run:
git remote add origin https://github.com/<GITHUB-USERNAME>/data-analytics-version-control.git
git branch -M main
git push -u origin main         # take screenshot of the repo page -> github_repo.png

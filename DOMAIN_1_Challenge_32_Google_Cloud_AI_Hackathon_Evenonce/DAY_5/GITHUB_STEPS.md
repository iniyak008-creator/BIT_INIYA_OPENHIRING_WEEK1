# GitHub steps for Day 5
1. Create a new repository on your own GitHub account. Use a name matching the challenge, e.g. `BIT-Challenge-32-Week1` or `BIT-Challenge-22-Week1`.
2. Do not upload passwords, tokens, private keys, personal register numbers or private documents.
3. Open this domain folder as the VS Code workspace (File → Open Folder).
4. In terminal, run:

```powershell
git init
git status
git add .
git status
git commit -m "Complete Week 1 challenge activities"
git branch -M main
git remote add origin YOUR_NEW_REPOSITORY_HTTPS_URL
git remote -v
git push -u origin main
git status
git log --oneline -1
```

Replace the URL placeholder with the HTTPS URL copied from your own new GitHub repository. Do not copy another person's remote. If Git asks you to configure identity, use your own name and email locally. Capture the repository page, successful push, `git remote -v`, `git status` and commit log.

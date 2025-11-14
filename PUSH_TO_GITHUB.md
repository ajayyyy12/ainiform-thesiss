# How to Push to GitHub - Quick Guide

## 🔐 Authentication Issue Detected

Your Git is using credentials for `tripplexbns-code` but the repository belongs to `ajayyyy12`.

## ✅ Solution: Use Personal Access Token

### Step 1: Generate Token
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Name it: "Raspberry Pi Project"
4. Select scope: ✅ **repo** (full control)
5. Click "Generate token"
6. **COPY THE TOKEN** (you'll only see it once!)

### Step 2: Push Using Token

Run this command (replace YOUR_TOKEN with the actual token):

```bash
git push https://YOUR_TOKEN@github.com/ajayyyy12/oksna.git main
```

**Example:**
```bash
git push https://ghp_xxxxxxxxxxxxxxxxxxxx@github.com/ajayyyy12/oksna.git main
```

---

## Alternative: Use GitHub Desktop

1. Open GitHub Desktop
2. Make sure you're logged in as `ajayyyy12`
3. Click "Push origin" button

---

## Alternative: Update Windows Credentials

1. Open **Windows Credential Manager**:
   - Press `Win + R`
   - Type: `control /name Microsoft.CredentialManager`
   - Press Enter

2. Go to "Windows Credentials"
3. Find `git:https://github.com`
4. Click "Edit" or "Remove"
5. Remove it, then try pushing again
6. Windows will prompt for new credentials - use your `ajayyyy12` account

---

## Verify What Will Be Pushed

All files EXCEPT `serviceAccountKey.json` will be pushed:
- ✅ All Python files
- ✅ All images (student_images, teacher_images)
- ✅ All model files (*.pt)
- ✅ CSV files
- ✅ Requirements.txt
- ✅ Setup guides
- ❌ serviceAccountKey.json (excluded for security)


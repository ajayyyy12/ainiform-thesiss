# Files That Should NOT Be Saved to GitHub

## 🔴 CRITICAL - Sensitive Files (Already Excluded)
These files contain sensitive information and should **NEVER** be committed:

- ✅ `serviceAccountKey.json` - Firebase service account credentials (currently untracked - GOOD!)

## ⚠️ Files Currently Tracked But Should Be Removed

### 1. Python Cache Files (__pycache__/)
These are automatically generated and should not be in version control:
- `__pycache__/Final guard_ui_2.cpython-311.pyc`
- `__pycache__/Final guard_ui_2.cpython-313.pyc`
- `__pycache__/Final guard_ui_2_backup_corrupted.cpython-313.pyc`
- `__pycache__/camera detection.cpython-311.pyc`
- `__pycache__/camera detection.cpython-313.pyc`
- `__pycache__/detection.cpython-311.pyc`
- `__pycache__/detection1.cpython-311.pyc`
- `__pycache__/detection1.cpython-313.pyc`
- `__pycache__/guard_ui_no_detection.cpython-311.pyc`

### 2. Model Files (*.pt)
These are large binary files that can bloat your repository:
- `arts and science.pt`
- `bshm.pt`
- `ict and eng.pt`
- `shs.pt`
- `tourism male.pt`

**Recommendation**: Store these in cloud storage (Google Drive, Dropbox) or use Git LFS if you must version them.

### 3. Log Files (*.log)
These are runtime logs and should not be committed:
- `attach_run.log`
- `capture_filtered.log`
- `capture_rfid_window.log`
- `capture_timestamped.log`

### 4. Debug Output Images
These are temporary debug files:
- `debug_outputs/detection_sample_*.jpg` (11 files)

## 📋 Summary

**Total files that should be removed from Git tracking: ~25 files**

## ✅ What I've Done

1. ✅ Updated `.gitignore` to exclude all these file types
2. ✅ Added the new GitHub repository as a remote (`new-repo`)
3. ✅ Verified `serviceAccountKey.json` is already excluded

## 🔧 Next Steps

To remove these files from Git tracking (but keep them locally), run:

```bash
# Remove cache files
git rm -r --cached __pycache__/

# Remove model files
git rm --cached "arts and science.pt" "bshm.pt" "ict and eng.pt" "shs.pt" "tourism male.pt"

# Remove log files
git rm --cached *.log

# Remove debug outputs
git rm -r --cached debug_outputs/

# Commit the changes
git add .gitignore
git commit -m "Remove unnecessary files from tracking and update .gitignore"
```

**Note**: The `--cached` flag removes files from Git tracking but keeps them on your local disk.


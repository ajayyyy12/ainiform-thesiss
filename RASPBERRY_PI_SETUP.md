# Raspberry Pi Setup Guide - Oksna Project

## 📋 Overview
This guide will help you:
1. Push all files to GitHub (excluding `serviceAccountKey.json`)
2. Pull the project on your Raspberry Pi
3. Set up the project on Raspberry Pi

---

## 🔐 Step 1: Push to GitHub (Windows PC)

### Option A: Using GitHub Desktop (Easiest)
1. Open GitHub Desktop
2. Make sure you're logged in with your GitHub account (`ajayyyy12`)
3. Click "Push origin" button

### Option B: Using Command Line with Personal Access Token
1. Generate a Personal Access Token:
   - Go to GitHub.com → Settings → Developer settings → Personal access tokens → Tokens (classic)
   - Click "Generate new token (classic)"
   - Give it a name like "Raspberry Pi Access"
   - Select scopes: `repo` (full control)
   - Copy the token (you'll only see it once!)

2. Push using the token:
   ```bash
   git push https://YOUR_TOKEN@github.com/ajayyyy12/oksna.git main
   ```
   Replace `YOUR_TOKEN` with your actual token.

### Option C: Using SSH (Recommended for Raspberry Pi)
1. Set up SSH key (if not already done):
   ```bash
   ssh-keygen -t ed25519 -C "your_email@example.com"
   ```
2. Add SSH key to GitHub:
   - Copy the public key: `cat ~/.ssh/id_ed25519.pub`
   - Go to GitHub.com → Settings → SSH and GPG keys → New SSH key
   - Paste and save

3. Change remote to SSH:
   ```bash
   git remote set-url origin git@github.com:ajayyyy12/oksna.git
   git push origin main
   ```

---

## 🍓 Step 2: Pull on Raspberry Pi

### Initial Setup on Raspberry Pi

1. **Install Git** (if not already installed):
   ```bash
   sudo apt update
   sudo apt install git -y
   ```

2. **Clone the repository**:
   ```bash
   cd ~
   git clone https://github.com/ajayyyy12/oksna.git
   cd oksna
   ```

3. **Install Python dependencies**:
   ```bash
   # Install pip if not already installed
   sudo apt install python3-pip -y
   
   # Install required packages
   pip3 install -r requirements.txt
   ```

4. **Add the serviceAccountKey.json file**:
   - Copy `serviceAccountKey.json` from your Windows PC to Raspberry Pi
   - You can use:
     - **SCP** (from Windows PowerShell):
       ```powershell
       scp serviceAccountKey.json pi@RASPBERRY_PI_IP:/home/pi/oksna/
       ```
     - **USB drive**: Copy the file to a USB drive and transfer it
     - **Email/Cloud**: Upload to Google Drive/Dropbox and download on Pi
     - **SFTP client**: Use FileZilla or WinSCP

5. **Verify the file is in place**:
   ```bash
   ls -la serviceAccountKey.json
   ```

---

## 🔄 Step 3: Keep Raspberry Pi Updated (Future Updates)

### Easy Update Script
Create a simple update script on Raspberry Pi:

```bash
nano ~/update_oksna.sh
```

Paste this content:
```bash
#!/bin/bash
cd ~/oksna
echo "Pulling latest changes from GitHub..."
git pull origin main
echo "Updating Python packages..."
pip3 install -r requirements.txt --upgrade
echo "Update complete!"
```

Make it executable:
```bash
chmod +x ~/update_oksna.sh
```

**To update in the future, just run:**
```bash
~/update_oksna.sh
```

---

## 📁 Step 4: Project Structure on Raspberry Pi

After cloning, your Raspberry Pi will have:
```
~/oksna/
├── Final guard_ui_2.py          # Main application
├── arduino.py                    # Arduino communication
├── camera detection.py           # Camera detection
├── detection.py                  # Detection logic
├── requirements.txt              # Python dependencies
├── student_images/               # Student photos
├── teacher_images/               # Teacher photos
├── students.csv                  # Student data
├── *.pt                          # Model files
└── serviceAccountKey.json        # (You need to add this manually)
```

---

## 🚀 Step 5: Run the Application

```bash
cd ~/oksna
python3 "Final guard_ui_2.py"
```

---

## 🔧 Troubleshooting

### Issue: "Permission denied" when pushing
- **Solution**: Use Personal Access Token or SSH key (see Step 1)

### Issue: "serviceAccountKey.json not found" on Raspberry Pi
- **Solution**: Make sure you copied the file manually (it's not in GitHub for security)

### Issue: "Module not found" errors
- **Solution**: Run `pip3 install -r requirements.txt` again

### Issue: Camera not detected on Raspberry Pi
- **Solution**: Check camera permissions and hardware connections

---

## 📝 Quick Reference Commands

### On Windows (Push updates):
```bash
git add .
git commit -m "Your update message"
git push origin main
```

### On Raspberry Pi (Pull updates):
```bash
cd ~/oksna
git pull origin main
pip3 install -r requirements.txt --upgrade
```

---

## ✅ Checklist

- [ ] Files pushed to GitHub (excluding serviceAccountKey.json)
- [ ] Repository cloned on Raspberry Pi
- [ ] Python dependencies installed on Raspberry Pi
- [ ] serviceAccountKey.json copied to Raspberry Pi
- [ ] Application tested on Raspberry Pi
- [ ] Update script created (optional but recommended)

---

## 🎯 Next Steps

1. Complete the push from Windows (fix authentication)
2. Clone on Raspberry Pi
3. Transfer serviceAccountKey.json manually
4. Test the application
5. Set up auto-start if needed (optional)

---

**Note**: The `serviceAccountKey.json` file is excluded from GitHub for security. You must manually transfer it to each device (Raspberry Pi, etc.).


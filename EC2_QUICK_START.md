# EC2 Django Server - Quick Start Commands

## How to Start Your Backend (Copy & Paste These)

### Complete Startup (All in One):

```bash
cd /home/ubuntu/django-api
source venv/bin/activate
sudo ./venv/bin/python manage.py runserver 0.0.0.0:80
```

**That's it!** Your API will be at: `http://YOUR_EC2_IP/api/`

---

## If You Get "Port in Use" Error:

```bash
sudo fuser -k 80/tcp
```

Wait 2 seconds, then run the startup commands again.

---

## Run in Background (Keeps Running After You Close):

```bash
cd /home/ubuntu/django-api
source venv/bin/activate
nohup sudo ./venv/bin/python manage.py runserver 0.0.0.0:80 > django.log 2>&1 &
```

Now you can close the terminal - Django keeps running!

---

## Check if Django is Running:

```bash
curl http://localhost/api/
```

If you see JSON response, it's working! ✅

---

## Stop Django:

```bash
sudo pkill -f runserver
```

---

## View Django Logs:

```bash
tail -f django.log
```

Press `Ctrl+C` to exit log view.

---

## Check Current EC2 IP:

```bash
curl http://169.254.169.254/latest/meta-data/public-ipv4
```

This shows your current public IP (vocLabs IPs change often).

---

## Complete Restart Process:

1. **Connect to EC2**:
   - EC2 Console → Instance → Connect → Connect

2. **Copy-paste these 3 lines**:
```bash
cd /home/ubuntu/django-api
source venv/bin/activate
sudo ./venv/bin/python manage.py runserver 0.0.0.0:80
```

3. **Test in browser**: `http://YOUR_IP/api/`

Done! ✅

---

## For Tomorrow's Demo:

**Before presentation (5 minutes early):**

1. Go to EC2 Console
2. Check instance is running
3. Click "Connect"
4. Run these 3 commands:
```bash
cd /home/ubuntu/django-api
source venv/bin/activate
sudo ./venv/bin/python manage.py runserver 0.0.0.0:80
```

5. Test backend: `http://YOUR_IP/api/`
6. Open frontend S3 URL
7. Ready to demo! 🎉

---

## Troubleshooting

**Q: Command not found?**
**A:** Make sure you're in the right directory: `cd /home/ubuntu/django-api`

**Q: Permission denied?**
**A:** Add `sudo` before the command

**Q: Port in use?**
**A:** Run: `sudo fuser -k 80/tcp` then try again

**Q: Module not found?**
**A:** Activate venv: `source venv/bin/activate`

**Q: Database error?**
**A:** Run: `python manage.py migrate`

---

## Current Configuration

**Your EC2 IP**: 98.91.27.45 (check console if different)
**Django runs on**: Port 80
**Database**: SQLite at `/home/ubuntu/django-api/db.sqlite3`
**Virtual Env**: `/home/ubuntu/django-api/venv/`

---

## Save This!

**3 magic commands that always work:**
```bash
cd /home/ubuntu/django-api
source venv/bin/activate
sudo ./venv/bin/python manage.py runserver 0.0.0.0:80
```

**That's all you need to know!** 🚀

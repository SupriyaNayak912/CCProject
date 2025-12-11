# Deploy with 2 AWS Services: S3 + EC2

## Architecture Overview

```
Frontend (React) → S3 Static Website
        ↓ API Calls
Backend (Django) → EC2 Instance
```

**Total Cost**: $0 (with free tier!) or ~$8-10/month after

---

# Part 1: EC2 - Django Backend (30 minutes)

## Step 1: Launch EC2 Instance

1. **Go to EC2 Console**: https://console.aws.amazon.com/ec2/
2. **Click "Launch Instance"**
3. **Name**: `django-api-server`
4. **AMI**: Ubuntu Server 22.04 LTS (Free tier eligible)
5. **Instance Type**: **t2.micro** (Free tier - 1GB RAM)
6. **Key pair**: 
   - Click "Create new key pair"
   - Name: `django-key`
   - Type: RSA
   - Format: `.pem` (Mac/Linux) or `.ppk` (Windows/PuTTY)
   - Download and save it!
7. **Network Settings**:
   - ✅ Allow SSH traffic (port 22)
   - ✅ Allow HTTP traffic (port 80)
   - ✅ Allow HTTPS traffic (port 443)
8. **Storage**: 8 GB (default is fine)
9. **Click "Launch Instance"**

Wait 2 minutes for instance to start.

## Step 2: Get Your Instance IP

1. Click on your instance ID
2. Copy the **Public IPv4 address** (e.g., `54.123.45.67`)
3. Save this - you'll need it!

## Step 3: Connect to EC2

### Windows Users (Using PuTTY):

1. **Download PuTTY**: https://www.putty.org/
2. **Convert .pem to .ppk**:
   - Open PuTTYgen
   - Load your `.pem` file
   - Save private key as `.ppk`
3. **Open PuTTY**:
   - Host: `ubuntu@YOUR_EC2_IP`
   - Port: 22
   - SSH → Auth → Browse to your `.ppk` file
   - Click Open

### Mac/Linux Users:

```bash
# Change key permissions
chmod 400 django-key.pem

# Connect
ssh -i django-key.pem ubuntu@YOUR_EC2_IP
```

### Browser SSH (Easiest):

1. In EC2 Console, select your instance
2. Click **"Connect"** button
3. Choose **"EC2 Instance Connect"**
4. Click **"Connect"**

## Step 4: Setup Server

Once connected via SSH:

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python, Nginx, and tools
sudo apt install python3 python3-pip python3-venv nginx git unzip -y

# Verify
python3 --version
```

## Step 5: Upload Your Django Code

### Option A: Using SCP (Secure Copy)

On your local computer:

```powershell
# First, prepare the package
python prepare_for_lightsail.py

# Upload to EC2
scp -i django-key.pem lightsail_deploy.zip ubuntu@YOUR_EC2_IP:/home/ubuntu/
```

Then on EC2:
```bash
unzip lightsail_deploy.zip
mv lightsail_deploy django-api
cd django-api
```

### Option B: Manual Upload via FileZilla

1. Download FileZilla: https://filezilla-project.org/
2. File → Site Manager → New Site
3. Protocol: SFTP
4. Host: YOUR_EC2_IP
5. Logon Type: Key file
6. User: ubuntu
7. Key file: Browse to your `.pem` file
8. Connect
9. Upload `lightsail_deploy` folder

### Option C: Create files manually (if small)

```bash
# Create project directory
mkdir -p /home/ubuntu/django-api
cd /home/ubuntu/django-api

# You can copy-paste files here
```

## Step 6: Install Dependencies

```bash
cd /home/ubuntu/django-api

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install packages
pip install Django djangorestframework django-cors-headers djangorestframework-simplejwt gunicorn
```

## Step 7: Configure Django

Edit settings:
```bash
nano aies/settings.py
```

Add your EC2 IP to ALLOWED_HOSTS:
```python
ALLOWED_HOSTS = ['YOUR_EC2_IP', 'localhost']
```

Save: `Ctrl+O`, Enter, `Ctrl+X`

## Step 8: Initialize Database

```bash
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser  # Optional
```

## Step 9: Test Django

```bash
python manage.py runserver 0.0.0.0:8000
```

Visit: `http://YOUR_EC2_IP:8000/api/`

If it works, press `Ctrl+C`.

## Step 10: Setup Gunicorn Service

```bash
sudo nano /etc/systemd/system/gunicorn.service
```

Paste:
```ini
[Unit]
Description=Gunicorn for Django
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/home/ubuntu/django-api
ExecStart=/home/ubuntu/django-api/venv/bin/gunicorn \
    --workers 3 \
    --bind 0.0.0.0:8000 \
    aies.wsgi:application

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl start gunicorn
sudo systemctl enable gunicorn
sudo systemctl status gunicorn
```

## Step 11: Configure Nginx

```bash
sudo nano /etc/nginx/sites-available/django
```

Paste:
```nginx
server {
    listen 80;
    server_name YOUR_EC2_IP;

    location /api/ {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    }

    location /admin/ {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
    }
}
```

Replace `YOUR_EC2_IP` with actual IP.

```bash
sudo ln -s /etc/nginx/sites-available/django /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## Step 12: Open Port 8000 in Security Group

1. Go to EC2 Console
2. Select your instance
3. Click **Security** tab
4. Click the security group link
5. **Edit inbound rules**
6. **Add rule**:
   - Type: Custom TCP
   - Port: 8000
   - Source: Anywhere (0.0.0.0/0)
7. **Save rules**

## ✅ Backend Done!

Your API is now at: `http://YOUR_EC2_IP/api/`

---

# Part 2: S3 - React Frontend (15 minutes)

## Step 1: Build React App

On your local computer:

```bash
cd frontend

# Update API URL
# Edit src/main.tsx and change:
# const API_URL = 'http://YOUR_EC2_IP/api'

# Build
npm run build
```

This creates a `dist/` folder.

## Step 2: Create S3 Bucket

1. **Go to S3 Console**: https://console.aws.amazon.com/s3/
2. **Click "Create bucket"**
3. **Bucket name**: `your-assignment-app` (must be globally unique, try: `aies-app-yourname`)
4. **Region**: Same as your EC2 (e.g., us-east-1)
5. **Uncheck** "Block all public access"
6. ✅ Check "I acknowledge..."
7. **Click "Create bucket"**

## Step 3: Enable Static Website Hosting

1. Click on your bucket name
2. Go to **Properties** tab
3. Scroll to **Static website hosting**
4. Click **Edit**
5. Enable: **Enable**
6. Index document: `index.html`
7. Error document: `index.html`
8. **Save changes**
9. Copy the **Bucket website endpoint** (e.g., `http://your-bucket.s3-website-us-east-1.amazonaws.com`)

## Step 4: Add Bucket Policy

1. Go to **Permissions** tab
2. Scroll to **Bucket policy**
3. Click **Edit**
4. Paste this (replace `your-bucket-name`):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::your-bucket-name/*"
        }
    ]
}
```

5. **Save changes**

## Step 5: Upload React Build Files

### Option A: AWS Console (Easy)

1. Go to **Objects** tab
2. Click **Upload**
3. Click **Add files** and **Add folder**
4. Select all files from your `dist/` folder
5. **Important**: Upload files directly, NOT the dist folder itself!
6. Click **Upload**

### Option B: AWS CLI

```bash
cd frontend
aws s3 sync dist/ s3://your-bucket-name/ --acl public-read
```

## Step 6: Update CORS on Backend

SSH to EC2 and edit Django settings:

```bash
nano /home/ubuntu/django-api/aies/settings.py
```

Add your S3 URL to CORS:
```python
CORS_ALLOWED_ORIGINS = [
    'http://your-bucket.s3-website-us-east-1.amazonaws.com',
    'http://localhost:5173',
]
```

Restart Gunicorn:
```bash
sudo systemctl restart gunicorn
```

## ✅ Frontend Done!

Your app is now at: `http://your-bucket.s3-website-us-east-1.amazonaws.com`

---

# Summary

## 2 AWS Services Used:

1. ✅ **Amazon EC2** - Django REST API Backend
2. ✅ **Amazon S3** - React Frontend Static Hosting

## Your Deployed App:

- **Frontend**: `http://your-bucket.s3-website-us-east-1.amazonaws.com`
- **Backend API**: `http://YOUR_EC2_IP/api/`

## Cost Breakdown:

| Service | Free Tier | After Free Tier |
|---------|-----------|-----------------|
| EC2 t2.micro | 750 hrs/month (1 year) | ~$8/month |
| S3 | 5GB storage, 20K requests | ~$0.50/month |
| **Total** | **$0** | **~$8-10/month** |

## For Your Presentation:

**2 AWS Services:**
1. **EC2 (Elastic Compute Cloud)** - Hosts Django backend
2. **S3 (Simple Storage Service)** - Hosts React frontend

**Architecture**: Frontend on S3 makes API calls to Backend on EC2

---

# Troubleshooting

## Can't connect to EC2?
- Check security group allows port 22 (SSH)
- Check key file permissions: `chmod 400 key.pem`
- Use EC2 Instance Connect in browser

## API not accessible?
- Check security group allows ports 80 and 8000
- Check Gunicorn: `sudo systemctl status gunicorn`
- Check Nginx: `sudo systemctl status nginx`

## S3 showing 403 Forbidden?
- Check bucket policy is public
- Check "Block public access" is OFF
- Check files uploaded correctly (not in a subfolder)

## CORS errors?
- Update Django CORS_ALLOWED_ORIGINS with S3 URL
- Restart Gunicorn: `sudo systemctl restart gunicorn`

---

# Update Your App Later

## Update Backend:
```bash
ssh -i key.pem ubuntu@YOUR_EC2_IP
cd /home/ubuntu/django-api
source venv/bin/activate
# Make changes
python manage.py migrate
sudo systemctl restart gunicorn
```

## Update Frontend:
```bash
cd frontend
npm run build
aws s3 sync dist/ s3://your-bucket-name/ --delete
```

Done! 🎉

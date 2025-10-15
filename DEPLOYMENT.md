# Deploying Django REST API to AWS Lambda

## Prerequisites

1. **AWS Account** with appropriate permissions
2. **AWS CLI** installed and configured: `aws configure`
3. **Python virtual environment** activated
4. **Install dependencies**: `pip install -r requirements.txt`

## Step 1: Install and Configure Zappa

```bash
# Already in requirements.txt
pip install zappa
```

## Step 2: Initialize Zappa

```bash
zappa init
```

This will create `zappa_settings.json`. Answer the prompts:
- Environment name: `production` (or `dev`)
- S3 bucket: Create a new one or use existing
- App function: `aies.wsgi.application`

## Step 3: Update Django Settings for Production

Edit `aies/settings.py`:

```python
import os

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'your-secret-key-here')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = os.environ.get('DEBUG', 'False') == 'True'

ALLOWED_HOSTS = [
    'your-api-gateway-url.amazonaws.com',
    'localhost',
    '127.0.0.1',
]

# Database - For Lambda, use RDS or Aurora Serverless
# For simple apps, SQLite works but has limitations
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': '/tmp/db.sqlite3',  # Lambda /tmp is writable
    }
}

# Static files - use S3 for production
STATIC_URL = 'static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# CORS settings for your frontend
CORS_ALLOWED_ORIGINS = [
    "https://your-frontend-domain.com",
    "http://localhost:5173",  # Vite dev server
]
```

## Step 4: Configure Zappa Settings

Edit `zappa_settings.json`:

```json
{
    "production": {
        "app_function": "aies.wsgi.application",
        "aws_region": "us-east-1",
        "profile_name": "default",
        "project_name": "aies-api",
        "runtime": "python3.11",
        "s3_bucket": "your-zappa-deployments-bucket",
        "timeout_seconds": 30,
        "memory_size": 512,
        "environment_variables": {
            "DJANGO_SETTINGS_MODULE": "aies.settings",
            "DEBUG": "False"
        },
        "slim_handler": true,
        "exclude": [
            "*.pyc",
            "__pycache__",
            "tests",
            ".git",
            ".venv",
            "node_modules"
        ],
        "cors": true,
        "binary_support": false
    }
}
```

## Step 5: Deploy to Lambda

```bash
# First deployment
zappa deploy production

# Update existing deployment
zappa update production

# View logs
zappa tail production

# Undeploy (remove everything)
zappa undeploy production
```

## Step 6: Run Django Commands on Lambda

```bash
# Run migrations
zappa manage production migrate

# Create superuser
zappa manage production createsuperuser

# Collect static files (if using S3)
zappa manage production collectstatic
```

## Step 7: Get Your API URL

After deployment, Zappa will provide your API Gateway URL:
```
https://xxxxxxxxxx.execute-api.us-east-1.amazonaws.com/production
```

Update your frontend `API_URL` to this endpoint.

## Important Considerations

### 1. **Database**
- **SQLite on Lambda**: Limited to 512MB in `/tmp`, resets on cold starts
- **Better option**: Use AWS RDS PostgreSQL or MySQL
- **Best option**: Aurora Serverless v2

### 2. **Static Files**
For production, use AWS S3:

```bash
pip install django-storages boto3
```

Add to `settings.py`:
```python
if not DEBUG:
    AWS_STORAGE_BUCKET_NAME = 'your-bucket-name'
    AWS_S3_REGION_NAME = 'us-east-1'
    AWS_S3_CUSTOM_DOMAIN = f'{AWS_STORAGE_BUCKET_NAME}.s3.amazonaws.com'
    STATIC_URL = f'https://{AWS_S3_CUSTOM_DOMAIN}/static/'
    STATICFILES_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
```

### 3. **CORS Configuration**
Make sure your production frontend domain is in `CORS_ALLOWED_ORIGINS`.

### 4. **Cold Starts**
Lambda functions can have cold start delays (1-3 seconds). Keep this in mind for user experience.

### 5. **Cost Optimization**
- Lambda free tier: 1M requests/month
- API Gateway: 1M requests/month
- Monitor CloudWatch for usage

## Troubleshooting

```bash
# Check deployment status
zappa status production

# View recent logs
zappa tail production --since 1h

# Run Django shell on Lambda
zappa manage production shell

# Check certificate issues
zappa certify production --manual

# Rollback to previous version
zappa rollback production -n 1
```

## Alternative: Use RDS Database

1. Create RDS PostgreSQL instance in AWS Console
2. Update `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('DB_NAME'),
        'USER': os.environ.get('DB_USER'),
        'PASSWORD': os.environ.get('DB_PASSWORD'),
        'HOST': os.environ.get('DB_HOST'),
        'PORT': '5432',
    }
}
```

3. Add environment variables to `zappa_settings.json`:

```json
"environment_variables": {
    "DB_NAME": "your_db_name",
    "DB_USER": "your_db_user",
    "DB_PASSWORD": "your_db_password",
    "DB_HOST": "your-rds-endpoint.amazonaws.com"
}
```

## Security Best Practices

1. **Never commit secrets** - Use AWS Secrets Manager or Parameter Store
2. **Use environment variables** for sensitive data
3. **Enable HTTPS only** in production
4. **Set proper ALLOWED_HOSTS**
5. **Use strong SECRET_KEY**
6. **Disable DEBUG** in production

## Monitoring

- **CloudWatch Logs**: Automatic logging from Lambda
- **CloudWatch Metrics**: Monitor invocations, duration, errors
- **X-Ray**: Enable distributed tracing with `"xray_tracing": true` in Zappa settings

## Next Steps

1. Set up custom domain with Route 53
2. Enable CloudFront CDN for API
3. Implement API caching in API Gateway
4. Set up CI/CD with GitHub Actions
5. Configure automated backups for RDS

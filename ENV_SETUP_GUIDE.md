# Environment Configuration Guide

## Overview
This project uses environment variables to manage sensitive configuration data. All sensitive information should be stored in a `.env` file in the project root, which is **never committed to version control**.

## Setup Instructions

### 1. Create `.env` File
Copy the `.env.example` file to create your local `.env` file:

```bash
cp .env.example .env
```

### 2. Fill in Required Environment Variables

#### Django Configuration
```env
# Generate a new SECRET_KEY
SECRET_KEY=your-new-secret-key-here

# Set DEBUG mode (False for production)
DEBUG=True

# Allowed hosts for deployment
ALLOWED_HOSTS=localhost,127.0.0.1
```

**To generate a new SECRET_KEY:**
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

#### Gmail SMTP Configuration
```env
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password-here
```

**Important:** Use an **App Password**, not your Gmail password:
1. Go to [myaccount.google.com](https://myaccount.google.com)
2. Click "Security" in the left sidebar
3. Enable 2-Step Verification (if not already enabled)
4. Go back to Security → App passwords
5. Select "Mail" and "Windows Computer"
6. Copy the 16-character password and paste into `.env`

#### Google OAuth Configuration
```env
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
```

**Get these from Google Cloud Console:**
1. Go to [console.cloud.google.com](https://console.cloud.google.com)
2. Create a new project or select existing one
3. Enable Google+ API
4. Create OAuth 2.0 credentials (Web application)
5. Add authorized redirect URIs: `http://localhost:8000/accounts/google/login/callback/`
6. Copy Client ID and Client Secret

#### Google Meet & Calendar API
```env
GOOGLE_MEET_CREDENTIALS={"type": "service_account", ...}
```

**Get credentials from Google Cloud Console:**
1. Go to Google Cloud Console → Service Accounts
2. Create a new Service Account
3. Create a new JSON key
4. Download the JSON file
5. Convert to single line (remove all newlines except in private_key)
6. Paste entire JSON as the value

## File Structure

```
Our-Portfolio/
├── .env                    ← NEVER COMMIT (created locally)
├── .env.example           ← Template for developers
├── .gitignore             ← Prevents .env from being committed
├── portfolio/
│   └── settings.py        ← Reads from environment variables
└── ... other files
```

## Security Best Practices

### ✅ DO:
- Store all sensitive data in `.env`
- Use strong, unique secrets
- Rotate secrets regularly
- Keep `.env` file locally only
- Use `.env.example` with placeholder values
- Review `.gitignore` to ensure `.env` is ignored

### ❌ DON'T:
- Commit `.env` file to Git
- Share `.env` file via email or chat
- Hardcode secrets in Python files
- Use generic/test passwords in production
- Commit `credentials.json` or API keys
- Store secrets in version control history

## Verification

Check that your `.env` is properly configured:

```bash
# Test Django settings load correctly
python manage.py shell -c "from django.conf import settings; print(f'DEBUG: {settings.DEBUG}')"

# Verify all required env vars are set
python manage.py shell -c "
import os
required_vars = ['SECRET_KEY', 'EMAIL_HOST_USER', 'EMAIL_HOST_PASSWORD']
for var in required_vars:
    value = os.getenv(var)
    print(f'{var}: {\"✓ SET\" if value else \"✗ MISSING\"}')"
```

## Environment Variable Reference

| Variable | Description | Example |
|----------|-------------|---------|
| `SECRET_KEY` | Django secret key | `django-insecure-abc123...` |
| `DEBUG` | Development mode | `True` or `False` |
| `ALLOWED_HOSTS` | Comma-separated hosts | `localhost,127.0.0.1` |
| `EMAIL_HOST_USER` | Gmail address | `your-email@gmail.com` |
| `EMAIL_HOST_PASSWORD` | Gmail app password | `xxxx xxxx xxxx xxxx` |
| `GOOGLE_CLIENT_ID` | Google OAuth client ID | `123456.apps.googleusercontent.com` |
| `GOOGLE_CLIENT_SECRET` | Google OAuth secret | `GOCSPX-abc123...` |
| `GOOGLE_MEET_CREDENTIALS` | Service account JSON | `{"type": "service_account", ...}` |

## Troubleshooting

### Email Not Sending
- Verify `EMAIL_HOST_USER` is correct Gmail address
- Ensure you used App Password, not Gmail password
- Check 2-Step Verification is enabled
- Try disabling "Less secure app access"

### Google OAuth Not Working
- Verify `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET` are correct
- Ensure redirect URI is added to OAuth credentials
- Check that credentials are for Web application, not Desktop

### Google Meet API Issues
- Verify `GOOGLE_MEET_CREDENTIALS` is valid JSON
- Ensure service account has Calendar API enabled
- Check that credentials file is formatted as single line in `.env`

## Production Deployment

For production, use secure environment variable management:
- **Heroku**: Use Config Vars
- **AWS**: Use Secrets Manager or Parameter Store
- **DigitalOcean**: Use App Platform environment variables
- **Self-hosted**: Use systemd environment file or Docker secrets

Never set environment variables in `settings.py` or commit them to Git.

## Further Reading
- [Django Documentation: Using Environment Variables](https://docs.djangoproject.com/en/5.2/topics/settings/)
- [python-dotenv Documentation](https://python-dotenv.readthedocs.io/)
- [OWASP: Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

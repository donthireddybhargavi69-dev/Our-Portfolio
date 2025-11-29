# 🔒 Environment & Security Setup

## Quick Start

### 1. **Copy the example environment file:**
```bash
cp .env.example .env
```

### 2. **Update `.env` with your actual credentials:**
```bash
# Edit .env and fill in:
SECRET_KEY=your-new-secret-key
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
GOOGLE_CLIENT_ID=your-client-id
GOOGLE_CLIENT_SECRET=your-client-secret
```

### 3. **Verify it's working:**
```bash
python manage.py shell -c "from django.conf import settings; print('✓ Settings loaded')"
```

## What's Protected

✅ `.env` - Contains all sensitive data (ignored by Git)
✅ `credentials.json` - Google API credentials (ignored by Git)
✅ `db.sqlite3` - Database with user data (ignored by Git)
✅ Private keys and tokens (ignored by Git)

## ⚠️ Important Security Notes

1. **NEVER commit `.env` file to Git**
   - It's automatically ignored by `.gitignore`
   - If you accidentally commit it, rotate all credentials immediately

2. **Use App Passwords for Gmail**
   - Go to: myaccount.google.com → Security → App passwords
   - Use the 16-character password, not your Gmail password

3. **Keep `.env.example` updated**
   - Add new required variables to `.env.example` with placeholders
   - Other developers will know what variables they need

4. **Credentials hierarchy** (from `.env.example`):
   - Example shows structure and instructions
   - Never shows actual sensitive values
   - Developers know exactly what they need to fill in

## Environment Variables

| Variable | Purpose | Where to Get |
|----------|---------|--------------|
| `SECRET_KEY` | Django encryption key | Generate with Django |
| `DEBUG` | Development mode toggle | Set to `False` for production |
| `EMAIL_HOST_USER` | Gmail sender address | Your Gmail account |
| `EMAIL_HOST_PASSWORD` | Gmail app password | Gmail Security settings |
| `GOOGLE_CLIENT_ID` | Google OAuth | Google Cloud Console |
| `GOOGLE_CLIENT_SECRET` | Google OAuth | Google Cloud Console |
| `GOOGLE_MEET_CREDENTIALS` | API access | Google Cloud Console |

## File Structure

```
Our-Portfolio/
├── .env                    ← LOCAL ONLY (sensitive data)
├── .env.example            ← COMMIT TO GIT (template only)
├── .gitignore              ← Prevents accidental commits
├── credentials.json        ← LOCAL ONLY (ignored)
├── portfolio/
│   └── settings.py         ← Reads from .env
└── ...
```

## Verification Checklist

- [ ] Created `.env` from `.env.example`
- [ ] Added all required environment variables to `.env`
- [ ] Verified `.env` is in `.gitignore`
- [ ] Tested Django can load settings
- [ ] Email configuration works
- [ ] Google OAuth configuration works
- [ ] `.env` is never committed to Git

## Troubleshooting

### Settings not loading?
```bash
python manage.py shell -c "import os; print(os.getenv('SECRET_KEY'))"
```

### Email not working?
- Check `EMAIL_HOST_USER` is correct
- Verify `EMAIL_HOST_PASSWORD` is App Password
- Enable 2-Step Verification on Gmail

### Missing environment variables?
```bash
python manage.py shell << EOF
import os
vars = ['SECRET_KEY', 'EMAIL_HOST_USER', 'GOOGLE_CLIENT_ID']
for v in vars:
    status = "✓" if os.getenv(v) else "✗"
    print(f"{status} {v}")
EOF
```

## For Production Deployment

Do NOT use `.env` file in production. Instead:
- Use managed secrets (AWS Secrets Manager, Heroku Config Vars, etc.)
- Set environment variables through deployment platform
- Never commit production secrets
- Rotate credentials regularly

See `ENV_SETUP_GUIDE.md` for detailed instructions.

---

**Remember**: Environment variables are your first line of defense against security breaches. Keep them safe! 🔐

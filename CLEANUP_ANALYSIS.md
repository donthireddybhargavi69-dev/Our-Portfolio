# File Cleanup Analysis

## 📊 Summary
**Total Files Analyzed**: ~35+ (Python, config, assets)  
**Residual/Test/Extra Files Found**: 7 files  
**Critical Files**: 5 files  
**Safe to Delete**: 6 files

---

## 🔴 RESIDUAL & TEST FILES (Can be Deleted)

### **ROOT LEVEL** - 6 files

#### 1. **debug_calendar_link.py** ❌
- **Type**: Debug/Test Script
- **Purpose**: One-time debugging script to test calendar link extraction
- **Status**: No longer needed (calendar links now working)
- **Size**: ~2KB
- **Recommendation**: **DELETE** - Debugging complete, calendar links verified ✅

#### 2. **debug_google_meet.py** ❌
- **Type**: Debug/Test Script
- **Purpose**: Test Google Meet conference creation via API (found the 400 error issue)
- **Status**: Investigation complete, issue identified and fixed
- **Size**: ~3KB
- **Recommendation**: **DELETE** - Issue resolved with new INSERT method

#### 3. **verify_meeting_links.py** ❌
- **Type**: Verification/Test Script
- **Purpose**: Check database links to verify calendar event storage
- **Status**: Verified meetings stored correctly, script no longer needed
- **Size**: ~1.5KB
- **Recommendation**: **DELETE** - Verification complete ✅

#### 4. **test_google_meet_fix.py** ❌ (Just Created)
- **Type**: Test Script
- **Purpose**: Testing the fixed Google Meet creation method
- **Status**: Temporary test file
- **Size**: ~1KB
- **Recommendation**: **DELETE** - Replace with proper unit tests in `core/tests.py`

#### 5. **test_email.py** ⚠️
- **Type**: Test Script
- **Purpose**: Email functionality testing (not found in current directory)
- **Status**: Referenced in workspace but file missing
- **Recommendation**: **DELETE** if found - Or ignore if already removed

#### 6. **test_meeting_system.py** ⚠️
- **Type**: Test Script
- **Purpose**: Meeting system testing (not found in current directory)
- **Status**: Referenced in workspace but file missing
- **Recommendation**: **DELETE** if found - Or ignore if already removed

---

## 🟡 CORE/SETUP FILES (Conditional Keep)

### **core/ Directory** - 2 files

#### 7. **setup_oauth_manual.py** ⚠️
- **Type**: Setup/Configuration Script
- **Purpose**: Manual OAuth token generation (alternative method)
- **Status**: Only needed if automated setup fails
- **Usage Frequency**: One-time or occasional
- **Recommendation**: **KEEP** BUT document: Use `setup_oauth_token.py` as primary method
  - This is a fallback if the automated approach doesn't work
  - Can move to a `/setup_scripts/` or `/docs/` folder for organization

#### 8. **setup_oauth_token.py** ✅
- **Type**: Setup/Configuration Script
- **Purpose**: Generate OAuth token.pickle for Google Calendar API
- **Status**: **CURRENTLY ACTIVE** - Generates credentials being used
- **Usage Frequency**: One-time initial setup, then rarely
- **Recommendation**: **KEEP** BUT organize:
  - Move to `/setup_scripts/oauth_setup.py`
  - Document in README when this is needed
  - Can be called by management command for automation

---

## 🟢 CRITICAL/REQUIRED FILES (Keep)

### Root Level - Essential Django Files
- ✅ **manage.py** - Django management command runner (REQUIRED)
- ✅ **db.sqlite3** - Database file (REQUIRED for dev, should be in .gitignore)
- ✅ **.env** - Environment variables (CRITICAL - never delete)
- ✅ **.env.example** - Example env file (GOOD for documentation)
- ✅ **.gitignore** - Git ignore rules (REQUIRED)

### Directories - Essential
- ✅ **core/** - Main Django app
- ✅ **portfolio/** - Django project settings
- ✅ **templates/** - HTML templates
- ✅ **static/** - CSS, JS, images
- ✅ **media/** - User uploads
- ✅ **migrations/** - Database migrations

### Configuration Files
- ✅ **portfolio/settings.py** - Django settings (REQUIRED)
- ✅ **portfolio/urls.py** - URL routing (REQUIRED)
- ✅ **portfolio/wsgi.py** - WSGI entry point (REQUIRED)
- ✅ **core/models.py** - Database models (REQUIRED)
- ✅ **core/views.py** - View logic (REQUIRED)
- ✅ **core/urls.py** - App URLs (REQUIRED)

### Google OAuth Files - Semi-Critical
- ⚠️ **core/credentials.json** - OAuth client credentials (REQUIRED for setup, in .gitignore)
- ⚠️ **core/token.pickle** - OAuth token (REQUIRED for runtime, in .gitignore)

---

## 📋 CLEANUP CHECKLIST

### Phase 1: Safe Immediate Deletion
```
[ ] Delete debug_calendar_link.py
[ ] Delete debug_google_meet.py
[ ] Delete verify_meeting_links.py
[ ] Delete test_google_meet_fix.py
```

### Phase 2: Check & Clean
```
[ ] Search for test_email.py - delete if found
[ ] Search for test_meeting_system.py - delete if found
```

### Phase 3: Reorganize (Optional but Recommended)
```
[ ] Create /setup_scripts/ directory
[ ] Move setup_oauth_token.py → /setup_scripts/oauth_setup.py
[ ] Move setup_oauth_manual.py → /setup_scripts/oauth_manual_fallback.py
[ ] Create SETUP.md in /setup_scripts/ documenting when to use each
```

### Phase 4: Documentation
```
[ ] Update README.md with OAuth setup instructions
[ ] Document which setup script is the primary method
[ ] Add notes about .gitignore for secrets files
```

---

## 🏗️ Recommended Project Structure After Cleanup

```
Our-Portfolio/
├── README.md
├── SETUP.md
├── manage.py                    # Django CLI
├── db.sqlite3                   # Dev database (in .gitignore)
├── .env                         # Secrets (in .gitignore)
├── .env.example                 # Template (safe to commit)
├── .gitignore                   # Git ignore rules
│
├── setup_scripts/               # ONE-TIME setup scripts
│   ├── oauth_setup.py          # Primary OAuth method
│   └── oauth_manual_fallback.py # Alternative method
│
├── portfolio/                   # Django project config
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── core/                        # Main Django app
│   ├── models.py
│   ├── views.py
│   ├── views_team.py
│   ├── urls.py
│   ├── admin.py
│   ├── forms.py
│   ├── meeting_utils.py
│   ├── adapters.py
│   ├── context_processors.py
│   ├── apps.py
│   ├── tests.py                # UNIT TESTS HERE
│   ├── credentials.json         # OAuth creds (in .gitignore)
│   ├── token.pickle            # OAuth token (in .gitignore)
│   ├── migrations/
│   ├── fixtures/
│   ├── management/
│   └── templatetags/
│
├── templates/                   # HTML files
├── static/                      # CSS, JS, images
├── staticfiles/                 # Collected statics
└── media/                       # User uploads
```

---

## 🎯 Why Delete These Files?

| File | Reason |
|------|--------|
| debug_*.py | Single-use debugging scripts; issues already identified & fixed |
| verify_*.py | Verification complete; data integrity confirmed |
| test_google_meet_fix.py | Temporary test; should be proper unit test in tests.py |
| test_email.py | File not found; if exists, move tests to core/tests.py |
| test_meeting_system.py | File not found; if exists, move tests to core/tests.py |

---

## ✅ Before Deleting - Final Checks

1. **Commit changes first**
   ```bash
   git add -A
   git commit -m "Clean up debug and test scripts"
   ```

2. **Verify no imports** of these files in main code
   ```bash
   grep -r "debug_calendar_link\|debug_google_meet\|verify_meeting" --include="*.py" core/ portfolio/
   ```

3. **Run tests** to ensure nothing breaks
   ```bash
   python manage.py test
   ```

4. **Then delete** the temporary files

---

## 📌 Summary Table

| File | Type | Keep/Delete | Reason |
|------|------|-----------|--------|
| debug_calendar_link.py | Test | DELETE | Debug complete |
| debug_google_meet.py | Test | DELETE | Investigation done |
| verify_meeting_links.py | Verification | DELETE | Data confirmed |
| test_google_meet_fix.py | Test | DELETE | Temporary |
| setup_oauth_token.py | Setup | KEEP* | Active OAuth script |
| setup_oauth_manual.py | Setup | KEEP* | Fallback method |
| TODO.md | Documentation | KEEP | Project tasks |
| All others | Core/Config | KEEP | Application essential |

**\*Organize into /setup_scripts/ for better structure**


# Troubleshooting Guide

Common issues and their solutions when setting up and running the Project Management System.

## Table of Contents
1. [Docker Issues](#docker-issues)
2. [Database Issues](#database-issues)
3. [Backend Issues](#backend-issues)
4. [Frontend Issues](#frontend-issues)
5. [Network Issues](#network-issues)
6. [Data Issues](#data-issues)

---

## Docker Issues

### Docker is not installed
**Error:** `docker: command not found` or `docker-compose: command not found`

**Solution:**
1. Install Docker Desktop from https://www.docker.com/products/docker-desktop
2. Ensure Docker is running (check system tray/menu bar)
3. Restart terminal after installation

### Port already in use
**Error:** `Bind for 0.0.0.0:3000 failed: port is already allocated`

**Solution:**
```bash
# Find what's using the port (Windows PowerShell)
Get-Process -Id (Get-NetTCPConnection -LocalPort 3000).OwningProcess

# Find what's using the port (macOS/Linux)
lsof -i :3000

# Kill the process or stop the application using that port
# Or change the port in docker-compose.yml
```

### Containers won't start
**Error:** Various Docker errors

**Solution:**
```bash
# Stop all containers
docker-compose down

# Remove all containers and volumes
docker-compose down -v

# Rebuild from scratch
docker-compose up --build
```

### Docker out of disk space
**Error:** `no space left on device`

**Solution:**
```bash
# Clean up Docker
docker system prune -a --volumes

# Then rebuild
docker-compose up --build
```

---

## Database Issues

### Database connection refused
**Error:** `django.db.utils.OperationalError: could not connect to server`

**Solution:**
1. Wait 10-15 seconds for PostgreSQL to fully start
2. Check database is running:
   ```bash
   docker-compose ps
   ```
3. Restart the backend:
   ```bash
   docker-compose restart backend
   ```

### Migration errors
**Error:** `django.db.migrations.exceptions.InconsistentMigrationHistory`

**Solution:**
```bash
# Stop containers
docker-compose down -v

# Remove database volume (THIS WILL DELETE ALL DATA)
docker volume rm voice_postgres_data

# Start fresh
docker-compose up --build
```

### Cannot create database
**Error:** `database "project_management" already exists`

**Solution:**
This is usually fine - Django will use the existing database. If you need a fresh start:
```bash
# Stop containers
docker-compose down -v

# Remove volumes
docker volume prune

# Start again
docker-compose up
```

### Database authentication failed
**Error:** `FATAL: password authentication failed for user "postgres"`

**Solution:**
1. Check `.env` file has correct credentials
2. Default credentials are:
   - DB_USER=postgres
   - DB_PASSWORD=postgres
   - DB_NAME=project_management
3. If changed, update docker-compose.yml to match

---

## Backend Issues

### Module not found errors
**Error:** `ModuleNotFoundError: No module named 'graphene'`

**Solution:**
```bash
# Rebuild backend container
docker-compose build backend

# Or install dependencies manually
docker-compose exec backend pip install -r requirements.txt
```

### Django admin can't be accessed
**Error:** 404 error on /admin/

**Solution:**
1. Create a superuser first:
   ```bash
   docker-compose exec backend python manage.py createsuperuser
   ```
2. Make sure you're accessing http://localhost:8000/admin/
3. Use the credentials you created

### GraphQL playground not showing
**Error:** Blank page or 404 on /graphql/

**Solution:**
1. Check backend is running: http://localhost:8000
2. Try accessing http://localhost:8000/graphql/ (with trailing slash)
3. Check browser console for errors
4. Verify CORS settings in settings.py

### Server won't start
**Error:** Various Django errors

**Solution:**
```bash
# Check logs
docker-compose logs backend

# Common fixes:
# 1. Run migrations
docker-compose exec backend python manage.py migrate

# 2. Collect static files
docker-compose exec backend python manage.py collectstatic --noinput

# 3. Check syntax errors in Python files
docker-compose exec backend python manage.py check
```

---

## Frontend Issues

### npm install fails
**Error:** Various npm errors during build

**Solution:**
```bash
# Clear npm cache and rebuild
docker-compose build --no-cache frontend

# Or manually:
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Blank page in browser
**Error:** White screen or nothing loads

**Solution:**
1. Open browser console (F12)
2. Check for JavaScript errors
3. Common issues:
   - Backend not running (check http://localhost:8000)
   - CORS error (check backend CORS settings)
   - Wrong API URL in apollo/client.ts

### React app won't compile
**Error:** `Failed to compile` in terminal

**Solution:**
1. Check error message in terminal
2. Common issues:
   - Syntax errors in TypeScript files
   - Missing imports
   - Type errors
3. Fix the errors and save - React will auto-reload

### Cannot connect to backend
**Error:** Network errors in browser console

**Solution:**
1. Verify backend is running: http://localhost:8000/graphql/
2. Check CORS settings in backend/config/settings.py
3. Ensure frontend is using correct backend URL in src/apollo/client.ts
4. Clear browser cache and reload

### TypeScript errors
**Error:** Type errors during build

**Solution:**
1. Check the specific error message
2. Ensure all interfaces are properly defined
3. Verify imports are correct
4. If stuck, you can temporarily add `// @ts-ignore` above the line (not recommended for production)

---

## Network Issues

### CORS errors
**Error:** `Access to fetch at 'http://localhost:8000/graphql/' from origin 'http://localhost:3000' has been blocked by CORS policy`

**Solution:**
1. Check backend/config/settings.py has:
   ```python
   CORS_ALLOWED_ORIGINS = [
       "http://localhost:3000",
       "http://127.0.0.1:3000",
   ]
   ```
2. Restart backend container
3. Clear browser cache

### Can't access localhost
**Error:** `This site can't be reached`

**Solution:**
1. Check services are running:
   ```bash
   docker-compose ps
   ```
2. Try 127.0.0.1 instead of localhost
3. Check if ports are actually exposed:
   ```bash
   docker-compose port frontend 3000
   docker-compose port backend 8000
   ```

### GraphQL requests failing
**Error:** 400 or 500 errors in GraphQL requests

**Solution:**
1. Check the query syntax in GraphQL Playground
2. Verify all required variables are provided
3. Check backend logs:
   ```bash
   docker-compose logs backend
   ```
4. Ensure organization header is set correctly

---

## Data Issues

### No data showing in frontend
**Error:** Empty lists, no projects/tasks

**Solution:**
1. Check organization slug is set correctly in header input
2. Create sample data:
   ```bash
   docker-compose exec backend python create_sample_data.py
   ```
3. Try organization slugs: 'tech-innovations' or 'creative-studios'
4. Check browser network tab for API errors

### Sample data script fails
**Error:** Errors when running create_sample_data.py

**Solution:**
```bash
# Clear existing data first
docker-compose exec backend python create_sample_data.py --clear

# If still failing, check database connection
docker-compose exec backend python manage.py shell
>>> from projects.models import Organization
>>> Organization.objects.all()
```

### Can't create new projects/tasks
**Error:** Mutations failing

**Solution:**
1. Check form validation - are all required fields filled?
2. Check browser console for detailed error
3. Verify organization exists with the slug you're using
4. Check backend logs for server errors
5. Test mutation in GraphQL Playground first

### Data not persisting
**Error:** Data disappears after restart

**Solution:**
1. Check if you're using `-v` flag when stopping:
   ```bash
   # This removes volumes (data)
   docker-compose down -v
   
   # Use this instead to keep data
   docker-compose down
   ```
2. Verify volume is created:
   ```bash
   docker volume ls
   ```

---

## Getting Help

### View Logs

**Backend logs:**
```bash
docker-compose logs backend
docker-compose logs backend -f  # Follow mode
```

**Frontend logs:**
```bash
docker-compose logs frontend
docker-compose logs frontend -f  # Follow mode
```

**Database logs:**
```bash
docker-compose logs db
```

**All logs:**
```bash
docker-compose logs
```

### Check Service Status

```bash
docker-compose ps
```

### Access Container Shell

**Backend shell:**
```bash
docker-compose exec backend bash
# Then you can run Python commands, manage.py, etc.
```

**Frontend shell:**
```bash
docker-compose exec frontend sh
# Alpine Linux uses sh instead of bash
```

**Database shell:**
```bash
docker-compose exec db psql -U postgres -d project_management
```

### Reset Everything

If all else fails, complete reset:

```bash
# Stop and remove everything
docker-compose down -v

# Remove dangling images
docker system prune -a

# Remove project volumes
docker volume rm voice_postgres_data

# Rebuild from scratch
docker-compose up --build

# Create sample data
docker-compose exec backend python create_sample_data.py
```

---

## Still Having Issues?

1. **Check the logs** - Most errors are explained in the logs
2. **Search the error message** - Many common errors have solutions online
3. **Verify prerequisites** - Docker, Docker Compose versions
4. **Check file permissions** - Especially on Linux/macOS
5. **Try a different browser** - Sometimes browser-specific issues occur

### System Requirements

- **Docker Desktop**: 4.0 or higher
- **RAM**: 4GB minimum, 8GB recommended
- **Disk Space**: 5GB free space minimum
- **OS**: Windows 10/11, macOS 10.15+, or Linux (Ubuntu 20.04+)

### Useful Commands

```bash
# Restart everything
docker-compose restart

# Rebuild specific service
docker-compose build backend
docker-compose up -d backend

# View real-time logs
docker-compose logs -f

# Execute command in container
docker-compose exec backend python manage.py <command>

# Check Docker disk usage
docker system df
```

---

**Remember:** Most issues are solved by checking the logs and ensuring all services are running properly!

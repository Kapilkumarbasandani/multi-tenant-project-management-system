# Quick Start Guide

This guide will help you get the Project Management System up and running in minutes.

## Prerequisites

- Docker and Docker Compose installed
- Git installed

## Setup (5 minutes)

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Voice
```

### 2. Start with Docker

```bash
docker-compose up --build
```

This will:
- Start PostgreSQL database
- Run Django migrations
- Start the backend server on port 8000
- Start the frontend server on port 3000

### 3. Create Sample Data

Open a new terminal and run:

```bash
docker-compose exec backend python manage.py shell
```

Then paste this code:

```python
from projects.models import Organization, Project, Task

# Create organization
org = Organization.objects.create(
    name="Default Organization",
    slug="default-org",
    contact_email="admin@example.com"
)

# Create a project
project = Project.objects.create(
    organization=org,
    name="Website Redesign",
    description="Redesign company website",
    status="ACTIVE"
)

# Create some tasks
Task.objects.create(
    project=project,
    title="Create wireframes",
    status="DONE",
    priority="HIGH",
    assignee_email="designer@example.com"
)

Task.objects.create(
    project=project,
    title="Develop homepage",
    status="IN_PROGRESS",
    priority="HIGH",
    assignee_email="developer@example.com"
)

Task.objects.create(
    project=project,
    title="Write content",
    status="TODO",
    priority="MEDIUM",
    assignee_email="writer@example.com"
)

print("Sample data created!")
exit()
```

### 4. Access the Application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **GraphQL Playground**: http://localhost:8000/graphql/

### 5. Create Admin User (Optional)

```bash
docker-compose exec backend python manage.py createsuperuser
```

Then access the admin panel at: http://localhost:8000/admin/

## Using the Application

### Set Organization

In the frontend (localhost:3000), you'll see an organization input in the header. Enter: `default-org`

### Create Your First Project

1. Click "New Project" button
2. Fill in the form:
   - Name: "My First Project"
   - Description: "This is a test project"
   - Status: Active
   - Due Date: (any future date)
3. Click "Create Project"

### Add Tasks

1. Click on your newly created project
2. Click "New Task" button
3. Fill in the task details
4. Tasks appear in the Kanban board

### Manage Tasks

- Click on a task to view details
- Add comments to tasks
- Update task status by clicking status buttons
- Drag tasks between columns (future feature)

## GraphQL Playground

Visit http://localhost:8000/graphql/ and try these queries:

### Get all projects:
```graphql
query {
  projects(organizationSlug: "default-org") {
    id
    name
    taskCount
    completionRate
  }
}
```

### Create a task:
```graphql
mutation {
  createTask(
    projectId: "1"
    title: "New Task"
    status: "TODO"
    priority: "HIGH"
  ) {
    task {
      id
      title
    }
  }
}
```

## Troubleshooting

### Frontend can't connect to backend

Make sure the backend is running on port 8000. Check Docker logs:
```bash
docker-compose logs backend
```

### Database connection error

Wait a few seconds for PostgreSQL to fully start, then restart:
```bash
docker-compose restart backend
```

### Port already in use

Stop the conflicting service or change ports in `docker-compose.yml`

### Can't see any data

Make sure you:
1. Created sample data (step 3)
2. Set the organization slug to "default-org"

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore [API_DOCUMENTATION.md](API_DOCUMENTATION.md) for GraphQL API details
- Check [TECHNICAL_SUMMARY.md](TECHNICAL_SUMMARY.md) for architectural decisions

## Stopping the Application

```bash
docker-compose down
```

To remove all data and start fresh:
```bash
docker-compose down -v
```

Enjoy using the Project Management System!

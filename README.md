# Project Management System

A full-stack multi-tenant project management system built with Django, GraphQL, React, and TypeScript.

## 🚀 Features

### Backend
- **Django 4.x** with PostgreSQL database
- **GraphQL API** using Graphene for efficient data fetching
- **Multi-tenancy** with organization-based data isolation
- Complete CRUD operations for Organizations, Projects, Tasks, and Comments
- Project statistics and completion tracking
- Django Admin interface for easy management

### Frontend
- **React 18+** with TypeScript for type safety
- **Apollo Client** for GraphQL integration with optimistic updates
- **TailwindCSS** for modern, responsive design
- Project dashboard with statistics
- Kanban-style task board
- Real-time progress tracking
- Comment system for task collaboration

## 📋 Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 15+ (or Docker)
- Docker & Docker Compose (optional, for containerized setup)

## 🛠️ Installation

### Option 1: Docker Setup (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Voice
   ```

2. **Build and start containers**
   ```bash
   docker-compose up --build
   ```

3. **Access the applications**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - GraphQL Playground: http://localhost:8000/graphql/
   - Admin Panel: http://localhost:8000/admin/

4. **Create a superuser** (in a new terminal)
   ```bash
   docker-compose exec backend python manage.py createsuperuser
   ```

### Option 2: Manual Setup

#### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up PostgreSQL database**
   - Create a database named `project_management`
   - Update database credentials in `.env` file

5. **Create .env file** (copy from .env.example)
   ```bash
   cp .env.example .env
   ```

6. **Run migrations**
   ```bash
   python manage.py migrate
   ```

7. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

8. **Create initial organization** (optional)
   ```bash
   python manage.py shell
   ```
   ```python
   from projects.models import Organization
   Organization.objects.create(
       name="Default Organization",
       slug="default-org",
       contact_email="admin@example.com"
   )
   ```

9. **Start development server**
   ```bash
   python manage.py runserver
   ```

#### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm start
   ```

4. **Access the application**
   - Open http://localhost:3000 in your browser

## 📚 API Documentation

### GraphQL Schema

The API uses GraphQL for all data operations. Access the GraphQL Playground at `http://localhost:8000/graphql/` to explore the schema interactively.

#### Key Queries

**Get All Projects for an Organization**
```graphql
query {
  projects(organizationSlug: "default-org") {
    id
    name
    description
    status
    dueDate
    taskCount
    completedTaskCount
    completionRate
  }
}
```

**Get Project Statistics**
```graphql
query {
  projectStatistics(organizationSlug: "default-org") {
    totalProjects
    activeProjects
    completedProjects
    totalTasks
    completedTasks
    overallCompletionRate
  }
}
```

**Get Tasks for a Project**
```graphql
query {
  tasks(projectId: "1") {
    id
    title
    description
    status
    priority
    assigneeEmail
    dueDate
    commentCount
  }
}
```

#### Key Mutations

**Create a Project**
```graphql
mutation {
  createProject(
    organizationSlug: "default-org"
    name: "New Project"
    description: "Project description"
    status: "ACTIVE"
    dueDate: "2026-12-31"
  ) {
    project {
      id
      name
      status
    }
  }
}
```

**Create a Task**
```graphql
mutation {
  createTask(
    projectId: "1"
    title: "Implement feature"
    description: "Feature description"
    status: "TODO"
    priority: "HIGH"
    assigneeEmail: "developer@example.com"
  ) {
    task {
      id
      title
      status
    }
  }
}
```

**Add a Comment**
```graphql
mutation {
  createTaskComment(
    taskId: "1"
    content: "This is a comment"
    authorEmail: "user@example.com"
  ) {
    comment {
      id
      content
      authorEmail
      createdAt
    }
  }
}
```

### Multi-Tenancy

The system implements organization-based multi-tenancy. Set the organization context using the `X-Organization-Slug` header:

```
X-Organization-Slug: default-org
```

In the frontend, this is automatically handled by Apollo Client using the organization slug from localStorage.

## 🏗️ Project Structure

```
Voice/
├── backend/
│   ├── config/              # Django settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── projects/            # Main app
│   │   ├── models.py        # Data models
│   │   ├── schema.py        # GraphQL schema
│   │   ├── admin.py         # Admin configuration
│   │   ├── middleware.py    # Multi-tenancy middleware
│   │   └── tests.py         # Unit tests
│   ├── manage.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── apollo/          # Apollo Client setup
│   │   ├── components/      # React components
│   │   │   ├── Layout.tsx
│   │   │   ├── ProjectCard.tsx
│   │   │   ├── ProjectForm.tsx
│   │   │   ├── TaskCard.tsx
│   │   │   └── TaskForm.tsx
│   │   ├── pages/           # Page components
│   │   │   ├── Dashboard.tsx
│   │   │   ├── ProjectDetail.tsx
│   │   │   └── TaskDetail.tsx
│   │   ├── graphql/         # GraphQL queries/mutations
│   │   ├── types/           # TypeScript interfaces
│   │   ├── App.tsx
│   │   └── index.tsx
│   ├── package.json
│   ├── tailwind.config.js
│   └── Dockerfile
└── docker-compose.yml
```

## 🧪 Testing

### Backend Tests

Run Django tests:
```bash
cd backend
python manage.py test
```

### Frontend Tests

Run React tests:
```bash
cd frontend
npm test
```

## 🎨 UI Components

### Dashboard
- Statistics overview (total projects, active projects, tasks, completion rate)
- Project cards with progress bars
- Filter by project status
- Create/edit/delete projects

### Project Detail
- Kanban-style board with 4 columns (TODO, IN_PROGRESS, DONE, BLOCKED)
- Task cards with status, priority, assignee
- Create/edit/delete tasks
- Visual progress tracking

### Task Detail
- Full task information
- Quick status updates
- Comment thread
- Task metadata (priority, assignee, due date)

## 🔑 Key Technical Decisions

### Backend Architecture
- **GraphQL over REST**: More flexible data fetching, reduces over-fetching
- **Graphene-Django**: Seamless integration with Django ORM
- **Multi-tenancy via Middleware**: Clean separation of organization data
- **PostgreSQL**: Robust relational database with excellent Django support

### Frontend Architecture
- **Apollo Client**: Powerful caching, optimistic updates, error handling
- **TypeScript**: Type safety reduces bugs, improves developer experience
- **TailwindCSS**: Rapid UI development with utility classes
- **Component-based**: Reusable, maintainable code structure

## 🚧 Future Improvements

### High Priority
- [ ] User authentication and authorization
- [ ] Role-based access control (RBAC)
- [ ] Real-time updates using GraphQL subscriptions
- [ ] File attachments for tasks
- [ ] Advanced filtering and search

### Medium Priority
- [ ] Drag-and-drop task reordering
- [ ] Task dependencies and subtasks
- [ ] Email notifications
- [ ] Activity timeline
- [ ] Export data (CSV, PDF)

### Nice to Have
- [ ] Mobile app (React Native)
- [ ] Gantt chart view
- [ ] Time tracking
- [ ] Integration with third-party tools (Slack, GitHub)
- [ ] Advanced analytics and reporting

## 📝 Environment Variables

### Backend (.env)
```
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=project_management
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
```

### Frontend
No environment variables required for development. The API URL is set in `apollo/client.ts`.

## 🐛 Common Issues & Solutions

### Issue: Database connection error
**Solution**: Ensure PostgreSQL is running and credentials in `.env` are correct

### Issue: CORS errors in frontend
**Solution**: Check that backend CORS settings include `http://localhost:3000`

### Issue: GraphQL queries fail
**Solution**: Verify organization slug is set correctly in the frontend header

### Issue: Migrations conflict
**Solution**: Delete database and migration files, then run `makemigrations` and `migrate` again

## 📄 License

This project is developed as a technical assessment.

## 👥 Author

Developed as part of a Software Engineer screening task.

## 🙏 Acknowledgments

- Django and Graphene communities
- React and Apollo Client teams
- TailwindCSS for excellent utility-first CSS framework

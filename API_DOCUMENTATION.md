# API Documentation

## GraphQL Endpoint

Base URL: `http://localhost:8000/graphql/`

All requests should include the organization context header:
```
X-Organization-Slug: <organization-slug>
```

## Schema Overview

### Types

#### Organization
```graphql
type Organization {
  id: ID!
  name: String!
  slug: String!
  contactEmail: String!
  createdAt: DateTime!
  updatedAt: DateTime!
}
```

#### Project
```graphql
type Project {
  id: ID!
  name: String!
  description: String!
  status: String!  # ACTIVE, COMPLETED, ON_HOLD, ARCHIVED
  dueDate: Date
  taskCount: Int!
  completedTaskCount: Int!
  completionRate: Float!
  createdAt: DateTime!
  updatedAt: DateTime!
  organization: Organization!
}
```

#### Task
```graphql
type Task {
  id: ID!
  title: String!
  description: String!
  status: String!  # TODO, IN_PROGRESS, DONE, BLOCKED
  priority: String!  # LOW, MEDIUM, HIGH, URGENT
  assigneeEmail: String!
  dueDate: DateTime
  commentCount: Int!
  createdAt: DateTime!
  updatedAt: DateTime!
  project: Project!
}
```

#### TaskComment
```graphql
type TaskComment {
  id: ID!
  content: String!
  authorEmail: String!
  createdAt: DateTime!
  updatedAt: DateTime!
  task: Task!
}
```

#### ProjectStatistics
```graphql
type ProjectStatistics {
  totalProjects: Int!
  activeProjects: Int!
  completedProjects: Int!
  totalTasks: Int!
  completedTasks: Int!
  overallCompletionRate: Float!
}
```

---

## Queries

### Get Organizations
```graphql
query GetOrganizations {
  organizations {
    id
    name
    slug
    contactEmail
    createdAt
  }
}
```

### Get Single Organization
```graphql
query GetOrganization($slug: String!) {
  organization(slug: $slug) {
    id
    name
    slug
    contactEmail
    createdAt
  }
}
```

### Get Projects
```graphql
query GetProjects($organizationSlug: String!, $status: String) {
  projects(organizationSlug: $organizationSlug, status: $status) {
    id
    name
    description
    status
    dueDate
    taskCount
    completedTaskCount
    completionRate
    createdAt
  }
}
```

**Parameters:**
- `organizationSlug` (required): The slug of the organization
- `status` (optional): Filter by status (ACTIVE, COMPLETED, ON_HOLD, ARCHIVED)

### Get Single Project
```graphql
query GetProject($id: ID!) {
  project(id: $id) {
    id
    name
    description
    status
    dueDate
    taskCount
    completedTaskCount
    completionRate
    organization {
      id
      name
      slug
    }
  }
}
```

### Get Tasks
```graphql
query GetTasks($projectId: ID, $status: String, $assigneeEmail: String) {
  tasks(projectId: $projectId, status: $status, assigneeEmail: $assigneeEmail) {
    id
    title
    description
    status
    priority
    assigneeEmail
    dueDate
    commentCount
    createdAt
  }
}
```

**Parameters:**
- `projectId` (optional): Filter by project
- `status` (optional): Filter by status
- `assigneeEmail` (optional): Filter by assignee

### Get Single Task
```graphql
query GetTask($id: ID!) {
  task(id: $id) {
    id
    title
    description
    status
    priority
    assigneeEmail
    dueDate
    commentCount
    project {
      id
      name
    }
  }
}
```

### Get Task Comments
```graphql
query GetTaskComments($taskId: ID!) {
  taskComments(taskId: $taskId) {
    id
    content
    authorEmail
    createdAt
  }
}
```

### Get Project Statistics
```graphql
query GetProjectStatistics($organizationSlug: String!) {
  projectStatistics(organizationSlug: $organizationSlug) {
    totalProjects
    activeProjects
    completedProjects
    totalTasks
    completedTasks
    overallCompletionRate
  }
}
```

---

## Mutations

### Create Organization
```graphql
mutation CreateOrganization($name: String!, $contactEmail: String!) {
  createOrganization(name: $name, contactEmail: $contactEmail) {
    organization {
      id
      name
      slug
      contactEmail
    }
  }
}
```

### Create Project
```graphql
mutation CreateProject(
  $organizationSlug: String!
  $name: String!
  $description: String
  $status: String
  $dueDate: Date
) {
  createProject(
    organizationSlug: $organizationSlug
    name: $name
    description: $description
    status: $status
    dueDate: $dueDate
  ) {
    project {
      id
      name
      description
      status
      dueDate
    }
  }
}
```

### Update Project
```graphql
mutation UpdateProject(
  $id: ID!
  $name: String
  $description: String
  $status: String
  $dueDate: Date
) {
  updateProject(
    id: $id
    name: $name
    description: $description
    status: $status
    dueDate: $dueDate
  ) {
    project {
      id
      name
      description
      status
      dueDate
    }
  }
}
```

### Delete Project
```graphql
mutation DeleteProject($id: ID!) {
  deleteProject(id: $id) {
    success
  }
}
```

### Create Task
```graphql
mutation CreateTask(
  $projectId: ID!
  $title: String!
  $description: String
  $status: String
  $priority: String
  $assigneeEmail: String
  $dueDate: DateTime
) {
  createTask(
    projectId: $projectId
    title: $title
    description: $description
    status: $status
    priority: $priority
    assigneeEmail: $assigneeEmail
    dueDate: $dueDate
  ) {
    task {
      id
      title
      status
      priority
    }
  }
}
```

### Update Task
```graphql
mutation UpdateTask(
  $id: ID!
  $title: String
  $description: String
  $status: String
  $priority: String
  $assigneeEmail: String
  $dueDate: DateTime
) {
  updateTask(
    id: $id
    title: $title
    description: $description
    status: $status
    priority: $priority
    assigneeEmail: $assigneeEmail
    dueDate: $dueDate
  ) {
    task {
      id
      title
      status
    }
  }
}
```

### Delete Task
```graphql
mutation DeleteTask($id: ID!) {
  deleteTask(id: $id) {
    success
  }
}
```

### Create Task Comment
```graphql
mutation CreateTaskComment(
  $taskId: ID!
  $content: String!
  $authorEmail: String!
) {
  createTaskComment(
    taskId: $taskId
    content: $content
    authorEmail: $authorEmail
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

### Update Task Comment
```graphql
mutation UpdateTaskComment($id: ID!, $content: String!) {
  updateTaskComment(id: $id, content: $content) {
    comment {
      id
      content
      updatedAt
    }
  }
}
```

### Delete Task Comment
```graphql
mutation DeleteTaskComment($id: ID!) {
  deleteTaskComment(id: $id) {
    success
  }
}
```

---

## Example Usage

### Complete Workflow Example

1. **Create an Organization**
```graphql
mutation {
  createOrganization(
    name: "Acme Corp"
    contactEmail: "admin@acme.com"
  ) {
    organization {
      id
      slug
    }
  }
}
```

2. **Create a Project**
```graphql
mutation {
  createProject(
    organizationSlug: "acme-corp"
    name: "Website Redesign"
    description: "Redesign company website"
    status: "ACTIVE"
    dueDate: "2026-06-30"
  ) {
    project {
      id
    }
  }
}
```

3. **Create Tasks**
```graphql
mutation {
  createTask(
    projectId: "1"
    title: "Design mockups"
    status: "IN_PROGRESS"
    priority: "HIGH"
    assigneeEmail: "designer@acme.com"
  ) {
    task {
      id
    }
  }
}
```

4. **Add Comments**
```graphql
mutation {
  createTaskComment(
    taskId: "1"
    content: "Mockups look great!"
    authorEmail: "manager@acme.com"
  ) {
    comment {
      id
    }
  }
}
```

5. **Get Project Statistics**
```graphql
query {
  projectStatistics(organizationSlug: "acme-corp") {
    totalProjects
    activeProjects
    totalTasks
    completedTasks
    overallCompletionRate
  }
}
```

---

## Error Handling

All mutations may return errors in the standard GraphQL format:

```json
{
  "errors": [
    {
      "message": "Organization not found",
      "locations": [...],
      "path": [...]
    }
  ]
}
```

Common error messages:
- "Organization not found"
- "Project not found"
- "Task not found"
- "Comment not found"
- Validation errors for required fields

---

## Rate Limiting

Currently no rate limiting is implemented. For production use, consider implementing rate limiting at the API gateway level.

## Authentication

The current implementation uses organization slugs for multi-tenancy. For production:
- Implement JWT authentication
- Add user roles and permissions
- Enforce organization membership checks

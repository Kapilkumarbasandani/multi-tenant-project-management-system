import graphene
from graphene_django import DjangoObjectType
from django.db.models import Q
from .models import Organization, Project, Task, TaskComment
from .middleware import get_current_organization


# GraphQL Types
class OrganizationType(DjangoObjectType):
    class Meta:
        model = Organization
        fields = '__all__'


class ProjectType(DjangoObjectType):
    task_count = graphene.Int()
    completed_task_count = graphene.Int()
    completion_rate = graphene.Float()
    
    class Meta:
        model = Project
        fields = '__all__'
    
    def resolve_task_count(self, info):
        return self.task_count
    
    def resolve_completed_task_count(self, info):
        return self.completed_task_count
    
    def resolve_completion_rate(self, info):
        return self.completion_rate


class TaskType(DjangoObjectType):
    comment_count = graphene.Int()
    
    class Meta:
        model = Task
        fields = '__all__'
    
    def resolve_comment_count(self, info):
        return self.comment_count


class TaskCommentType(DjangoObjectType):
    class Meta:
        model = TaskComment
        fields = '__all__'


# Statistics Type
class ProjectStatisticsType(graphene.ObjectType):
    total_projects = graphene.Int()
    active_projects = graphene.Int()
    completed_projects = graphene.Int()
    total_tasks = graphene.Int()
    completed_tasks = graphene.Int()
    overall_completion_rate = graphene.Float()


# Query
class Query(graphene.ObjectType):
    # Organization queries
    organizations = graphene.List(OrganizationType)
    organization = graphene.Field(OrganizationType, slug=graphene.String(required=True))
    
    # Project queries
    projects = graphene.List(
        ProjectType,
        organization_slug=graphene.String(required=True),
        status=graphene.String()
    )
    project = graphene.Field(ProjectType, id=graphene.ID(required=True))
    
    # Task queries
    tasks = graphene.List(
        TaskType,
        project_id=graphene.ID(),
        status=graphene.String(),
        assignee_email=graphene.String()
    )
    task = graphene.Field(TaskType, id=graphene.ID(required=True))
    
    # Comment queries
    task_comments = graphene.List(TaskCommentType, task_id=graphene.ID(required=True))
    
    # Statistics
    project_statistics = graphene.Field(
        ProjectStatisticsType,
        organization_slug=graphene.String(required=True)
    )
    
    def resolve_organizations(self, info):
        return Organization.objects.all()
    
    def resolve_organization(self, info, slug):
        try:
            return Organization.objects.get(slug=slug)
        except Organization.DoesNotExist:
            return None
    
    def resolve_projects(self, info, organization_slug, status=None):
        try:
            organization = Organization.objects.get(slug=organization_slug)
            projects = Project.objects.filter(organization=organization)
            
            if status:
                projects = projects.filter(status=status)
            
            return projects
        except Organization.DoesNotExist:
            return []
    
    def resolve_project(self, info, id):
        try:
            return Project.objects.get(pk=id)
        except Project.DoesNotExist:
            return None
    
    def resolve_tasks(self, info, project_id=None, status=None, assignee_email=None):
        tasks = Task.objects.all()
        
        if project_id:
            tasks = tasks.filter(project_id=project_id)
        
        if status:
            tasks = tasks.filter(status=status)
        
        if assignee_email:
            tasks = tasks.filter(assignee_email=assignee_email)
        
        return tasks
    
    def resolve_task(self, info, id):
        try:
            return Task.objects.get(pk=id)
        except Task.DoesNotExist:
            return None
    
    def resolve_task_comments(self, info, task_id):
        return TaskComment.objects.filter(task_id=task_id)
    
    def resolve_project_statistics(self, info, organization_slug):
        try:
            organization = Organization.objects.get(slug=organization_slug)
            projects = Project.objects.filter(organization=organization)
            
            total_projects = projects.count()
            active_projects = projects.filter(status='ACTIVE').count()
            completed_projects = projects.filter(status='COMPLETED').count()
            
            all_tasks = Task.objects.filter(project__organization=organization)
            total_tasks = all_tasks.count()
            completed_tasks = all_tasks.filter(status='DONE').count()
            
            overall_completion_rate = 0
            if total_tasks > 0:
                overall_completion_rate = (completed_tasks / total_tasks) * 100
            
            return ProjectStatisticsType(
                total_projects=total_projects,
                active_projects=active_projects,
                completed_projects=completed_projects,
                total_tasks=total_tasks,
                completed_tasks=completed_tasks,
                overall_completion_rate=overall_completion_rate
            )
        except Organization.DoesNotExist:
            return None


# Mutations
class CreateOrganization(graphene.Mutation):
    class Arguments:
        name = graphene.String(required=True)
        contact_email = graphene.String(required=True)
    
    organization = graphene.Field(OrganizationType)
    
    def mutate(self, info, name, contact_email):
        organization = Organization(name=name, contact_email=contact_email)
        organization.save()
        return CreateOrganization(organization=organization)


class CreateProject(graphene.Mutation):
    class Arguments:
        organization_slug = graphene.String(required=True)
        name = graphene.String(required=True)
        description = graphene.String()
        status = graphene.String()
        due_date = graphene.Date()
    
    project = graphene.Field(ProjectType)
    
    def mutate(self, info, organization_slug, name, description=None, status=None, due_date=None):
        try:
            organization = Organization.objects.get(slug=organization_slug)
            project = Project(
                organization=organization,
                name=name,
                description=description or '',
                status=status or 'ACTIVE',
                due_date=due_date
            )
            project.save()
            return CreateProject(project=project)
        except Organization.DoesNotExist:
            raise Exception('Organization not found')


class UpdateProject(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        name = graphene.String()
        description = graphene.String()
        status = graphene.String()
        due_date = graphene.Date()
    
    project = graphene.Field(ProjectType)
    
    def mutate(self, info, id, name=None, description=None, status=None, due_date=None):
        try:
            project = Project.objects.get(pk=id)
            
            if name is not None:
                project.name = name
            if description is not None:
                project.description = description
            if status is not None:
                project.status = status
            if due_date is not None:
                project.due_date = due_date
            
            project.save()
            return UpdateProject(project=project)
        except Project.DoesNotExist:
            raise Exception('Project not found')


class DeleteProject(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
    
    success = graphene.Boolean()
    
    def mutate(self, info, id):
        try:
            project = Project.objects.get(pk=id)
            project.delete()
            return DeleteProject(success=True)
        except Project.DoesNotExist:
            return DeleteProject(success=False)


class CreateTask(graphene.Mutation):
    class Arguments:
        project_id = graphene.ID(required=True)
        title = graphene.String(required=True)
        description = graphene.String()
        status = graphene.String()
        priority = graphene.String()
        assignee_email = graphene.String()
        due_date = graphene.DateTime()
    
    task = graphene.Field(TaskType)
    
    def mutate(self, info, project_id, title, description=None, status=None, 
               priority=None, assignee_email=None, due_date=None):
        try:
            project = Project.objects.get(pk=project_id)
            task = Task(
                project=project,
                title=title,
                description=description or '',
                status=status or 'TODO',
                priority=priority or 'MEDIUM',
                assignee_email=assignee_email or '',
                due_date=due_date
            )
            task.save()
            return CreateTask(task=task)
        except Project.DoesNotExist:
            raise Exception('Project not found')


class UpdateTask(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        title = graphene.String()
        description = graphene.String()
        status = graphene.String()
        priority = graphene.String()
        assignee_email = graphene.String()
        due_date = graphene.DateTime()
    
    task = graphene.Field(TaskType)
    
    def mutate(self, info, id, title=None, description=None, status=None, 
               priority=None, assignee_email=None, due_date=None):
        try:
            task = Task.objects.get(pk=id)
            
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            if status is not None:
                task.status = status
            if priority is not None:
                task.priority = priority
            if assignee_email is not None:
                task.assignee_email = assignee_email
            if due_date is not None:
                task.due_date = due_date
            
            task.save()
            return UpdateTask(task=task)
        except Task.DoesNotExist:
            raise Exception('Task not found')


class DeleteTask(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
    
    success = graphene.Boolean()
    
    def mutate(self, info, id):
        try:
            task = Task.objects.get(pk=id)
            task.delete()
            return DeleteTask(success=True)
        except Task.DoesNotExist:
            return DeleteTask(success=False)


class CreateTaskComment(graphene.Mutation):
    class Arguments:
        task_id = graphene.ID(required=True)
        content = graphene.String(required=True)
        author_email = graphene.String(required=True)
    
    comment = graphene.Field(TaskCommentType)
    
    def mutate(self, info, task_id, content, author_email):
        try:
            task = Task.objects.get(pk=task_id)
            comment = TaskComment(
                task=task,
                content=content,
                author_email=author_email
            )
            comment.save()
            return CreateTaskComment(comment=comment)
        except Task.DoesNotExist:
            raise Exception('Task not found')


class UpdateTaskComment(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
        content = graphene.String(required=True)
    
    comment = graphene.Field(TaskCommentType)
    
    def mutate(self, info, id, content):
        try:
            comment = TaskComment.objects.get(pk=id)
            comment.content = content
            comment.save()
            return UpdateTaskComment(comment=comment)
        except TaskComment.DoesNotExist:
            raise Exception('Comment not found')


class DeleteTaskComment(graphene.Mutation):
    class Arguments:
        id = graphene.ID(required=True)
    
    success = graphene.Boolean()
    
    def mutate(self, info, id):
        try:
            comment = TaskComment.objects.get(pk=id)
            comment.delete()
            return DeleteTaskComment(success=True)
        except TaskComment.DoesNotExist:
            return DeleteTaskComment(success=False)


class Mutation(graphene.ObjectType):
    # Organization mutations
    create_organization = CreateOrganization.Field()
    
    # Project mutations
    create_project = CreateProject.Field()
    update_project = UpdateProject.Field()
    delete_project = DeleteProject.Field()
    
    # Task mutations
    create_task = CreateTask.Field()
    update_task = UpdateTask.Field()
    delete_task = DeleteTask.Field()
    
    # Comment mutations
    create_task_comment = CreateTaskComment.Field()
    update_task_comment = UpdateTaskComment.Field()
    delete_task_comment = DeleteTaskComment.Field()


# Schema
schema = graphene.Schema(query=Query, mutation=Mutation)

from django.test import TestCase
from .models import Organization, Project, Task, TaskComment


class OrganizationModelTest(TestCase):
    def setUp(self):
        self.org = Organization.objects.create(
            name="Test Organization",
            contact_email="test@example.com"
        )
    
    def test_organization_creation(self):
        self.assertEqual(self.org.name, "Test Organization")
        self.assertEqual(self.org.slug, "test-organization")
        self.assertEqual(self.org.contact_email, "test@example.com")
    
    def test_organization_str(self):
        self.assertEqual(str(self.org), "Test Organization")


class ProjectModelTest(TestCase):
    def setUp(self):
        self.org = Organization.objects.create(
            name="Test Org",
            contact_email="test@example.com"
        )
        self.project = Project.objects.create(
            organization=self.org,
            name="Test Project",
            status="ACTIVE"
        )
    
    def test_project_creation(self):
        self.assertEqual(self.project.name, "Test Project")
        self.assertEqual(self.project.status, "ACTIVE")
        self.assertEqual(self.project.organization, self.org)
    
    def test_task_count(self):
        self.assertEqual(self.project.task_count, 0)
        
        Task.objects.create(
            project=self.project,
            title="Task 1",
            status="TODO"
        )
        
        self.assertEqual(self.project.task_count, 1)
    
    def test_completion_rate(self):
        Task.objects.create(project=self.project, title="Task 1", status="TODO")
        Task.objects.create(project=self.project, title="Task 2", status="DONE")
        Task.objects.create(project=self.project, title="Task 3", status="DONE")
        
        self.assertEqual(self.project.completion_rate, 66.66666666666666)


class TaskModelTest(TestCase):
    def setUp(self):
        self.org = Organization.objects.create(
            name="Test Org",
            contact_email="test@example.com"
        )
        self.project = Project.objects.create(
            organization=self.org,
            name="Test Project"
        )
        self.task = Task.objects.create(
            project=self.project,
            title="Test Task",
            status="TODO"
        )
    
    def test_task_creation(self):
        self.assertEqual(self.task.title, "Test Task")
        self.assertEqual(self.task.status, "TODO")
        self.assertEqual(self.task.project, self.project)
    
    def test_comment_count(self):
        self.assertEqual(self.task.comment_count, 0)
        
        TaskComment.objects.create(
            task=self.task,
            content="Test comment",
            author_email="author@example.com"
        )
        
        self.assertEqual(self.task.comment_count, 1)

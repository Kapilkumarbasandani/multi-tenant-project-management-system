#!/usr/bin/env python
"""
Sample data creation script for Project Management System
Run this after starting the Django server to populate with demo data
"""

import os
import sys
import django

# Setup Django environment
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from projects.models import Organization, Project, Task, TaskComment
from datetime import datetime, timedelta


def create_sample_data():
    """Create comprehensive sample data for demonstration"""
    
    print("🚀 Creating sample data...")
    
    # Create organizations
    print("\n📋 Creating organizations...")
    org1 = Organization.objects.create(
        name="Tech Innovations Inc",
        slug="tech-innovations",
        contact_email="admin@techinnovations.com"
    )
    
    org2 = Organization.objects.create(
        name="Creative Studios",
        slug="creative-studios",
        contact_email="info@creativestudios.com"
    )
    
    print(f"✓ Created {Organization.objects.count()} organizations")
    
    # Create projects for org1
    print("\n📁 Creating projects...")
    project1 = Project.objects.create(
        organization=org1,
        name="E-Commerce Platform",
        description="Build a modern e-commerce platform with React and Django",
        status="ACTIVE",
        due_date=datetime.now().date() + timedelta(days=90)
    )
    
    project2 = Project.objects.create(
        organization=org1,
        name="Mobile App Development",
        description="Develop iOS and Android mobile applications",
        status="ACTIVE",
        due_date=datetime.now().date() + timedelta(days=120)
    )
    
    project3 = Project.objects.create(
        organization=org1,
        name="Website Redesign",
        description="Modernize company website with new branding",
        status="COMPLETED",
        due_date=datetime.now().date() - timedelta(days=10)
    )
    
    # Create projects for org2
    project4 = Project.objects.create(
        organization=org2,
        name="Marketing Campaign",
        description="Q1 2026 marketing campaign planning and execution",
        status="ACTIVE",
        due_date=datetime.now().date() + timedelta(days=60)
    )
    
    print(f"✓ Created {Project.objects.count()} projects")
    
    # Create tasks for E-Commerce Platform
    print("\n✅ Creating tasks...")
    
    # E-Commerce Platform tasks
    task1 = Task.objects.create(
        project=project1,
        title="Set up project repository",
        description="Initialize Git repository and set up CI/CD pipeline",
        status="DONE",
        priority="HIGH",
        assignee_email="john@techinnovations.com"
    )
    
    task2 = Task.objects.create(
        project=project1,
        title="Design database schema",
        description="Create ERD for products, orders, users, and payments",
        status="DONE",
        priority="HIGH",
        assignee_email="sarah@techinnovations.com"
    )
    
    task3 = Task.objects.create(
        project=project1,
        title="Implement user authentication",
        description="JWT-based authentication with social login options",
        status="IN_PROGRESS",
        priority="URGENT",
        assignee_email="mike@techinnovations.com",
        due_date=datetime.now() + timedelta(days=7)
    )
    
    task4 = Task.objects.create(
        project=project1,
        title="Build product catalog UI",
        description="Create responsive product listing and detail pages",
        status="IN_PROGRESS",
        priority="HIGH",
        assignee_email="emily@techinnovations.com",
        due_date=datetime.now() + timedelta(days=14)
    )
    
    task5 = Task.objects.create(
        project=project1,
        title="Integrate payment gateway",
        description="Set up Stripe payment processing",
        status="TODO",
        priority="HIGH",
        assignee_email="david@techinnovations.com"
    )
    
    task6 = Task.objects.create(
        project=project1,
        title="Write API documentation",
        description="Document all REST and GraphQL endpoints",
        status="TODO",
        priority="MEDIUM",
        assignee_email="lisa@techinnovations.com"
    )
    
    # Mobile App Development tasks
    task7 = Task.objects.create(
        project=project2,
        title="Choose tech stack",
        description="Decide between React Native, Flutter, or native development",
        status="DONE",
        priority="URGENT",
        assignee_email="alex@techinnovations.com"
    )
    
    task8 = Task.objects.create(
        project=project2,
        title="Design app mockups",
        description="Create high-fidelity mockups for all screens",
        status="IN_PROGRESS",
        priority="HIGH",
        assignee_email="sarah@techinnovations.com",
        due_date=datetime.now() + timedelta(days=10)
    )
    
    task9 = Task.objects.create(
        project=project2,
        title="Set up development environment",
        description="Configure Xcode, Android Studio, and emulators",
        status="TODO",
        priority="HIGH",
        assignee_email="mike@techinnovations.com"
    )
    
    # Website Redesign tasks (completed project)
    task10 = Task.objects.create(
        project=project3,
        title="Gather requirements",
        description="Meet with stakeholders to collect requirements",
        status="DONE",
        priority="HIGH",
        assignee_email="emily@techinnovations.com"
    )
    
    task11 = Task.objects.create(
        project=project3,
        title="Create new design",
        description="Design new homepage and landing pages",
        status="DONE",
        priority="HIGH",
        assignee_email="sarah@techinnovations.com"
    )
    
    task12 = Task.objects.create(
        project=project3,
        title="Implement responsive design",
        description="Code new design with mobile-first approach",
        status="DONE",
        priority="HIGH",
        assignee_email="john@techinnovations.com"
    )
    
    # Marketing Campaign tasks
    task13 = Task.objects.create(
        project=project4,
        title="Define target audience",
        description="Research and identify primary target demographics",
        status="DONE",
        priority="HIGH",
        assignee_email="jennifer@creativestudios.com"
    )
    
    task14 = Task.objects.create(
        project=project4,
        title="Create campaign assets",
        description="Design banners, social media posts, and email templates",
        status="IN_PROGRESS",
        priority="HIGH",
        assignee_email="robert@creativestudios.com",
        due_date=datetime.now() + timedelta(days=20)
    )
    
    task15 = Task.objects.create(
        project=project4,
        title="Schedule social media posts",
        description="Plan and schedule posts across all platforms",
        status="TODO",
        priority="MEDIUM",
        assignee_email="jennifer@creativestudios.com"
    )
    
    print(f"✓ Created {Task.objects.count()} tasks")
    
    # Create comments
    print("\n💬 Creating comments...")
    
    TaskComment.objects.create(
        task=task3,
        content="Started working on the authentication module. Planning to use Django REST Framework with JWT.",
        author_email="mike@techinnovations.com"
    )
    
    TaskComment.objects.create(
        task=task3,
        content="Great! Make sure to include refresh token functionality as well.",
        author_email="john@techinnovations.com"
    )
    
    TaskComment.objects.create(
        task=task4,
        content="First draft of the product catalog is ready for review. Check the staging environment.",
        author_email="emily@techinnovations.com"
    )
    
    TaskComment.objects.create(
        task=task4,
        content="Looks amazing! Just a few minor tweaks needed on mobile layout.",
        author_email="sarah@techinnovations.com"
    )
    
    TaskComment.objects.create(
        task=task8,
        content="Completed mockups for onboarding flow and main dashboard. Feedback welcome!",
        author_email="sarah@techinnovations.com"
    )
    
    TaskComment.objects.create(
        task=task14,
        content="Initial designs ready. Waiting for brand guidelines approval.",
        author_email="robert@creativestudios.com"
    )
    
    print(f"✓ Created {TaskComment.objects.count()} comments")
    
    # Print summary
    print("\n" + "="*50)
    print("✨ Sample data created successfully!")
    print("="*50)
    print(f"\n📊 Summary:")
    print(f"  • Organizations: {Organization.objects.count()}")
    print(f"  • Projects: {Project.objects.count()}")
    print(f"  • Tasks: {Task.objects.count()}")
    print(f"  • Comments: {TaskComment.objects.count()}")
    
    print(f"\n🏢 Organizations:")
    for org in Organization.objects.all():
        print(f"  • {org.name} (slug: {org.slug})")
    
    print(f"\n📁 Projects:")
    for project in Project.objects.all():
        print(f"  • {project.name} - {project.status} ({project.task_count} tasks, {project.completion_rate:.0f}% complete)")
    
    print(f"\n🎉 You can now use the application with sample data!")
    print(f"   Frontend: http://localhost:3000")
    print(f"   Backend: http://localhost:8000")
    print(f"   GraphQL: http://localhost:8000/graphql/")
    print(f"\n💡 Use organization slugs: 'tech-innovations' or 'creative-studios'")


if __name__ == '__main__':
    # Clear existing data
    if '--clear' in sys.argv:
        print("🗑️  Clearing existing data...")
        TaskComment.objects.all().delete()
        Task.objects.all().delete()
        Project.objects.all().delete()
        Organization.objects.all().delete()
        print("✓ Data cleared\n")
    
    create_sample_data()

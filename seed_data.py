import os
import django
import random
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from projects.models import Student, Supervisor, Project, ProjectTask

def seed_data():
    print("Seeding data...")
    
    # Create Supervisors
    supervisors = []
    deps = ["Computer Science", "Information Technology", "Software Engineering"]
    for i in range(1, 4):
        sup = Supervisor.objects.get_or_create(
            name=f"Dr. Supervisor {i}",
            department=random.choice(deps)
        )[0]
        supervisors.append(sup)

    # Create Students
    students = []
    for i in range(1, 6):
        stu = Student.objects.get_or_create(
            name=f"Student {i}",
            student_id=f"TP00000{i}",
            email=f"student{i}@example.com"
        )[0]
        students.append(stu)

    # Create Projects
    titles = [
        "AI for Healthcare",
        "Blockchain Voting System",
        "IoT Smart Home",
        "Machine Learning in Finance",
        "Web-based ERP System"
    ]
    
    for i, title in enumerate(titles):
        prj = Project.objects.get_or_create(
            title=title,
            description=f"Description for {title}",
            student=students[i % len(students)],
            supervisor=supervisors[i % len(supervisors)],
            status=random.choice(['DRAFT', 'IN_PROGRESS', 'COMPLETED'])
        )[0]
        
        # Create Tasks
        for j in range(1, 4):
            ProjectTask.objects.create(
                project=prj,
                description=f"Task {j} for {title}",
                due_date=date.today() + timedelta(days=j*7),
                is_completed=random.choice([True, False])
            )

    print("Data seeded successfully!")

if __name__ == "__main__":
    seed_data()

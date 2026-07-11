from pathlib import Path

HOME = Path.home()
PROJECTS = HOME / "Developer" / "Projects" / "Active"


class ProjectManager:

    def create_project(self):
        print("\nCreate New Project")
        print("-" * 30)

        name = input("Project Name: ").strip()

        if not name:
            print("Project name cannot be empty.")
            return

        project_path = PROJECTS / name

        if project_path.exists():
            print("Project already exists.")
            return

        project_path.mkdir(parents=True)

        (project_path / "src").mkdir()
        (project_path / "docs").mkdir()
        (project_path / "tests").mkdir()

        (project_path / "README.md").touch()
        (project_path / ".gitignore").touch()

        print(f"\nProject created successfully!")
        print(project_path)
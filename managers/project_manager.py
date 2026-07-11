from pathlib import Path


class ProjectManager:
    """
    Handles all operations related to projects.
    """

    def __init__(self):
        # User's home directory
        self.home = Path.home()

        # Folder where active projects will be stored
        self.projects_path = (
            self.home /
            "Developer" /
            "Projects" /
            "Active"
        )

        # Ensure the Active folder exists
        self.projects_path.mkdir(parents=True, exist_ok=True)

    def create_project(self):
        """
        Creates a new project folder.
        """

        print("\n========== Create New Project ==========\n")

        project_name = input("Project Name : ").strip()

        # Validation 1
        if project_name == "":
            print("\n❌ Project name cannot be empty.\n")
            return

        project_folder = self.projects_path / project_name

        # Validation 2
        if project_folder.exists():
            print("\n❌ Project already exists.\n")
            return

        # Create the folder
        project_folder.mkdir()

        print("\n✅ Project Created Successfully!\n")
        print(f"Location : {project_folder}\n")
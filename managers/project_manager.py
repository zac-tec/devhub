from pathlib import Path


class ProjectManager:
    """
    Handles all project related operations.
    """

    def __init__(self):

        self.home = Path.home()

        self.projects_path = (
            self.home /
            "Developer" /
            "Projects" /
            "Active"
        )

        self.projects_path.mkdir(
            parents=True,
            exist_ok=True
        )

    # -----------------------------------------

    def create_project(self):

        print("\n========== Create New Project ==========\n")

        project_name = input("Project Name : ").strip()

        if project_name == "":

            print("\nProject name cannot be empty.\n")
            return

        project_folder = self.projects_path / project_name

        if project_folder.exists():

            print("\nProject already exists.\n")
            return

        project_folder.mkdir()

        print("\nProject Created Successfully!\n")
        print(project_folder)

    # -----------------------------------------

    def list_projects(self):

        print("\n========== Active Projects ==========\n")

        projects = []

        for item in self.projects_path.iterdir():

            if item.is_dir():

                projects.append(item.name)

        if len(projects) == 0:

            print("No Projects Found.\n")
            return

        projects.sort()

        for index, project in enumerate(projects, start=1):

            print(f"{index}. {project}")

        print(f"\nTotal Projects : {len(projects)}\n")
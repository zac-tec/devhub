from pathlib import Path


class TemplateManager:

    def create_template(self, project_path: Path, template: str):

        if template == "python":
            self.python_template(project_path)

        elif template == "flask":
            self.flask_template(project_path)

        elif template == "web":
            self.web_template(project_path)

        elif template == "raspberrypi":
            self.raspberrypi_template(project_path)

        elif template == "arduino":
            self.arduino_template(project_path)

        else:
            print("Unknown template.")

    # ----------------------------

    def python_template(self, project_path):

        (project_path / "src").mkdir()
        (project_path / "tests").mkdir()
        (project_path / "docs").mkdir()

        (project_path / "README.md").touch()
        (project_path / "requirements.txt").touch()
        (project_path / ".gitignore").touch()

    # ----------------------------

    def flask_template(self, project_path):

        (project_path / "templates").mkdir()
        (project_path / "static").mkdir()

        (project_path / "app.py").touch()
        (project_path / "README.md").touch()
        (project_path / "requirements.txt").touch()

    # ----------------------------

    def web_template(self, project_path):

        (project_path / "css").mkdir()
        (project_path / "js").mkdir()
        (project_path / "images").mkdir()

        (project_path / "index.html").touch()
        (project_path / "README.md").touch()

    # ----------------------------

    def raspberrypi_template(self, project_path):

        (project_path / "src").mkdir()
        (project_path / "gpio").mkdir()

        (project_path / "config.py").touch()
        (project_path / "README.md").touch()

    # ----------------------------

    def arduino_template(self, project_path):

        (project_path / "src").mkdir()
        (project_path / "libraries").mkdir()

        (project_path / "README.md").touch()
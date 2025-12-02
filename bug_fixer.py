import yaml
from .smart_assistant import SmartCodeAssistant
from .repo_manager import RepoManager
from .test_runner import TestRunner

class BugFixAgent:
    def __init__(self):
        config = yaml.safe_load(open("config.yaml"))
        self.repo_path = config["repo_path"]
        self.assistant = SmartCodeAssistant(model_name=config["assistant_model"])

    def run(self):
        print("Running project tests...")
        test_output = TestRunner.run_tests(self.repo_path)

        if "FAILED" not in test_output:
            print("Everything looks good — no failures detected.")
            return

        print("Failures detected. Analyzing...")

        files = RepoManager.read_python_files(self.repo_path)

        for file_path, code in files.items():
            patch = self.assistant.generate_fix_patch(code, test_output)
            RepoManager.apply_patch(file_path, patch)
            print(f"Patch added to: {file_path}")

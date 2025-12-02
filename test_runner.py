import subprocess

class TestRunner:
    @staticmethod
    def run_tests(repo_path):
        result = subprocess.run(
            ["pytest", repo_path],
            capture_output=True,
            text=True
        )
        return result.stdout

import os

class RepoManager:
    @staticmethod
    def read_python_files(path):
        files = {}
        for root, _, filenames in os.walk(path):
            for f in filenames:
                if f.endswith(".py"):
                    full = os.path.join(root, f)
                    with open(full, "r") as fh:
                        files[full] = fh.read()
        return files

    @staticmethod
    def apply_patch(file_path, patch):
        with open(file_path, "a") as fh:
            fh.write("\n# PATCH APPLIED BELOW\n" + patch)

import time
import hashlib
import os
import zlib
class CommitTreeCommand():
    def __init__(self,treeSha,commitSha,commitMessage):
        self.treeSha = treeSha
        self.commitSha = commitSha
        self.commitMessage = commitMessage

    def execute(self):
            timestamp = int(time.time())
            # Build commit content
            commit_content = (
                f"tree {self.treeSha}\n"
                f"parent {self.commitSha}\n"
                f"author Abhishek Udiya <abhishekudiya09@gmail.com> {timestamp} +0000\n"
                f"committer Abhishek Udiya <abhishekudiya09@gmail.com> {timestamp} +0000\n\n"
                f"{self.commitMessage}\n"
            ).encode("utf-8")

            # Header
            header = f"commit {len(commit_content)}\0".encode("utf-8")

            # Full commit data
            data = header + commit_content
            sha1_hex = hashlib.sha1(data).hexdigest()
            folder = sha1_hex[:2]
            filename = sha1_hex[2:]

            obj_dir = os.path.join(os.getcwd(), ".git", "objects", folder)
            obj_path = os.path.join(obj_dir, filename)

            if not os.path.exists(obj_path):
                os.makedirs(obj_dir, exist_ok=True)
                compressed = zlib.compress(data)
                with open(obj_path, "wb") as f:
                    f.write(compressed)

            print(sha1_hex)
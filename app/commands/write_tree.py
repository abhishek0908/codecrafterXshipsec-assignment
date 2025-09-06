import os
import hashlib
import zlib
import stat

class WriteTreeCommand:
    def __init__(self):
        pass

    def createBlob(self, path):
        with open(path, "rb") as f:
            file_data = f.read()
        header = f"blob {len(file_data)}\0".encode()
        blob = header + file_data
        sha1_hex = hashlib.sha1(blob).hexdigest()

        folder, filename = sha1_hex[:2], sha1_hex[2:]
        obj_dir = os.path.join(".git", "objects", folder)
        obj_path = os.path.join(obj_dir, filename)

        if not os.path.exists(obj_path):
            os.makedirs(obj_dir, exist_ok=True)
            with open(obj_path, "wb") as f:
                f.write(zlib.compress(blob))

        return sha1_hex

    def execute(self):
        def recursive_create_tree(base_path):
            entries = []

            for name in os.listdir(base_path):
                if name == ".git" or name == "__pycache__":
                    continue
                full_path = os.path.join(base_path, name)

                if os.path.isdir(full_path):
                    sha = recursive_create_tree(full_path)
                    if sha:  # only add if not empty
                        entries.append(("40000", name, sha))

                else:
                    sha = self.createBlob(full_path)
                    entries.append(("100644", name, sha))

            if not entries:
                return None

            # Git requires entries sorted by filename bytes
            entries.sort(key=lambda e: e[1].encode())

            # Build tree content
            tree_content = b""
            for mode, name, sha in entries:
                sha_bytes = bytes.fromhex(sha)
                tree_content += f"{mode} {name}".encode() + b"\0" + sha_bytes

            header = f"tree {len(tree_content)}".encode() + b"\0"
            store = header + tree_content

            sha1_hex = hashlib.sha1(store).hexdigest()
            folder, filename = sha1_hex[:2], sha1_hex[2:]
            obj_dir = os.path.join(".git", "objects", folder)
            obj_path = os.path.join(obj_dir, filename)

            if not os.path.exists(obj_path):
                os.makedirs(obj_dir, exist_ok=True)
                with open(obj_path, "wb") as f:
                    f.write(zlib.compress(store))

            return sha1_hex

        root_sha = recursive_create_tree(os.getcwd())
        print(root_sha)

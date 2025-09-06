import os
import hashlib
import zlib

class WriteTreeCommand:
    def __init__(self):
        pass

    def createBlob(self, currentPath):
        with open(currentPath, "rb") as f:
            file_data = f.read()
        # Blob object format
        header = f"blob {len(file_data)}\0".encode()
        blob = header + file_data
        sha1_hex = hashlib.sha1(blob).hexdigest()

        folder = sha1_hex[:2]
        filename = sha1_hex[2:]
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
            for dir_content in os.listdir(base_path):
                if dir_content == ".git":
                    continue
                full_path = os.path.join(base_path, dir_content)

                if os.path.isdir(full_path):
                    sha_value = recursive_create_tree(full_path)
                    if sha_value:  # only add if not empty
                        entries.append(("40000", os.path.basename(full_path), sha_value))
                else:
                    sha_value = self.createBlob(full_path)
                    entries.append(("100644", os.path.basename(full_path), sha_value))

            if not entries:
                return None

            # Build tree content
            tree_content = b""
            for mode, basename, sha in entries:
                sha_bytes = bytes.fromhex(sha)
                tree_content += f"{mode} {basename}".encode() + b"\0" + sha_bytes

            # Add tree header
            header = f"tree {len(tree_content)}".encode() + b"\0"
            store = header + tree_content

            sha1_hex = hashlib.sha1(store).hexdigest()
            folder = sha1_hex[:2]
            filename = sha1_hex[2:]
            obj_dir = os.path.join(".git", "objects", folder)
            obj_path = os.path.join(obj_dir, filename)

            if not os.path.exists(obj_path):
                os.makedirs(obj_dir, exist_ok=True)
                with open(obj_path, "wb") as f:
                    f.write(zlib.compress(store))

            return sha1_hex

        sha1_hex = recursive_create_tree(os.getcwd())
        print(sha1_hex)
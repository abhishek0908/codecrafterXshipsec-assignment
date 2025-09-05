import os
import zlib
import hashlib

class HashCreateCommand:
    def __init__(self,flag,filePath):
        self.flag =  flag
        self.filePath = filePath

    def execute(self):
        if not os.path.isfile(self.filePath):
            print(f"File not found: {self.filePath}")
            return

        # 2) read file
        with open(self.filePath, "rb") as f:
            file_data = f.read()
        # Blob 
        header = f"blob {len(file_data)}\0".encode("utf-8")
        blob = header + file_data

        # 4) calculate hash of blon
        sha1_hex = hashlib.sha1(blob).hexdigest()
        print(sha1_hex)

        # flag if write is present
        if self.flag == 'w':
            folder = sha1_hex[:2]
            filename = sha1_hex[2:]

            obj_dir = os.path.join(os.getcwd(), ".git", "objects",folder)
            obj_path = os.path.join(obj_dir, filename)

            if os.path.exists(obj_path):
                print(f"Object already exists: {obj_path}")
                return sha1_hex

            os.makedirs(obj_dir, exist_ok=True)

            compressed = zlib.compress(blob)
            with open(obj_path, "wb") as f:
                f.write(compressed)

            print(f"Object written to: {obj_path}")

        return sha1_hex

        
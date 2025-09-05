import os
import zlib
class CatFileCommand:
    def __init__(self,flag,commitSHA):
        self.flag =  flag
        self.commitSHA = commitSHA

    def execute(self):
        if self.flag == "-p":
            folder = self.commitSHA[0:2]
            file = self.commitSHA[2:]
            
            complete_path = os.path.join(os.getcwd(), ".git", "objects",folder,file)
            # print(complete_path)
            if not os.path.exists(complete_path):
                raise FileNotFoundError(f"Git object not found: {complete_path}")
            
            with open(complete_path, "rb") as f:
                compressed_data = f.read()
                decompressed_data = zlib.decompress(compressed_data)

            header, content = decompressed_data.split(b"\x00", 1)

            print(content.decode("utf-8", errors="replace"),end="")
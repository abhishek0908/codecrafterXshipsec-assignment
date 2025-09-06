import os
import zlib
import hashlib

class TreeReadCommand:
    def __init__(self,flag,hashValue):
        self.flag =  flag
        self.hashValue = hashValue

    def execute(self):
        folder = self.hashValue[0:2]
        file =self.hashValue[2:]
        filePath = os.path.join(os.getcwd(), ".git", "objects", folder,file)
        if not os.path.isfile(filePath):
            print(f"File not found: {filePath}")
            return

        with open(filePath, "rb") as f:
            compressed_data = f.read()
            raw_data = zlib.decompress(compressed_data)
        header, body = raw_data.split(b"\0", 1)

        i = 0
        while i < len(body):
            mode_end = body.find(b" ", i)
            mode = body[i:mode_end].decode()

            name_end = body.find(b"\0", mode_end)
            filename = body[mode_end+1:name_end].decode()

            sha_start = name_end + 1
            i = sha_start + 20  

            print(filename) 
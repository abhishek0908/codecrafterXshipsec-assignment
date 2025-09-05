import sys
import os
from app.commands.cat_file import CatFileCommand
from app.commands.hash_object import HashCreateCommand
def main():
    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!", file=sys.stderr)

    # Uncomment this block to pass the first stage
    #
    command = sys.argv[1]
    if command == "init":
        os.mkdir(".git")
        os.mkdir(".git/objects")
        os.mkdir(".git/refs")
        with open(".git/HEAD", "w") as f:
            f.write("ref: refs/heads/main\n")
        print("Initialized git directory")
    elif command == "cat-file":
        handleCatFileCommand()
    elif command == "hash-objects":
        handleCreateHashObject()
    else:
        raise RuntimeError(f"Unknown command #{command}")
def handleCatFileCommand():
    flag = sys.argv[2]
    commitHash = sys.argv[3]
    command = CatFileCommand(flag,commitHash)
    command.execute()

def handleCreateHashObject():
    lenOfArgv = len(sys.argv)
    flag = None
    filePath = None
    if(lenOfArgv>3):
        flag = sys.argv[2]
        filePath = sys.argv[3]
    else:
        filePath = sys.argv[2]
    print(flag,filePath)

    hash_create = HashCreateCommand(flag,filePath)
    hash_create.execute()
if __name__ == "__main__":
    main()

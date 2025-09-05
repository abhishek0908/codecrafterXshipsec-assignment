import sys
import os
from app.commands.cat_file import CatFileCommand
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
        print(command)
    else:
        raise RuntimeError(f"Unknown command #{command}")
def handleCatFileCommand():
    flag = sys.argv[2]
    commitHash = sys.argv[3]
    command = CatFileCommand(flag,commitHash)
    command.execute()
if __name__ == "__main__":
    main()

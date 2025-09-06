import sys
import os
from app.commands.cat_file import CatFileCommand
from app.commands.hash_object import HashCreateCommand
from app.commands.read_tree import TreeReadCommand
from app.commands.write_tree import WriteTreeCommand
from app.commands.commit_tree import CommitTreeCommand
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
    elif command == "hash-object":
        handleCreateHashObject()
    elif command == 'ls-tree':
        handleTreeRead()
    elif command == 'write-tree':
        handleWriteTree()
        pass
    elif command == 'commit-tree':
        handleCommitTree()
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
    hash_create = HashCreateCommand(flag,filePath)
    hash_create.execute()

def handleTreeRead():
    flag = None
    hashValue = None
    lenOfArgv = len(sys.argv)
    if(lenOfArgv>3):
        flag = sys.argv[2]
        hashValue = sys.argv[3]
    else:
        hashValue = sys.argv[2]
    read_tree = TreeReadCommand(flag,hashValue)
    read_tree.execute()

def handleWriteTree():
    write_tree = WriteTreeCommand()
    write_tree.execute()

def handleCommitTree():
    treeSha = sys.argv[2]
    commitSha = sys.argv[4]
    commitMessage = sys.argv[6]
    print(treeSha,commitSha,commitMessage)
    commit_tree = CommitTreeCommand(treeSha,commitSha,commitMessage)
    commit_tree.execute()
if __name__ == "__main__":
    main()

# This file is made to test the Usage of GitHub Actions from the Repo itself
import sys

def verify(g="2"):
    return "2" == g

if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] else "2"
    assert verify(arg)
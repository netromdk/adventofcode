import sys

def run(func):
  if len(sys.argv) < 2:
    print(f"Usage: {sys.argv[0]} <path to file>")
    exit(1)

  path = sys.argv[1]

  try:
    file_handle = open(path)
  except Exception as ex:
    print(ex)
    exit(2)

  func(file_handle)

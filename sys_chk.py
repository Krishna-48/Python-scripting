import os

os.name
os.getcwd()
os.listdir(".")
os.getlogin()
import os

print("--- System Intelligence Report ---")

# 1. Print current working directory
current_directory = os.getcwd()
print(f"📍 Current Working Directory: {current_directory}")

# 2. Print files in the current folder
files_list = os.listdir('.')
print(f"📁 Files in this directory: {files_list}")

# 3. Print current username
try:
    username = os.getlogin()
    print(f"👤 Current System User: {username}")
except OSError:
    # WSL environments sometimes block getlogin(), so we look up the environment variable as a fallback
    print(f"👤 Current System User: {os.environ.get('USER')}")



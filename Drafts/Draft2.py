import os

path0 = os.path.join(os.path.join(os.environ.get('USERPROFILE')),"desktop","text.txt")
path1 = r"C:\Users\anas0"


with open (path0,"w",encoding="utf-8") as f:
    for i in os.listdir(path1):
        full_path = os.path.join(path1,i)
        files_size = os.path.getsize(full_path)*0.000001
        f.write(f"{i} {files_size}MB\n")
        












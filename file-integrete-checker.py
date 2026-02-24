# file intergrety checker 
import hashlib

def file_hash(filename):
    h = hashlib.md5()
    with open(filename, "rb") as f:
        while chunk := f.read(4096):
            h.update(chunk)
    return h.hexdigest()

file1 = input("Enter the file path: ")
print("Hash:", file_hash(file1))
              
#                 _________Permissions________
# Programmatically, permissions are most often represented by binary numbers (bits). In systems like Linux (and similarly in Windows), permissions are divided into:
#(1)Read: Allows data to be read
#(2)Write: Allows data modification
#(3)Execute: Allows the file to be played.

# To perform any operation on permissions, we need these two libraries:
# os : To interact with the operating system (change permissions).
# stat: To decode the numbers sent by the system (to understand whether the file is read or write-to)



# A: Checking:
# Before your code attempts to write to a file, it must check if it has "permission". We use os.access().
# The transactions we use:
    # os.R_OK: Reading permission.
    # os.W_OK: Write permission.
    # os.X_OK: Implementation permission.
import os

file_path = "study_plan.txt"

if os.access(file_path, os.W_OK):
    print("نعم، الكود يملك صلاحية الكتابة.")
else:
    print("خطأ: الملف محمي أو 'للقراءة فقط'.")






#B: Getting Stats:
file_info = os.stat("my_code.py")
print(file_info.st_mode) # سيطبع رقماً مثل 33206


#C: Changing/chmod:
# Here we use the popular os.chmod() function. Let's assume you want to protect your file from modification (make it Read-only):
import os
import stat

# جعل الملف للقراءة فقط
os.chmod("important_file.py", stat.S_IREAD)


# Here we connect this lesson to the try and except lesson you asked about earlier. When you try to open a file you don't have permissions for, Python will give you an error called PermissionError.
try:
    with open("system_file.sys", "w") as f:
        f.write("test")
except PermissionError:
    print("فشلت العملية: لا تملك صلاحيات المسؤول (Admin) لتعديل هذا الملف.")










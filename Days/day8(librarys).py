# 1\ os library

# We use this librarys to interact whith the operating system (Windows, Mac, Linux).
# it is what tells the program where it is now and what is around it .

#os.getcwd() : short for "Get current Working Directory", it tells you where the secript is located now. 
#os.listdir(): it displays a list of all files and folders located in a specific location
#os.mkdir(): to creat a new folder programmatically
#os.path.exists(): It is the answer to one question: "Does this path (whether it is a file or a folder) actually exist on the computer or not?"
#os.environ(): It is a large "dictionary" containing system information.
#os.chmod(path,mode):A software function that asks the operating system to change the "rules for handling" a specific file.
    # path: The file path (ex:"data.txt")
    # mode: The new numerical value of the permissions (this is where stat comes in).





import os

# أولاً: اسأل بايثون "أين نحن؟"
current_location = os.getcwd()
print("نحن الآن نبرمج في: " + current_location)

# ثانياً: اسأل "هل يوجد ملف اسمه data.txt في هذا المكان؟"
if os.path.exists("data.txt"):
    print("نعم، الملف بجانبي تماماً.")
else:
    print("لا، الملف غير موجود في هذا المجلد.")


#2\ shutil  library

# while os is concerned whith information, shutil (short for shel utility) is concerned whith heavy file operations. 

#shutil.copy(): to copy a file from one location to another.
#shutil.move(): to move a file (or rename it).
#shutel.rmtree(): to delete en entire folder whith everything in it.

import os
import shutil

source_folder = "Downloads/"
destination_folder = "Images/"

# التأكد من وجود مجلد الوجهة
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# الدوران على كل الملفات في المجلد
for filename in os.listdir(source_folder):
    if filename.endswith(".jpg") or filename.endswith(".png"):
        shutil.move(os.path.join(source_folder, filename), os.path.join(destination_folder, filename))
        print(f"Moved: {filename}")

#3\ math library 
#(For advanced calculations)
# Imagine you want to calculate the square root of a number; instead of writing a complex algorithm, we use "math":
import math

number = 25
result = math.sqrt(number)
print(f"the square root of {number} is {result}")    



#4\ random library
#This library is very useful in games or when randomly selecting items from a list.

import random

# اختيار رقم عشوائي بين 1 و 10
secret_number = random.randint(1, 10)

# اختيار عنصر عشوائي من قائمة
friends = ["أحمد", "سارة", "محمد", "ليلى"]
chosen_one = random.choice(friends)

print(f"الرقم السري: {secret_number}")
print(f"الشخص المختار: {chosen_one}")



#5\ datetime library
# To deal with time and date

from datetime import datetime

now = datetime.now()
print(now.year)       # سيطبع السنة الحالية
print(now.strftime("%d/%m/%Y"))  # سيطبع التاريخ بتنسيق: يوم/شهر/سنة


#6\ time library
# This library is more closely tied to the operating system and the computer. It is a purely technical tool that deals with time as numbers.

import time

print(time.time())   # سيطبع رقم طويل يمثل الثواني (مثل 1711984352.12)
time.sleep(3)        # سيوقف البرنامج لمدة 3 ثوانٍ



#7\ stat library:
import os
import stat

# 1. تحديد مسار الملف
file_path = "science_summary.txt"

# 2. تطبيق الحماية (Read-only)
os.chmod(file_path, stat.S_IREAD)

print("تم قفل الملف، يمكنك القراءة فقط الآن!")

# 3. تجربة الكتابة (ستفشل وتظهر خطأ)
try:
    with open(file_path, "w") as f:
        f.write("تعديل جديد")
except IOError:
    print("فشلت المحاولة: الملف محمي برمجياً!")

# stat.S_IREAD	===  القراءة فقط (Owner Read)
# stat.S_IWRITE	=== السماح بالكتابة (Owner Write)
# stat.S_IEXEC	=== السماح بالتنفيذ كبرنامج (Owner Execute)
# S_IRWXU	=== التحكم الكامل: قراءة + كتابة + تنفيذ










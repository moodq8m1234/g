import os
import arabic_reshaper
from bidi.algorithm import get_display

path = r"C:\Users\anas0\Desktop\test"

for root, dirs, files in os.walk(path):
    print( get_display(arabic_reshaper.reshape(f"المجلد الحالي: {root} ")))
    print(get_display(arabic_reshaper.reshape(f"المجلدات الفرعية: {dirs}")))
    print(get_display(arabic_reshaper.reshape(f"الملفات: {files}")))
    print("-" * 20)





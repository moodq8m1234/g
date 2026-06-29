#1

# all_games = []

# print("\n\t1.to enter\n\t2.to print all list\n\t3.to print a specific game\n\t4.to Exit")
# while True:
#     user_input1 = int(input("\nenter num(1-2-3-4): "))
#     if user_input1 == 1 :
#         n = input("game: ") 
#         r = float(input("your rate from 10 : "))
#         game  ={"Name": n ,"rate" :r}
#         all_games.append(game)
#     elif user_input1 == 2:
#             if len(all_games)== 0:
#                 print("empyt list .try enter your game")
#             else:
#                 for i in all_games:
#                     print(i)
#     elif user_input1 == 3:
#         if len(all_games)== 0:
#             print("empyt list .try enter your game")
#         user_input2 = int(input(f"enter num (0-{len(all_games)-1}) :"))
#         if user_input2 < len(all_games) and user_input2 >= 0 :
#             print(all_games[user_input2])
#         else:
#             print ("wrong num!! try agein")
#     elif user_input1 ==4:
#         break
#     else:
#         print("wrong num!! . try agein")    

#1
# players = []
# print("\n\tEnter 3 names")
# for i in range(3):
#     x = input(f"\n\tplayer {i+1}:")
#     y = int(input("\tscore :"))
#     player = {"player":x , "score":y}
#     players.append(player)
# while True:

#     print("\n\t1. to print all list\n\t2.to print specific player\n\t3.Exit")
#     user_input1 = int(input("Enter num (1-2-3): "))
#     if user_input1 == 1:
#         for w in players:
#             print(w) 
#     elif user_input1 ==2:
#         user_input2 = int(input(f"enter num(0-{len(players)-1}) :"))
#         if 0<=user_input2<=len(players):
#             if y >= 100:
#                 print (f"\n\t{players[user_input2]}\n\tProfessional")
#             else:
#                 print (f"\n\t{players[user_input2]}\n\tAmateur")
#         else:
#             print("wrong num")
#     elif user_input1 ==3 :
#         print ("have a nice day sir")
#         break
#     else:
#         print("wrong num.tyr agien")

#4 Shopping Cart

# shopping_Cart = []
# print("Enter 'done' to exit")
# while True:
#     user_cart = input("Add items to the basket: ")
#     shopping_Cart.append(user_cart)
#     if user_cart == "done":
#         print(len(shopping_Cart))
#         for i in shopping_Cart:
#             print(f"yout cart :-{i}")
#         break


# #5

# def salary(x):
#     if x >= 5000:
#         y=(x*90)/100
#         return y
#     else:
#         y=(x*105)/100
#         return y
# print("\n\t1.Entre\n\t2.Exit")
# while True : 
#     user_input =int(input("Enter num: "))
#     if user_input == 1:
#         user_salary = float(input("\n\tEnter your salary: "))
#         print(f"your salary now : {salary(user_salary)}")
#     elif user_input==2:
#         break
#     else:
#         print("wrong number.try agien")

# # 6
# numbers = [10, 55, 2, 80, 44, 15]
# new_list = []
# for i in numbers:
#     if i > 20 :
#         new_list.append(i)
# print(new_list)
# 
# 7 The Big Boss
 
# attepmts = 3
# X = [
#     {"Name1":"Anas","password1" : 1234},
#     {"Name2":"yossef","Password2": 456},
#     {"Name3":"Ahmed","password3":789}
# ]

# while attepmts > 0:
#     print(f"yout rest attepmts: {attepmts}")
#     username = input("Enter your username: ")
#     password = int(input("Enter your passworde: "))
#     if username != X[0]["Name1" ]or password != X[0]["password1"]:
#         attepmts -=1
#     elif username != X[0]["Name2" ] or password != X[0]["password2"]:
#         attepmts -=1
#     elif username != X[0]["Name3" ] or password != X[0]["password3"]:
#         attepmts -=1
#     else:
#         print (f"wellcom {username}")




# print("System Locked")

# import arabic_reshaper
# from bidi.algorithm import get_display

# # جرب كتابة اسمك أو أي جملة عربية
# text = "مرحباً بك في عالم البرمجة"

# # معالجة النص
# reshaped = arabic_reshaper.reshape(text)
# final_text = get_display(reshaped)

# print(final_text)


#
# import os
# import time

# path0 = os.environ.get('userprofile')
# path_d_t_f= os.path.join(path0,"desktop","test","folder 1")
# path_a = os.path.join(path_d_t_f,"archive")

# def cs (opath,npath):
#     file_list = os.listdir(opath)
#     for l in file_list:
#         full_old_path = os.path.join(opath , l)
#         full_new_path = os.path.join(npath ,l)
#         if full_old_path.endswith(".txt"):
#             os.rename(full_old_path,full_new_path)



# if os.path.exists(path_d_t_f):
#     print("yes")
#     t_list = os.listdir(path_d_t_f)
#     for i in t_list:
#         print(f"\n{i}")
    
# cs(path_d_t_f,path_a)




#
# import os
# import time
# path0 = os.environ.get('UseRPROFILE')
# path_f = os.path.join(path0,"Desktop","test","folder 1")
# c_time =time.time()
# days30_inseconds = 30*24*60*60
# sv = 10

# def s (folder_path):
#     path_archive = os.path.join(path_f,"archive")
#     if not os.path.exists(path_archive):
#         os.mkdir(path_archive)


#     for i in os.listdir(path_f):
#         file_path = os.path.join(path_f,i)

#         if os.path.isfile(file_path):
#             file_time= os.path.getctime(file_path)


#             if (c_time - file_time) > sv:
#                 dest_path = os.path.join(path_archive,i)
#                 os.rename(file_path,dest_path)

        

# s(path_f)


#
# import os
# import shutil # استيراد المكتبة الجديدة

# path0 = r"C:\Users\anas0\Desktop\pdf.files"
# path1 = r"D:\Downloades"

# if not os.path.exists(path0):
#     os.mkdir(path0)

# for root, dirs, files in os.walk(path1):
#     for i in files:
#         if i.lower().endswith(".pdf"):
#             full_pathpdf = os.path.join(root, i)
#             full_newpathpdf = os.path.join(path0, i)
            
#             # نستخدم shutil.move بدلاً من os.rename
#             try:
#                 shutil.move(full_pathpdf, full_newpathpdf)
#                 print(f"Done moving: {i}")
#             except Exception as e:
#                 print(f"Error moving {i}: {e}")

#
import os

# تحسين بناء المسار ليكون أكثر وضوحاً
user_path = os.environ.get('USERPROFILE')
desktop_path = os.path.join(user_path, "desktop")
report_file = os.path.join(desktop_path, "files_report.txt")
source_folder = r"C:\Users\anas0"

with open(report_file, "w", encoding="utf-8") as f:
    f.write("تقرير أحجام الملفات:\n")
    f.write("-" * 30 + "\n")
    
    for i in os.listdir(source_folder):
        full_path = os.path.join(source_folder, i)
        
        # التأكد أنه ملف وليس مجلد
        if os.path.isfile(full_path):
            # حساب الحجم بالميجابايت بدقة
            size_bytes = os.path.getsize(full_path)
            size_mb = size_bytes / (1024 * 1024)
            
            # كتابة البيانات مع تنسيق الرقم (رقمين بعد الفاصلة فقط)
            f.write(f"file: {i:<30} | size: {size_mb:.2f} MB\n")

print(f"  report has been finished  : {report_file}")
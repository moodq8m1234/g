#                                                             ----Lists and Dictionaries----

#first : Lists
#  Imagine the list as a long staircase divided into squares, each square having a number. (Index). 
#  Index Always starts from scratch (0)
# exem:
names = ["anas","khaled","yousef"]
# Anas occupies the number 0
# yousef occupies the number 2


# The most important operations :

# append() : to add a new item to the end of the list  
# remove() : to delete a specific item
# len() : to find out the number of items in the list

# Secound : Dictionaries
#   Here we dont use numbers to access data , but rather a "keyword"(key) to reach the "value".
#   We use curly braces {}.
# Formula : (key :value) . 

user_balance = {"Anas": 1000, "Ahmed": 500}        # If you request "Anas" The program will give you numnber 1000


# The fundamental diifernce betweeen them:
#   1.Lists: we use it when "order" is important (such as a daily to-do-list).
#   2.Dict: we use it when we want to access data quickly by a specific "name" or "key".

# Exemples:

1
players = ["Anas", "Ahmed", "Omar"]  # إنشاء القائمة

# الوصول لعنصر (تذكر الترقيم يبدأ من 0)

print(players[0])  # سيطبع: Anas

# طباعة و إضافة لاعب جديد في نهاية القائمة

players.append("Yassine") 

print(players[-1])

# تعديل اسم لاعب (مثلاً أحمد غير اسمه)

players[1] = "King_Ahmed"

print(players) # result: ['Anas', 'King_Ahmed', 'Omar', 'Yassine']


2
bank_acounts = {
    
    "Anas" : 5000,
    "Ahned" : 1200,
    "Omar" : 350,
}
print (bank_acounts["Anas"])

bank_acounts["Yassine"]= 2000

bank_acounts["Anas"]= 4500

print (bank_acounts)

# 3
usres = [
    {"Name":"Anas","Level":10,"Score":2500},
    {"Name":"Ahmed","Level":3,"Score":750}
]

print(usres[0]["Score"])


# Use (List) if data are "same type" and you want to sort them (1,2,3...).
# Use (Dictionary) if you want "describe" the data (Name,Age,Blance...).

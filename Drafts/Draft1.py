import os

path0 = os.environ.get('userprofile')
path1 = os.path.join(path0,'desktop',"test2")

word_key = ["urgent", "work", "personal"]
responses = {"urgent": "Moving to Priority", "work": "Moving to Office"}

if not os.path.exists(path1):
    os.mkdir(path1)
    for l in word_key:
        path2 = os.path.join(path1,l)
        try:
            file_c = open(path2 , "w") 

        except:
            print("Eror")   





for root,dirs,files in os.walk(path1):
    for n in files:
        for word in word_key:
            if word in n.lower():
                print(responses[word])






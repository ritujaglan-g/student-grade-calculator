
name = input("name of student: ")
Class = input("class: ")

math = int(input("put your maths marks:  "))
chemstry = int(input("put your chemstry marks:  "))
physics = int(input("put your physics marks:  "))
biology = int(input("put your bology marks:  "))
english = int(input("put your english marks:  "))

    
if math >= 75 and chemstry >= 75 and physics >= 75 and biology >= 75 and english >= 75 :
    print("grade A")
elif math >= 60 and chemstry >= 60 and physics >= 60 and biology >= 60 and english >= 60:
    print("grade B")
elif math >= 50 and physics >= 50 and chemstry >= 50 and biology >= 50 and english >= 40:
    print("grade C")
elif math >= 25 and chemstry >= 25 and physics >= 25 and biology >= 25 and english >= 25:
    print("grade D")
elif math <= 25 and chemstry <= 25 and physics <= 25 and biology <= 25 and english <= 25 or  math <= 25 and chemstry <= 25 and physics <= 25 and biology <= 25 and english >= 25:
    print("fail")
else:
    print("cjnos")
    




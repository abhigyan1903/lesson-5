# average marks

maths=int(input())
englishliterature=int(input())
englishnguage=int(input())
geography=int(input())
history=int(input())

avg=(maths+englishliterature+englishnguage+geography+history)/5
if avg >=80 and avg <= 100:
         print("grade is A")
elif avg >= 60 and avg <80:
          print("grade is B")
elif avg>= 40 and avg < 60:
          print("grade is C")
elif avg>= 40 and avg < 60:
             print("you fail")
else:
    print("invalid sintex")    

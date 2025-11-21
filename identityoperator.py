# using is operator
a=10
b=10

if(a) is (b):
    print("the no. have the same identity")
else:
    print("the no. have different identitys ")
    
    
    # using is operator
a=11.5
b=10

if(type(a) is  float and type (b) is int):
    print("the no. a is float and b is int ")
else:
    print("the no. have different identitys ")
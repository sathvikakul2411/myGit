# # from index import reuse

# # res=reuse(5,7)
# # print(res)

# # with open("index.txt",'w')as f:
# #     print(f.write("sanjkdbkdkqbhdkbsqbsqdjdn"))



# # sqaue=lambda x:x*x

# # print(sqaue(5))


# # age=15
# # print( "Adult" if age >= 18 else "Minor")

# # print("Adult") if age >=18 else print("old")

# # if age >= 18: print("Eligible")

# # na_score=51

# # grade='A' if na_score>=90 else 'B' if na_score>=80 else 'c'

# # print(grade)
# # numbers=[1,2,3,4,5,6]
# # {print(x ** 2) for x in numbers}

# # squares_gen = (x ** 2 for x in range(1000000))

# # {print(next(squares_gen)) for i in range(1,11)}


# # def adding(a,b):
# #     a=a+b
# #     b=a+b
# #     yield a,b
# #     a=a+1
# #     b=b+1
# #     print(a)
# #     print(b)
# #     yield a,b
# #     yield print(a+b)


# # gen=adding(1,2)

# # print(next(gen))
# # print(next(gen))
# # print(next(gen))


# def log_decorator(func):
#     def wrapper():
#         print("Before the function runs...")
#         func()
#         print("After the function runs...")
#     return wrapper

# @log_decorator
# def say_hello():
#     print("Hello!")

# say_hello()

numbers=[1,2,3,4]
square=list(map(lambda x:x*2,numbers))

print(square)

def my_decarator(fun):
    print("before1")
    def wrap(*args,**kwargs):
        print("before")
        result=fun(*args,**kwargs)
        print("after")
        return result
        
    return wrap
        
@my_decarator    
def add(a,b):
    return a+b


total=add(1,2)
print(total)
age=int(input("Enter your age:"))
income=int(input("Enter your income:"))
if age >=18 or income >= 15000:
    print("eligible for the loan")
else:
    print("not eligible") 

age=int(input("Enter your age:"))
income=int(input("Enter your income:"))
if age >=18 and income >= 15000:
    print("eligible for the loan")
else:
    print("not eligible") 


a=True
b=False
if not a:
    print("my name is a")  #this will not be executed
if not b:
    print("my name is b")  #output: "my name is b"
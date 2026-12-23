print("welcome to my 1st project")
print("_"*50)
students=[]
count=0
passed=0
failed=0
while True:
    count+=1
    print("_"*50)
    name=input("enter name of student ")
    num_subjects=int(input("enter number subjects "))
    scores=[]
    for i in range(num_subjects):
        sub=float(input(f"enter score of {i+1} subject "))
        scores.append(sub)
    average=sum(scores)/len(scores)
    if average>=90:
        print("grade =A")
        print("excellent! ")
    elif average>=80:
        print("grade =B")
        print("excellent! ")
    elif average>=70:
        print("grade =C")
        print("good! ")
    elif average>=60:
            print("grade =D")
            print("medium! ")
    else:
         print("grade F")
         print("failed")

    if average>=60:
         passed+=1
    else:
         failed+=1
    student={
         "name":name,
         "average":average,
         

    }
    students.append(student)
    choice=input("do you wanna continue?yes/no")
    if choice.lower()=="no":
         break
for student in students:
     print(student)
print("total number of students :",count)
print("total number students passed :",passed)
print("total number of students failed: ",failed)

        
                         


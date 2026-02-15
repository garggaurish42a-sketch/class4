print("enter your marks obtained in all 6 subjects")
hindi=int(input("enter the marks obtained in hindi: "))
english=int(input("enter the marks obtained in english: "))
sanskrit=int(input("enter the marks obtained in sanskrit: "))
maths=int(input("enter the marks obtained in maths: "))
science=int(input("enter the marks obtained in science: "))
social_studies=int(input("enter the marks obtained in social_studies: "))
total_marks=hindi+english+sanskrit+maths+social_studies+science
percentage=(total_marks/600)*100
print(f"the sum of all 6 subjects is:{total_marks} ")
print(f"the percentage:{percentage}" ,end="%")
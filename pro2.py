class Student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def average(self):
        sum=0
        for i in self.marks:
           sum +=i
        ave=sum/3
        print(ave)


       
S1=Student("shiva",[98,99,97])
S1.average()
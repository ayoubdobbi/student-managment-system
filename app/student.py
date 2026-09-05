class Student:
    def __init__(self,id,name,age,grade,email,number):
        self.id=id
        self.name=name
        self.age=age
        self.grade=grade
        self.email=email
        self.number=number
    def __str__(self):
        return f" id:{self.id} \n name:{self.name}\n age:{self.age}\n grade:{self.grade}, \n email:{self.email} \n number phone:{self.number}"
    def __repr__(self):
        return f" [id]:{self.id} \n [name]:{self.name}\n [age]:{self.age}\n [grade]:{self.grade}, \n [email]:{self.email} \n number phone:{self.number}"
    @property
    def number(self):
        return self._number
    @number.setter
    def number(self,new_phone):
        if len(str(new_phone))>10 or not isinstance(new_phone,int):
            raise ValueError("must be valid number...........!")
        self._number=new_phone
        return self._number
    @property
    def age(self):
        return self._age
    @age.setter
    def age(self,new_age):
        if new_age <0 or new_age>100:
            raise ValueError("enter valid age be between 0 and 100............")
        self._age=new_age
        return self._age
        

    @property
    def grade(self):
        return self._grade
    @grade.setter
    def grade(self , new_grade):
        for i in new_grade:
            if i <0 or i >20:
                raise ValueError("entter grade between 0 and 20.........")
        self._grade=new_grade
        return self._grade
    @property
    def email(self):
        return self._email
    @email.setter
    def email(self,new_email):
        if "@" not in new_email:
            raise ValueError("enter valid email please............")
        self._email=new_email
        return self._email
    def avrage_student(self):
        avrage=sum(self.grade)/len(self.grade)
        return avrage
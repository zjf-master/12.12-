class Student:
    def __init__(self,id,name,age,room):
        self.id=id
        self.name=name
        self.age=age
        self.room=room

    def __str__(self):
        return f"学生id：{int(self.id)} 学生姓名：{self.name} 学生年龄：{int(self.age)} 学生班级：{int(self.room)}"

class School:
    def __init__(self):
        students=[]

    def add_student(self):
        bid=input("请输入学生的id")
        for b in self.students(self):
            if b.id==bid:
                print("已存在该学生")
                return
        id=int(input("请输入学号"))
        if id=="" or id<=0:
            print("格式错误")
            return
        name=input("请输入姓名")
        if name=="":
            print("格式错误")
            return
        age=input("请输入年龄")
        if age=="":
            print("格式错误")
            return
        room=input("请输入班级")
        if room=="":
            print("格式错误")
            return
        student=Student(id,name,age,room)
        self.students.append(student)

    def pop_student(self):
        bid=input("请输入学生的id")
        for b in self.students:
            if b.id==bid:
                self.students.remove(b)
                return
        print("该学生不存在")

    def modify_student(self):
        bid=input("请输入学生的id")
        for b in self.students:
            if b.id==bid:
                b.name=input("请输入学生姓名")
                if b.name == "":
                    print("格式错误")
                    return
                b.age=int(input("请输入学生年龄"))
                if b.age == "" or b.age<=0:
                    print("格式错误")
                    return
                b.room=input("请输入学生班级")
                if b.room == "":
                    print("格式错误")
                    return
                return
        print("该学生不存在")

    def find_student(self):
        bid=input("请输入学生的id或姓名")
        for b in self.students:
            if b.id==bid or b.name==bid:
                print(b.name)

    def show_student(self):
        if len(self.students)>0:
            for b in self.students:
                print(b)
        else:
            print("暂时还没有学生")

    def sort_student_by_room(self):
        num=int(input("请输入班级"))
        stu=list(filter(lambda x:x.room==num,self.students))
        if len(stu)>=0:
            for i in stu:
                print(i)
        else:
            print("未筛选到")

    def sort_student_by_age(self):
        num = int(input("请输入年龄"))
        stu = list(filter(lambda x: x.age == num, self.students))
        if len(stu) >= 0:
            for i in stu:
                print(i)
        else:
            print("未筛选到")

    def sort_age(self):
        num=int(input("请输入学生年龄"))
        lst=sorted(self.students,key=lambda x:x.age,reverse=True)
        if len(lst)>=0:
            for i in lst:
                print(i)
        else:
            print("没有学生")

    def sum_student(self):
        sum=0
        for b in self.students:
            sum+=1
        print(sum)
        rooms=int(input("请输入班级"))
        sum_rooms_student=0
        lst=list(filter(lambda x:x.room==rooms,self.students))
        for i in lst:
            sum_rooms_student+=1
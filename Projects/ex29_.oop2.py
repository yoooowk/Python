#클래스 변수, 메소드 --객체를 생성하지 않아도 사용이 가능한 멤버 [클래스명.멤버명]

#'신림고등학교' 학생들의 명단을 관리하는 서비스..
#학생마다 [이름.학년]을 묶어서 저장하기 위해 그룹을 만들기
#추가로 ..학생객체안에 [학교명]정보를 저장하고 싶어...모두 같은학교 학생들이면 굳이 학교명을 학생들마다 변수로 가질필요하 없다.
#student 클래스로 만들 객체들이 모두 하나의 변수값을 공유하고 싶을때...
class Student:
    school_name='신림고등학교' #클래스 변수 - 클래스에 단 1개만 존재하는 변수
    def __init__(self,name,grade):
        self.name=name     #학생마다 다른이름
        self.grade=grade   #학생마다 다른학년
#위 설계대로(멤버변수2개)를 가진 객체를 생성
stu1=Student('sam',1)  #이름, 학년
stu2=Student('robin',2) #이름, 학년

print(stu1.name, stu1.grade,"-", Student.school_name)
print(stu2.name, stu2.grade,"-", Student.school_name)

#클래스 변수는 모든 객체들이 공유하여 사용이 가능하기에 ..마치 본인이 가진 변수인것처럼 사용하는 것도 가능함

print(stu1.name, stu1.grade,"-", stu1.school_name) #권장x- 마치 객체마다 변수가 있는것처럼 오해소지
print(stu2.name, stu2.grade,"-", stu2.school_name) #권장x- 마치 객체마다 변수가 있는것처럼 오해소지

#객체명을 사용하면 안되는 이유
stu2.school_name='종로고등학교' #객체명을 이용하여 클래스명 변경을 시도
print(stu1.name, stu1.grade,"-", stu1.school_name) #권장x- 마치 객체마다 변수가 있는것처럼 오해소지
print(stu2.name, stu2.grade,"-", stu2.school_name)
print()

print(stu1.name, stu1.grade,"-", Student.school_name)
print(stu2.name, stu2.grade,"-", Student.school_name)
print()

#정리 : 클래스 변수를 제어하려면 무조건 클래스명. 으로 접근
Student.school_name="송파고등학교"
print(stu1.name, stu1.grade,"-", Student.school_name)
print(stu2.name, stu2.grade,"-", Student.school_name)
print()

#클래스변수가 있다면 ...클래스 메소드도 만들수 있음
class Hello:
    #일반메소드
    def show(self):
        print('this is....')

    #클래스 메소드 --클래스 메소드가 되려면 ..파이썬 인터프리터(데코레이터) @를 이용하여 클래스 메소드라고 명시해야함
    @classmethod
    def output(self):
        print('out put')


#일반 멤버함수(메소드)는 객체를 생성하지 않으면 호출할수 없음
# hello.show()  #error
# h=Hello()
# h.show()

#객체를 생성하지 않아도.. 클래스명. 을 통해 메소드 호출이 가능
Hello.output()

#대표적인 사용모습.... 현재시간..now
import datetime
now=datetime.datetime.now()  #now()클래스 메소드


from bs4 import BeautifulSoup
soup=BeautifulSoup()
soup.select()













    
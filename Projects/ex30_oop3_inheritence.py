#상속 inheritance 이미 설계된 다른 class를 상속받아 새로운 멤버만 추가하는 문법


#문법 학습 전에 대략적인...상속의 필요성을 보여주는 예

#게임개발...로봇 캐릭터 필요(이동기능, 공격기능) 
class Robot:
    #이동 기능
    def move(self):
        print('아장 아장....')
    #공격 기능
    def attack(self):
        print('주먹 발사!!')
#로봇 객체 생성
r= Robot()
r.move()
r.attack()
print()


r2=Robot()
r2.move()
r2.attack()
print()

#캐릭터 종류를 추가...[공중유닛]..날아다니는 로봇
#FlyRobot설계[이동, 공격, 나는 기능}(원래 로봇기능+나는기능)]
#원래 있던 로봇 클래스에 나는 기능을 추가하면..모든 로봇이 날아다니게됨.

class FlyRobot:
    #이동, 공격, +나는 기능만 추가
    def move(self):
        print('아장 아장.....')
  
    def attack(self):
        print('주먹발사!!')

    def fly(self):
        print('날아서 이동~~')
        
fr=FlyRobot()
fr.move()
fr.attack()
fr.fly()
print()

#또 새로운 추가기능추가 [해상유닛]
#새로운 유닛이니 새로운 설게도를 만들어야함
class SwimmingRobot(Robot): #로봇클래스의 기능들을 굳이 다시 작성하지않고 그대로 가져오기
    #이동 공격 + 수영
    #새로운 기능만 추가하면됨
    def Swimming(self):
        print('음파~음파')
    
sr=SwimmingRobot()
sr.move()
sr.attack()
sr.Swimming()


# 상속의 문법을 조금더 알아보기
#First - second

class First:
    #생성자를 만들어서 멤버변수 a만들기
    def __init__(self):
        self.a=10
        print('First 객체가 생성되었습니다.')
    #멤버변수를 출력기능 메소드
    def show(self):
        print('a:',self.a)

#First클래스를 상속하는 second클래스 설계
class Second(First):
    
    #이미 first의 멤버들(a,show()를 이미 보유한 생태)
    #super클래스도 본인의 멤버변수를 만들기 위해 초기화영역 추가하기
    def __init__(self):
        super().__init__() #명시적으로 상속해준 클래스의 생성자 함수를 호출해줘야만 함
        self.b=20
        print('second객체 생성')

    #멤버값 출력기능 만들기 [기존에 있던 show()기능이 맘에 들지 않아서 다시만들기 override]
    def show(self):
        print('a:', self.a)
 
#second 객체 생성
s=Second() #상속해준 first객체도 같이 생성됨
print(s.a) #상속문법의 진정한 의미는 ..상속해준 first객체의 멤버를 마치 내것인양 사용할수있도록 해주는 문법
print(s.b) #second에서 새로만든 변수

#멤버값을 출력하는 기능을 사용해보기
s.show() #상속받은 멤머출력기능을 내것인양 호출해보기 [새로추가된 second의 b변수를 출력하지 않음]



















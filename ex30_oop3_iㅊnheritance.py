# 상속 inheritance -- 이미 설계된 다른 class를 상속받아 새로운 멤버만 추가하는 문법

# 문법학습 전에 대략적인..상속의 필요성[개념]을 보여주는 예.

# 게임개발.. 로봇 캐릭터 필요 (이동기능, 공격기능)
class Robot:
    #이동 기능
    def move(self):
        print('아장 아장....')
    #공격 기능
    def attack(self):
        print('주먹 발사!!')
    
#Robot 객체 생성
r= Robot()
r.move()
r.attack()
print()

r2= Robot()
r2.move()
r2.attack()
print()

# 캐릭터 종류를 추가.. [공중유닛].. 나는 로봇
# FlyRobot 설계 [이동, 공격, 나는기능] (Robot기능 + 나는 기능)
# 원래 있던 Robot 클래스에 나는 기능을 추가하면.. 모든 로봇이 나는 기능이 생겨버림. 그럼 안됨.
# 그렇다는 것은 다른 종류의 제품이라느 것이니.. 별도의 설계도면이 필요함.
class FlyRobot:
    #이동 기능
    def move(self):
        print('아장 아장....')
    #공격 기능
    def attack(self):
        print('주먹 발사!!')
    # + 나는 기능
    def fly(self):
        print('날아서 이동~~')

fr= FlyRobot()
fr.move()
fr.attack()
fr.fly() 
print()

# 또 새로운 캐릭터 추가..[해상유닛] -- 수영하는 로봇이 있었으면..  [Robot기능 + 수영기능]
# 새로운 유닛이니.. 새로운 설계도(classs)를 만들어야 함.
class SwimmingRobot(Robot): # Robot 클래스의 기능들을 굳이 직접 다시 작성하지 않고 그대로 가져오기(상속 inheritance)
    # 이미 [이동,공격] 기능을 보유한 상태임
    # 새로운 기능만 추가하면 됨
    def swimming(self):
        print('음~파 음~파')

sr= SwimmingRobot()
sr.move() # 만든 적이 없는 메소드... Robot클래스에 있던 메소드를 상속받아 내것인양 사용!!
sr.attack() #상속받은 메소드
sr.swimming() #새로 추가한 메소드
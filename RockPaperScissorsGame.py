import random

def get_user_choice():
    """
    사용자로부터 '가위', '바위', '보' 중 하나의 입력을 받고,
    유효한 입력인지 검증하여 반환합니다.
    """
    options = ['가위', '바위', '보']
    while True:
        user_choice = input("가위, 바위, 보 중 하나를 선택하세요: ")
        if user_choice in options:
            return user_choice
        else:
            print("잘못된 입력입니다. '가위', '바위', '보' 중에서 다시 선택해주세요.")

def get_computer_choice():
    """
    컴퓨터의 선택('가위', '바위', '보')을 무작위로 결정하여 반환합니다.
    """
    options = ['가위', '바위', '보']
    return random.choice(options)

def determine_winner(user_choice, computer_choice):
    """
    사용자와 컴퓨터의 선택을 비교하여 게임 결과를 출력합니다.
    """
    print(f"사용자의 선택: {user_choice}")
    print(f"컴퓨터의 선택: {computer_choice}")

    if user_choice == computer_choice:
        print("결과: 비겼습니다!")
    elif (user_choice == '가위' and computer_choice == '보') or \
         (user_choice == '바위' and computer_choice == '가위') or \
         (user_choice == '보' and computer_choice == '바위'):
        print("결과: 당신이 이겼습니다!")
    else:
        print("결과: 컴퓨터가 이겼습니다!")

def play_game():
    """
    메인 게임 루프를 실행하여 가위바위보 게임을 진행합니다.
    """
    while True:
        user_choice = get_user_choice()
        computer_choice = get_computer_choice()
        determine_winner(user_choice, computer_choice)
        
        print("-" * 20)
        
        again = input("다시 하시겠습니까? (y/n): ")
        # 사용자가 'y' 또는 'Y'를 입력하지 않으면 루프를 종료합니다.
        if again.lower()!= 'y':
            print("게임을 종료합니다.")
            break
        
        print("\n" + "=" * 20 + "\n") # 새 라운드를 시작하기 전에 시각적 구분을 줍니다.

# --- 프로그램 시작점 ---
if __name__ == "__main__":
    print("가위바위보 게임을 시작합니다!")
    play_game()
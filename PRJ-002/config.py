# 게임 설정

# 화면 설정
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# 색상 (웹 색상 또는 16진수)
BLACK = "#000000"
WHITE = "#FFFFFF"
RED = "#FF0000"
GREEN = "#00FF00"
BLUE = "#0000FF"
YELLOW = "#FFFF00"
GRAY = "#808080"
DARK_GRAY = "#404040"

# 직업 설정
JOBS = {
    "전사": {
        "hp": 150,
        "mp": 30,
        "atk": 15,
        "spell_atk": 3,
        "def": 10,
        "spd": 5,
        "color": RED,
        "skills": ["방패올리기", "일격"]
    },
    "마법사": {
        "hp": 80,
        "mp": 100,
        "atk": 8,
        "spell_atk": 18,
        "def": 4,
        "spd": 8,
        "color": BLUE,
        "skills": ["매직미사일", "쉴드"]
    },
    "궁수": {
        "hp": 100,
        "mp": 40,
        "atk": 12,
        "spell_atk": 5,
        "def": 6,
        "spd": 12,
        "color": YELLOW,
        "skills": ["연속사격", "하이드"]
    },
    "테이머": {
        "hp": 90,
        "mp": 120,
        "atk": 7,
        "spell_atk": 12,
        "def": 5,
        "spd": 6,
        "color": GREEN,
        "skills": ["응원"]
    }
}

# 장비 설정 (능력치 보너스)
EQUIPMENT = {
    "투구": {
        "def": 3,
        "hp": 10,
        "price": 100
    },
    "상의": {
        "def": 5,
        "hp": 20,
        "price": 150
    },
    "하의": {
        "def": 4,
        "hp": 15,
        "price": 120
    },
    "신발": {
        "spd": 3,
        "def": 2,
        "price": 80
    },
    "장갑": {
        "atk": 2,
        "def": 2,
        "price": 90
    },
    "반지": {
        "mp": 20,
        "spell_atk": 2,
        "price": 110
    },
    "목걸이": {
        "hp": 30,
        "mp": 10,
        "price": 130
    },
    "귀걸이": {
        "spell_atk": 3,
        "mp": 15,
        "price": 100
    },
    "팔찌": {
        "atk": 3,
        "spd": 2,
        "price": 105
    },
    "벨트": {
        "def": 3,
        "atk": 1,
        "price": 85
    }
}

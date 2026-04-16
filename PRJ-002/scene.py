# 게임 씬/상태 관리

from enum import Enum

class GameState(Enum):
    """게임 상태"""
    MENU = 1
    EXPLORATION = 2
    BATTLE = 3
    TOWN = 4
    INVENTORY = 5
    PAUSE = 6
    GAME_OVER = 7


class Scene:
    """씬(화면) 기본 클래스"""
    
    def __init__(self):
        pass
    
    def handle_event(self, event):
        pass
    
    def update(self, dt):
        pass
    
    def draw(self, screen):
        pass


class MenuScene(Scene):
    """메인 메뉴 씬"""
    
    def __init__(self):
        super().__init__()
        self.selected_job = 0
        self.jobs = ["전사", "마법사", "궁수", "소환술사"]
    
    def handle_event(self, event):
        pass
    
    def update(self, dt):
        pass
    
    def draw(self, screen):
        pass


class TownScene(Scene):
    """마을 씬"""
    
    def __init__(self, player):
        super().__init__()
        self.player = player
    
    def handle_event(self, event):
        pass
    
    def update(self, dt):
        pass
    
    def draw(self, screen):
        pass


class ExplorationScene(Scene):
    """탐험 맵 씬"""
    
    def __init__(self, player):
        super().__init__()
        self.player = player
    
    def handle_event(self, event):
        pass
    
    def update(self, dt):
        pass
    
    def draw(self, screen):
        pass


class BattleScene(Scene):
    """전투 씬"""
    
    def __init__(self, player, enemy):
        super().__init__()
        self.player = player
        self.enemy = enemy
        self.turn = "player"  # "player" or "enemy"
        self.log = []
    
    def handle_event(self, event):
        pass
    
    def update(self, dt):
        pass
    
    def draw(self, screen):
        pass
    
    def get_battle_log(self):
        """전투 로그 반환"""
        return self.log.copy()


class SceneManager:
    """씬 관리자"""
    
    def __init__(self):
        self.scenes = {}
        self.current_scene = None
    
    def add_scene(self, name, scene):
        """씬 추가"""
        self.scenes[name] = scene
    
    def set_current_scene(self, name):
        """현재 씬 설정"""
        if name in self.scenes:
            self.current_scene = self.scenes[name]
            return True
        return False
    
    def handle_event(self, event):
        if self.current_scene:
            self.current_scene.handle_event(event)
    
    def update(self, dt):
        if self.current_scene:
            self.current_scene.update(dt)
    
    def draw(self, screen):
        if self.current_scene:
            self.current_scene.draw(screen)

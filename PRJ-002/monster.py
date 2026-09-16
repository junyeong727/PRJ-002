# 몬스터 클래스

import random

class Monster:
    """몬스터 클래스"""
    
    def __init__(self, name, level, monster_type="normal"):
        self.name = name
        self.level = level
        self.monster_type = monster_type  # "normal", "elite", "boss"
        
        # 레벨에 따른 스탯 계산
        self.max_hp = 30 * level
        self.hp = self.max_hp
        self.atk = 5 + (level - 1) * 2
        self.atk_min = max(1, self.atk - 2)
        self.atk_max = self.atk + 2
        self.def_ = 2 + (level - 1) // 2
        self.spd = 4 + random.randint(0, 3)
        
        # Elite/Boss는 스탯 증강
        if monster_type == "elite":
            self.max_hp = int(self.max_hp * 1.5)
            self.hp = self.max_hp
            self.atk = int(self.atk * 1.3)
            self.atk_min = max(1, int(self.atk_min * 1.3))
            self.atk_max = int(self.atk_max * 1.3)
            self.exp_reward = int(100 * level * 1.5)
            self.gold_reward = int(50 * level * 1.3)
        elif monster_type == "boss":
            self.max_hp = int(self.max_hp * 2)
            self.hp = self.max_hp
            self.atk = int(self.atk * 1.8)
            self.atk_min = max(1, int(self.atk_min * 1.8))
            self.atk_max = int(self.atk_max * 1.8)
            self.exp_reward = int(100 * level * 3)
            self.gold_reward = int(50 * level * 2.5)
        else:
            self.exp_reward = 100 * level
            self.gold_reward = 50 * level
    
    def take_damage(self, damage):
        """피해 입기"""
        actual_damage = max(1, damage - self.def_ // 2)
        self.hp -= actual_damage
        return actual_damage
    
    def is_alive(self):
        """살아있는지 확인"""
        return self.hp > 0
    
    def attack(self):
        """기본 공격 (최소/최대 범위 내 랜덤)"""
        damage = random.randint(self.atk_min, self.atk_max)
        return max(1, damage)
    
    def get_info(self):
        """몬스터 정보 반환"""
        return {
            "name": self.name,
            "level": self.level,
            "type": self.monster_type,
            "hp": self.hp,
            "max_hp": self.max_hp,
            "atk": self.atk,
            "def": self.def_,
            "spd": self.spd
        }
    
    def drop_equipment(self):
        """장비 드롭 (확률 기반)"""
        from config import EQUIPMENT
        
        # 드롭율: normal 25%, elite 40%, boss 60%
        drop_rate = {"normal": 0.25, "elite": 0.40, "boss": 0.60}
        current_rate = drop_rate.get(self.monster_type, 0.25)
        
        if random.random() < current_rate:
            equipment_list = list(EQUIPMENT.keys())
            return random.choice(equipment_list)
        return None


class MonsterSpawner:
    """몬스터 생성기"""
    
    MONSTER_NAMES = [
        "슬라임", "고블린", "늑대", "오크", "골렘",
        "박쥐", "거미", "스켈레톤", "좀비", "드래곤"
    ]
    
    @staticmethod
    def spawn(level, elite_chance=0.15, boss_chance=0.05):
        """몬스터 생성"""
        random_type = "normal"
        rand = random.random()
        
        if rand < boss_chance:
            random_type = "boss"
        elif rand < elite_chance + boss_chance:
            random_type = "elite"
        
        name = random.choice(MonsterSpawner.MONSTER_NAMES)
        level_variance = random.randint(-1, 2)
        adjusted_level = max(1, level + level_variance)
        
        return Monster(name, adjusted_level, random_type)

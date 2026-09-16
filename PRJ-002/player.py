# 플레이어 클래스

from job import Job

class Player:
    """플레이어 클래스"""
    
    def __init__(self, name, job):
        self.name = name
        self.job = job  # Job 객체
        self.level = 1
        self.exp = 0
        self.exp_to_level = 100
        
        # 초기 스탯 설정
        stats = job.get_stats(self.level)
        self.max_hp = stats["hp"]
        self.hp = self.max_hp
        self.max_mp = stats["mp"]
        self.mp = self.max_mp
        self.atk = stats["atk"]
        self.atk_min = max(1, self.atk - 3)  # 최소 공격력
        self.atk_max = self.atk + 3  # 최대 공격력
        self.spell_atk = stats["spell_atk"]  # 주문 공격력
        self.def_ = stats["def"]
        self.spd = stats["spd"]
        
        # 스킬 상태 플래그
        self.shield_mode = False
        self.shield_def_boost = 1.0
        self.shield_block_chance = 0.0
        self.shield_spell_mode = False
        self.shield_spell_duration = 0
        self.hide_mode = False
        self.dodge_rate = 0.0
        self.hide_duration = 0
        
        # 인벤토리 및 팀
        self.items = []  # Item 객체 리스트
        self.team = []  # 아군 수집 (Monster 객체)
        self.gold = 0
        
        # 장비 시스템
        self.equipment = {}  # 장착 중인 장비
        self.inventory_items = []  # 보유 중인 장비 아이템
        self.equipment_bonuses = {
            "hp": 0,
            "mp": 0,
            "atk": 0,
            "spell_atk": 0,
            "def": 0,
            "spd": 0
        }
        
        # 초기 포션 3개 추가
        for _ in range(3):
            self.items.append(Item("생명의 물약", "hp_potion", 30))
    
    def gain_exp(self, amount):
        """경험치 획득"""
        self.exp += amount
        while self.exp >= self.exp_to_level:
            self.level_up()
    
    def level_up(self):
        """레벨업"""
        self.exp -= self.exp_to_level
        self.level += 1
        self.exp_to_level = int(100 * (1.1 ** (self.level - 1)))
        
        # 스탯 재계산
        stats = self.job.get_stats(self.level)
        self.max_hp = stats["hp"]
        self.hp = self.max_hp  # 전부 회복
        self.max_mp = stats["mp"]
        self.mp = self.max_mp
        self.atk = stats["atk"]
        self.atk_min = max(1, self.atk - 3)
        self.atk_max = self.atk + 3
        self.spell_atk = stats["spell_atk"]
        self.def_ = stats["def"]
        self.spd = stats["spd"]
    
    def take_damage(self, damage):
        """피해 입기"""
        # 하이드 모드 회피 확인
        import random
        if self.hide_mode and random.random() < self.dodge_rate:
            return 0  # 회피 성공
        
        # 기본 방어력 계산
        actual_damage = max(1, damage - int(self.def_ * self.shield_def_boost) // 2)
        
        # 방패올리기 데미지 무효 확인
        if self.shield_mode and random.random() < self.shield_block_chance:
            return 0  # 데미지 무효
        
        # 쉴드 스펠 모드 - 데미지의 50%를 마나로 소모
        if self.shield_spell_mode:
            mp_cost = max(0, int(actual_damage * 0.5))
            if self.mp >= mp_cost:
                self.mp -= mp_cost
                actual_damage = int(actual_damage * 0.5)  # 남은 데미지는 절반
            self.shield_spell_duration -= 1
            if self.shield_spell_duration <= 0:
                self.shield_spell_mode = False
        
        self.hp -= actual_damage
        return actual_damage
    
    def heal_hp(self, amount):
        """체력 회복"""
        old_hp = self.hp
        self.hp = min(self.hp + amount, self.max_hp)
        return self.hp - old_hp
    
    def is_alive(self):
        """살아있는지 확인"""
        return self.hp > 0
    
    def add_team_member(self, monster):
        """팀원 추가 (적을 아군으로)"""
        if monster not in self.team:
            self.team.append(monster)
            return True
        return False
    
    def remove_team_member(self, monster):
        """팀원 제거"""
        if monster in self.team:
            self.team.remove(monster)
            return True
        return False
    
    def add_item(self, item):
        """아이템 획득"""
        self.items.append(item)
    
    def use_item(self, index):
        """아이템 사용"""
        if 0 <= index < len(self.items):
            item = self.items[index]
            result = item.use(self)
            self.items.pop(index)
            return True, result
        return False, "아이템이 없습니다."
    
    def get_info(self):
        """플레이어 정보 반환"""
        return {
            "name": self.name,
            "job": self.job.name,
            "level": self.level,
            "exp": self.exp,
            "exp_to_level": self.exp_to_level,
            "hp": self.hp,
            "max_hp": self.max_hp,
            "mp": self.mp,
            "max_mp": self.max_mp,
            "atk": self.atk,
            "atk_min": self.atk_min,
            "atk_max": self.atk_max,
            "def": self.def_,
            "spd": self.spd,
            "gold": self.gold,
            "team_size": len(self.team),
            "items": len(self.items)
        }
    
    def equip_item(self, equipment_name):
        """장비 장착"""
        if equipment_name in self.inventory_items:
            # 기존 장비 해제
            if equipment_name in self.equipment:
                self._remove_equipment_bonus(equipment_name)
            
            self._apply_equipment_bonus(equipment_name)
            self.equipment[equipment_name] = True
            self.inventory_items.remove(equipment_name)
            self._recalculate_stats()
            return True
        return False
    
    def unequip_item(self, equipment_name):
        """장비 해제"""
        if equipment_name in self.equipment:
            self._remove_equipment_bonus(equipment_name)
            self.equipment.pop(equipment_name)
            self.inventory_items.append(equipment_name)
            self._recalculate_stats()
            return True
        return False
    
    def _apply_equipment_bonus(self, equipment_name):
        """장비 능력치 적용"""
        from config import EQUIPMENT
        if equipment_name in EQUIPMENT:
            equipment = EQUIPMENT[equipment_name]
            for stat, bonus in equipment.items():
                if stat != "price" and stat in self.equipment_bonuses:
                    self.equipment_bonuses[stat] += bonus
    
    def _remove_equipment_bonus(self, equipment_name):
        """장비 능력치 제거"""
        from config import EQUIPMENT
        if equipment_name in EQUIPMENT:
            equipment = EQUIPMENT[equipment_name]
            for stat, bonus in equipment.items():
                if stat != "price" and stat in self.equipment_bonuses:
                    self.equipment_bonuses[stat] -= bonus
    
    def _recalculate_stats(self):
        """능력치 재계산"""
        # 기본 스탯으로 초기화
        stats = self.job.get_stats(self.level)
        self.max_hp = stats["hp"] + self.equipment_bonuses["hp"]
        self.max_mp = stats["mp"] + self.equipment_bonuses["mp"]
        self.atk = stats["atk"] + self.equipment_bonuses["atk"]
        self.spell_atk = stats["spell_atk"] + self.equipment_bonuses["spell_atk"]
        self.def_ = stats["def"] + self.equipment_bonuses["def"]
        self.spd = stats["spd"] + self.equipment_bonuses["spd"]
        
        # 공격력 범위 업데이트
        self.atk_min = max(1, self.atk - 3)
        self.atk_max = self.atk + 3
        
        # 현재 HP/MP가 최대값을 초과하면 조정
        if self.hp > self.max_hp:
            self.hp = self.max_hp
        if self.mp > self.max_mp:
            self.mp = self.max_mp



class Item:
    """아이템 클래스"""
    
    def __init__(self, name, item_type, value):
        self.name = name
        self.item_type = item_type  # "hp_potion", "mp_potion", "weapon", "armor"
        self.value = value  # 효과 값
    
    def use(self, player):
        """아이템 사용"""
        if self.item_type == "hp_potion":
            healed = player.heal_hp(self.value)
            return f"{self.name}를 사용했습니다! (+{healed} HP)"
        elif self.item_type == "mp_potion":
            old_mp = player.mp
            player.mp = min(player.mp + self.value, player.max_mp)
            recovered = player.mp - old_mp
            return f"{self.name}를 사용했습니다! (+{recovered} MP)"
        return "사용할 수 없는 아이템입니다."


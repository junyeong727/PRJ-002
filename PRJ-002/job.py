# 직업 정의

class Job:
    """직업 클래스"""
    
    def __init__(self, name, stats):
        self.name = name
        self.base_hp = stats["hp"]
        self.base_mp = stats["mp"]
        self.base_atk = stats["atk"]
        self.base_spell_atk = stats["spell_atk"]
        self.base_def = stats["def"]
        self.base_spd = stats["spd"]
        self.color = stats["color"]
        self.skills = stats["skills"]
    
    def get_stats(self, level):
        """레벨에 따른 스탯 계산"""
        level_bonus = (level - 1) * 5
        return {
            "hp": self.base_hp + level_bonus,
            "mp": self.base_mp + level_bonus,
            "atk": self.base_atk + level_bonus // 3,
            "spell_atk": self.base_spell_atk + level_bonus // 2,
            "def": self.base_def + level_bonus // 5,
            "spd": self.base_spd + level_bonus // 10
        }
    
    def get_skills(self):
        """직업의 기초 스킬 반환"""
        return self.skills.copy()


class Skill:
    """스킬 클래스"""
    
    def __init__(self, name, mp_cost, description, job_type):
        self.name = name
        self.mp_cost = mp_cost
        self.description = description
        self.job_type = job_type  # 직업 타입
    
    def use(self, player, enemy):
        """스킬 사용 (오버라이드 필요)"""
        return {"effect": "unknown"}


# 전사 스킬
class ShieldRaise(Skill):
    """방패올리기 - 방어력 1.5배, 일정 확률로 데미지 무효"""
    def __init__(self):
        super().__init__("방패올리기", 20, "방어력을 1.5배로 올리고 소수의 데미지를 무효화", "warrior")
    
    def use(self, player, enemy):
        player.shield_mode = True
        player.shield_def_boost = 1.5
        player.shield_block_chance = 0.25  # 25% 확률로 데미지 무효
        player.shield_duration = 3
        return {"effect": "shield_raise", "duration": 3, "def_boost": 1.5, "block_chance": 0.25}


class PowerStrike(Skill):
    """일격 - 공격력의 1.5배 ~ 3배"""
    def __init__(self):
        super().__init__("일격", 30, "매우 강한 타격을 입힌다. 1.5배~3배", "warrior")
    
    def use(self, player, enemy):
        import random
        multiplier = random.uniform(1.5, 3.0)
        damage = int(player.atk_min * multiplier)
        return {"effect": "power_strike", "damage": damage, "multiplier": multiplier}


# 마법사 스킬
class MagicMissile(Skill):
    """매직미사일 - 주문공격력에 비례한 데미지"""
    def __init__(self):
        super().__init__("매직미사일", 25, "마법의 미사일을 발사한다", "mage")
    
    def use(self, player, enemy):
        damage = int(player.spell_atk * 2.5)
        return {"effect": "damage", "damage": damage}


class Shield(Skill):
    """쉴드 - 입는 데미지의 일부를 마나로 소모"""
    def __init__(self):
        super().__init__("쉴드", 15, "입는 데미지의 일부를 마나로부터 소모", "mage")
    
    def use(self, player, enemy):
        player.shield_spell_mode = True
        player.shield_spell_duration = 3
        return {"effect": "shield_spell", "duration": 3}


# 궁수 스킬
class MultiShot(Skill):
    """연속사격 - 2~3회 공격"""
    def __init__(self):
        super().__init__("연속사격", 20, "연속으로 2~3회 공격한다", "archer")
    
    def use(self, player, enemy):
        import random
        num_hits = random.randint(2, 3)
        return {"effect": "multi_shot", "hits": num_hits}


class Hide(Skill):
    """하이드 - 회피율 30% 증가"""
    def __init__(self):
        super().__init__("하이드", 15, "몸을 숨겨 회피율을 30% 증가시킨다", "archer")
    
    def use(self, player, enemy):
        player.hide_mode = True
        player.dodge_rate = 0.30
        player.hide_duration = 3
        return {"effect": "hide", "dodge_rate": 0.30, "duration": 3}


# 소환술사 스킬
class Cheer(Skill):
    """응원 - 팀의 공격력과 방어력을 1.2배로 증가"""
    def __init__(self):
        super().__init__("응원", 25, "팀의 능력을 1.2배로 증가시킨다", "summoner")
    
    def use(self, player, enemy):
        # 플레이어 själf에 버프 적용 (팀 시스템이 완성되면 수정)
        buff_multiplier = 1.2
        return {"effect": "cheer", "buff_multiplier": buff_multiplier}


# 스킬 DB
SKILLS_DB = {
    "방패올리기": ShieldRaise(),
    "일격": PowerStrike(),
    "매직미사일": MagicMissile(),
    "쉴드": Shield(),
    "연속사격": MultiShot(),
    "하이드": Hide(),
    "응원": Cheer()
}

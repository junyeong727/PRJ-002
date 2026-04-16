# 게임 메인 클래스

import tkinter as tk
from tkinter import scrolledtext, messagebox
import random
from config import SCREEN_WIDTH, SCREEN_HEIGHT, JOBS
from job import Job
from player import Player, Item
from monster import MonsterSpawner


class Game:
    """게임 메인 클래스"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("마을 탐험: 성장 게임")
        self.root.geometry(f"{SCREEN_WIDTH}x{SCREEN_HEIGHT}")
        self.player = None
        
        self.main_frame = tk.Frame(self.root, bg="black")
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
    
    def on_close(self):
        self.root.destroy()
    
    def handle_key_input(self, event):
        key = event.keysym
        if key == "Escape":
            self.on_close()
        elif key == "1":
            self.create_player("전사")
        elif key == "2":
            self.create_player("마법사")
        elif key == "3":
            self.create_player("궁수")
        elif key == "4":
            self.create_player("소환술사")
        elif key == "b" and self.player:
            self.test_battle()
        elif key == "s" and self.player:
            self.show_shop()
    
    def create_player(self, job_name):
        if job_name in JOBS:
            job = Job(job_name, JOBS[job_name])
            self.player = Player("플레이어", job)
            self.draw_town()
    
    def test_battle(self):
        if self.player is None:
            return
        enemy = MonsterSpawner.spawn(self.player.level)
        self.run_battle(enemy)
    
    def run_battle(self, enemy):
        battle_log = []
        battle_window = tk.Toplevel(self.root)
        battle_window.title("전투!")
        battle_window.geometry("700x500")
        
        def player_attack():
            nonlocal enemy, battle_log
            total_damage = 0
            
            # 플레이어 공격
            damage = random.randint(self.player.atk_min, self.player.atk_max)
            actual_damage = enemy.take_damage(damage)
            total_damage += actual_damage
            battle_log.append(f"{self.player.name}의 공격! {enemy.name}에게 {actual_damage} 데미지")
            
            # 팀 멤버 공격 (소환술사)
            if self.player.team:
                for team_member in self.player.team:
                    if team_member.is_alive():
                        team_damage = random.randint(team_member.atk_min, team_member.atk_max)
                        team_actual_damage = enemy.take_damage(team_damage)
                        total_damage += team_actual_damage
                        battle_log.append(f"  [{team_member.name}의 공격! {team_actual_damage} 데미지]")
            
            if not enemy.is_alive():
                self.player.gain_exp(enemy.exp_reward)
                self.player.gold += enemy.gold_reward
                battle_log.append(f"{enemy.name}를 처치했습니다!")
                battle_log.append(f"경험치 +{enemy.exp_reward}, 골드 +{enemy.gold_reward}")
                
                # 소환술사: 처치한 적을 팀에 추가
                if self.player.job.name == "소환술사":
                    captured_enemy = self._create_summon(enemy)
                    self.player.team.append(captured_enemy)
                    battle_log.append(f"★ {captured_enemy.name}을(를) 팀에 추가했습니다!")
                
                update_display()
                attack_btn.config(state=tk.DISABLED)
                item_btn.config(state=tk.DISABLED)
                for skill_btn in skill_buttons:
                    skill_btn.config(state=tk.DISABLED)
                
                def close_and_update():
                    battle_window.destroy()
                    self.draw_town()
                
                battle_window.after(2000, close_and_update)
            else:
                enemy_damage = random.randint(enemy.atk_min, enemy.atk_max)
                actual_damage = self.player.take_damage(enemy_damage)
                battle_log.append(f"{enemy.name}의 공격! {actual_damage} 데미지")
                update_display()
                
                if self.player.hp <= 0:
                    battle_log.append("패배했습니다...")
                    attack_btn.config(state=tk.DISABLED)
                    item_btn.config(state=tk.DISABLED)
                    for skill_btn in skill_buttons:
                        skill_btn.config(state=tk.DISABLED)
                    battle_window.after(2000, battle_window.destroy)
        
        def use_item():
            nonlocal enemy, battle_log
            if not self.player.items:
                battle_log.append("사용할 아이템이 없습니다!")
                update_display()
                return
            
            # 포션 사용
            success, msg = self.player.use_item(0)
            if success:
                battle_log.append(msg)
                update_display()
            else:
                battle_log.append("아이템 사용 실패!")
                update_display()
        
        def use_skill(skill_name):
            nonlocal enemy, battle_log
            from job import SKILLS_DB
            
            # 스킬 가져오기
            if skill_name not in SKILLS_DB:
                battle_log.append(f"{skill_name} 스킬을 찾을 수 없습니다!")
                update_display()
                return
            
            skill = SKILLS_DB[skill_name]
            
            # MP 확인
            if self.player.mp < skill.mp_cost:
                battle_log.append(f"MP가 부족합니다! (필요: {skill.mp_cost}, 현재: {self.player.mp})")
                update_display()
                return
            
            # MP 소비
            self.player.mp -= skill.mp_cost
            battle_log.append(f"{self.player.name}가 {skill_name}을 사용했습니다! (MP {skill.mp_cost} 소비)")
            
            # 스킬 효과 적용
            effect = skill.use(self.player, enemy)
            
            if effect["effect"] == "damage":
                # 단순 피해 스킬
                damage = effect["damage"]
                actual_damage = enemy.take_damage(damage)
                battle_log.append(f"{enemy.name}에게 {actual_damage} 데미지!")
            
            elif effect["effect"] == "power_strike":
                # 파워 스트라이크 (배수 데미지)
                multiplier = effect["multiplier"]
                damage = int(self.player.atk_min * multiplier)
                actual_damage = enemy.take_damage(damage)
                battle_log.append(f"일격! {enemy.name}에게 {actual_damage} 데미지! (배수: {multiplier:.1f}x)")
            
            elif effect["effect"] == "shield_raise":
                # 방패올리기 (버프)
                self.player.shield_mode = True
                self.player.shield_def_boost = effect["def_boost"]
                self.player.shield_block_chance = effect["block_chance"]
                self.player.shield_duration = effect["duration"]
                battle_log.append(f"방패를 올렸습니다! 방어력이 {effect['def_boost']:.1f}배 증가, {effect['block_chance']*100:.0f}% 확률로 데미지 무효!")
            
            elif effect["effect"] == "shield_spell":
                # 쉴드 스펠 (마나 소모 방어)
                self.player.shield_spell_mode = True
                self.player.shield_spell_duration = effect["duration"]
                battle_log.append(f"쉴드 스펠을 사용했습니다! {effect['duration']}턴 동안 받는 데미지 50% 감소, 50%를 마나로 소모!")
            
            elif effect["effect"] == "multi_shot":
                # 연속 사격 (다중 공격)
                hits = effect["hits"]
                total_damage = 0
                for i in range(hits):
                    damage = random.randint(self.player.atk_min, self.player.atk_max)
                    actual_damage = enemy.take_damage(damage)
                    total_damage += actual_damage
                    battle_log.append(f"  사격 #{i+1}: {actual_damage} 데미지")
                battle_log.append(f"총 {total_damage} 데미지를 입혔습니다!")
            
            elif effect["effect"] == "hide":
                # 하이드 (회피)
                self.player.hide_mode = True
                self.player.dodge_rate = effect["dodge_rate"]
                self.player.hide_duration = effect["duration"]
                battle_log.append(f"숨었습니다! {effect['duration']}턴 동안 {effect['dodge_rate']*100:.0f}% 확률로 회피!")
            
            elif effect["effect"] == "cheer":
                # 응원 (팀 버프)
                self.player.atk_min = int(self.player.atk_min * effect["buff_multiplier"])
                self.player.atk_max = int(self.player.atk_max * effect["buff_multiplier"])
                self.player.def_ = int(self.player.def_ * effect["buff_multiplier"])
                
                # 팀 멤버 버프
                team_count = 0
                for team_member in self.player.team:
                    if team_member.is_alive():
                        team_member.atk_min = int(team_member.atk_min * effect["buff_multiplier"])
                        team_member.atk_max = int(team_member.atk_max * effect["buff_multiplier"])
                        team_member.def_ = int(team_member.def_ * effect["buff_multiplier"])
                        team_count += 1
                
                if team_count > 0:
                    battle_log.append(f"응원! 팀의 공격력과 방어력이 {effect['buff_multiplier']:.1f}배 증가했습니다! ({team_count}명)")
                else:
                    battle_log.append(f"응원! 플레이어의 공격력과 방어력이 {effect['buff_multiplier']:.1f}배 증가했습니다!")
            
            update_display()
            
            if not enemy.is_alive():
                self.player.gain_exp(enemy.exp_reward)
                self.player.gold += enemy.gold_reward
                battle_log.append(f"{enemy.name}를 처치했습니다!")
                battle_log.append(f"경험치 +{enemy.exp_reward}, 골드 +{enemy.gold_reward}")
                
                # 소환술사: 처치한 적을 팀에 추가
                if self.player.job.name == "소환술사":
                    captured_enemy = self._create_summon(enemy)
                    self.player.team.append(captured_enemy)
                    battle_log.append(f"★ {captured_enemy.name}을(를) 팀에 추가했습니다!")
                
                update_display()
                attack_btn.config(state=tk.DISABLED)
                item_btn.config(state=tk.DISABLED)
                for skill_btn in skill_buttons:
                    skill_btn.config(state=tk.DISABLED)
                
                def close_and_update():
                    battle_window.destroy()
                    self.draw_town()
                
                battle_window.after(2000, close_and_update)
            else:
                # 적 턴
                enemy_damage = random.randint(enemy.atk_min, enemy.atk_max)
                actual_damage = self.player.take_damage(enemy_damage)
                battle_log.append(f"{enemy.name}의 공격! {actual_damage} 데미지")
                update_display()
                
                if self.player.hp <= 0:
                    battle_log.append("패배했습니다...")
                    attack_btn.config(state=tk.DISABLED)
                    item_btn.config(state=tk.DISABLED)
                    for skill_btn in skill_buttons:
                        skill_btn.config(state=tk.DISABLED)
                    battle_window.after(2000, battle_window.destroy)
        
        def update_display():
            text_widget.config(state=tk.NORMAL)
            text_widget.delete(1.0, tk.END)
            
            info = f"[{self.player.name} - {self.player.job.name} Lv.{self.player.level}]\n"
            info += f"HP: {self.player.hp}/{self.player.max_hp}\n"
            info += f"MP: {self.player.mp}/{self.player.max_mp}\n"
            info += f"공격력: {self.player.atk_min}-{self.player.atk_max}\n\n"
            info += f"[{enemy.name} - Lv.{enemy.level} ({enemy.monster_type})]]\n"
            info += f"HP: {enemy.hp}/{enemy.max_hp}\n"
            info += f"공격력: {enemy.atk_min}-{enemy.atk_max}\n\n"
            info += "=== 전투 로그 ===\n"
            info += "\n".join(battle_log[-10:])
            
            text_widget.insert(tk.END, info)
            text_widget.config(state=tk.DISABLED)
            
            # 아이템 수 업데이트
            item_count_label.config(text=f"포션: {len(self.player.items)}개")
        
        text_widget = scrolledtext.ScrolledText(battle_window, height=20, width=80, state=tk.DISABLED)
        text_widget.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        button_frame = tk.Frame(battle_window)
        button_frame.pack(pady=10)
        
        attack_btn = tk.Button(button_frame, text="공격 (SPACE)", command=player_attack, padx=15, pady=10)
        attack_btn.pack(side=tk.LEFT, padx=5)
        
        item_btn = tk.Button(button_frame, text="포션 사용 (I)", command=use_item, padx=15, pady=10)
        item_btn.pack(side=tk.LEFT, padx=5)
        
        item_count_label = tk.Label(button_frame, text=f"포션: {len(self.player.items)}개", font=("Arial", 10))
        item_count_label.pack(side=tk.LEFT, padx=15)
        
        # 스킬 버튼 추가
        skill_buttons = []
        if self.player.job.skills:
            skill_label = tk.Label(button_frame, text="| 스킬:", font=("Arial", 10))
            skill_label.pack(side=tk.LEFT, padx=5)
            
            for i, skill_name in enumerate(self.player.job.skills):
                skill_btn = tk.Button(button_frame, text=f"{skill_name}", 
                                    command=lambda s=skill_name: use_skill(s), 
                                    padx=8, pady=10, font=("Arial", 9))
                skill_btn.pack(side=tk.LEFT, padx=2)
                skill_buttons.append(skill_btn)
        
        battle_window.bind("<space>", lambda e: player_attack())
        battle_window.bind("<i>", lambda e: use_item())
        
        update_display()
    
    def show_shop(self):
        """상점 표시"""
        shop_window = tk.Toplevel(self.root)
        shop_window.title("상점")
        shop_window.geometry("400x300")
        
        title = tk.Label(shop_window, text="⭐ 마을 상점 ⭐", font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        gold_label = tk.Label(shop_window, text=f"보유 골드: {self.player.gold}", font=("Arial", 12))
        gold_label.pack(pady=5)
        
        items_frame = tk.Frame(shop_window)
        items_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # 상점 물품
        shop_items = [
            ("생명의 물약", 50, lambda: self.buy_item("생명의 물약", "hp_potion", 30, 50, gold_label))
        ]
        
        for item_name, price, buy_func in shop_items:
            item_frame = tk.Frame(items_frame, relief=tk.SUNKEN, borderwidth=1)
            item_frame.pack(fill=tk.X, pady=5)
            
            info_label = tk.Label(item_frame, text=f"{item_name} - {price} 골드", font=("Arial", 11))
            info_label.pack(side=tk.LEFT, padx=10, pady=5)
            
            buy_btn = tk.Button(item_frame, text="구매", command=buy_func, font=("Arial", 10))
            buy_btn.pack(side=tk.RIGHT, padx=10, pady=5)
    
    def buy_item(self, name, item_type, value, price, gold_label):
        """아이템 구매"""
        if self.player.gold >= price:
            self.player.gold -= price
            self.player.add_item(Item(name, item_type, value))
            messagebox.showinfo("구매 성공", f"{name}를 구매했습니다!")
            gold_label.config(text=f"보유 골드: {self.player.gold}")
        else:
            messagebox.showwarning("구매 실패", "골드가 부족합니다!")
    
    def _create_summon(self, enemy):
        """적을 소환수로 변환 (통계 30% 감소)"""
        from monster import Monster
        
        # 새로운 몬스터 생성
        summon = Monster(enemy.name, enemy.level, enemy.monster_type)
        
        # 통계 30% 감소
        reduction = 0.7  # 70% 유지
        summon.max_hp = int(summon.max_hp * reduction)
        summon.hp = summon.max_hp
        summon.atk = int(summon.atk * reduction)
        summon.atk_min = int(summon.atk_min * reduction)
        summon.atk_max = int(summon.atk_max * reduction)
        summon.def_ = int(summon.def_ * reduction)
        
        return summon
    
    def draw_menu(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        
        title = tk.Label(self.main_frame, text="마을 탐험: 성장 게임", 
                        font=("Arial", 24, "bold"), bg="black", fg="white")
        title.pack(pady=20)
        
        subtitle = tk.Label(self.main_frame, text="직업을 선택하세요", 
                           font=("Arial", 16), bg="black", fg="white")
        subtitle.pack(pady=10)
        
        jobs_frame = tk.Frame(self.main_frame, bg="black")
        jobs_frame.pack(pady=20)
        
        jobs_text = [
            "1: 전사 (높은 HP, 좋은 방어력)",
            "2: 마법사 (높은 마나, 강력한 공격)",
            "3: 궁수 (빠른 속도, 균형잡힌 능력)",
            "4: 소환술사 (소환수, 버프)"
        ]
        
        for text in jobs_text:
            job_label = tk.Label(jobs_frame, text=text, 
                                font=("Arial", 12), bg="black", fg="white")
            job_label.pack()
        
        self.root.bind("<Key>", self.handle_key_input)
    
    def draw_town(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        
        player_info = self.player.get_info()
        
        title = tk.Label(self.main_frame, text="마을 - 상태 확인", 
                        font=("Arial", 18, "bold"), bg="black", fg="white")
        title.pack(pady=10)
        
        info_frame = tk.Frame(self.main_frame, bg="black")
        info_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        info_text = f"""
이름: {player_info['name']}
직업: {player_info['job']} - Lv.{player_info['level']}
경험치: {player_info['exp']}/{player_info['exp_to_level']}

체력: {player_info['hp']}/{player_info['max_hp']}
마나: {player_info['mp']}/{player_info['max_mp']}
공격력: {player_info['atk_min']}-{player_info['atk_max']}, 방어력: {player_info['def']}
속도: {player_info['spd']}

골드: {player_info['gold']}
포션: {len(self.player.items)}개
        """
        
        info_label = tk.Label(info_frame, text=info_text, 
                             font=("Courier", 11), bg="black", fg="white", justify=tk.LEFT)
        info_label.pack()
        
        # 팀 정보 표시 (소환술사)
        if self.player.job.name == "소환술사" and self.player.team:
            team_label = tk.Label(self.main_frame, text=f"● 팀원: {len(self.player.team)}명", 
                                 font=("Arial", 12, "bold"), bg="black", fg="cyan")
            team_label.pack(pady=5)
            
            team_text = ""
            for i, member in enumerate(self.player.team, 1):
                team_text += f"{i}. {member.name} Lv.{member.level} (HP: {member.hp}/{member.max_hp}, 공격: {member.atk_min}-{member.atk_max})\n"
            
            team_info_label = tk.Label(self.main_frame, text=team_text, 
                                      font=("Courier", 10), bg="black", fg="cyan", justify=tk.LEFT)
            team_info_label.pack()
        
        button_frame = tk.Frame(self.main_frame, bg="black")
        button_frame.pack(pady=10)
        
        battle_btn = tk.Button(button_frame, text="전투 (B)", command=self.test_battle,
                              font=("Arial", 12), padx=20, pady=10)
        battle_btn.pack(side=tk.LEFT, padx=5)
        
        shop_btn = tk.Button(button_frame, text="상점 (S)", command=self.show_shop,
                            font=("Arial", 12), padx=20, pady=10)
        shop_btn.pack(side=tk.LEFT, padx=5)
        
        menu_btn = tk.Button(button_frame, text="메뉴 (ESC)", 
                            command=self.draw_menu,
                            font=("Arial", 12), padx=20, pady=10)
        menu_btn.pack(side=tk.LEFT, padx=5)
        
        self.root.bind("<Key>", self.handle_key_input)
    
    def run(self):
        self.draw_menu()
        self.root.mainloop()


def main():
    game = Game()
    game.run()


if __name__ == "__main__":
    main()

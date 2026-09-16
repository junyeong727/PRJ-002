import tkinter as tk
from tkinter import ttk, messagebox
import requests
import json
from typing import Dict, List, Tuple
from collections import defaultdict

# 하스스톤 메타 덱 템플릿 데이터
META_DECK_TEMPLATES = {
    "전사": {
        "고전 미드레인지": {
            "archetype": "Midrange Warrior",
            "minions": {"4-5": 8, "5-6": 6, "6-7": 4},
            "spells": {"removal": 6, "draw": 2},
            "weapons": 2
        },
        "고전 컨트롤": {
            "archetype": "Control Warrior",
            "minions": {"3-4": 4, "5-6": 4, "7+": 2},
            "spells": {"removal": 10, "draw": 4},
            "weapons": 2
        }
    },
    "법사": {
        "번트스톤": {
            "archetype": "Burn Mage",
            "minions": {"2-3": 4, "4-5": 4},
            "spells": {"direct_damage": 12, "freeze": 2},
            "weapons": 0
        },
        "탈론 프리스트": {
            "archetype": "Spell Mage",
            "minions": {"1-2": 2, "3-4": 6},
            "spells": {"spellpower": 8, "utility": 4},
            "weapons": 0
        }
    },
    "성기사": {
        "미드레인지 팔라딘": {
            "archetype": "Midrange Paladin",
            "minions": {"3-4": 8, "5-6": 6, "6-7": 2},
            "spells": {"buff": 4, "removal": 2},
            "weapons": 1
        }
    },
    "흑마법사": {
        "아그로 락": {
            "archetype": "Aggro Warlock",
            "minions": {"1-2": 8, "3-4": 6},
            "spells": {"draw": 2, "removal": 2},
            "weapons": 0
        },
        "디몬락": {
            "archetype": "Demon Warlock",
            "minions": {"1-2": 2, "3-4": 8, "demon": 6},
            "spells": {"draw": 4},
            "weapons": 0
        }
    },
    "로그": {
        "미라클 로그": {
            "archetype": "Miracle Rogue",
            "minions": {"0-2": 4, "3-4": 6, "5-6": 2},
            "spells": {"draw": 6, "board_clear": 4},
            "weapons": 2
        }
    },
    "사냥꾼": {
        "하이랜더": {
            "archetype": "Highlander Hunter",
            "minions": {"2-3": 6, "4-5": 6, "6+": 2},
            "spells": {"removal": 6, "draw": 2},
            "weapons": 0
        }
    },
    "드루이드": {
        "래그 드루이드": {
            "archetype": "Ramp Druid",
            "minions": {"2-3": 4, "4-5": 6, "7+": 4},
            "spells": {"ramp": 6, "removal": 4},
            "weapons": 0
        }
    },
    "사제": {
        "컨트롤 사제": {
            "archetype": "Control Priest",
            "minions": {"3-4": 4, "5-6": 6, "7+": 2},
            "spells": {"heal": 6, "removal": 8},
            "weapons": 0
        }
    },
    "주술사": {
        "토템 주술사": {
            "archetype": "Totem Shaman",
            "minions": {"totem": 6, "2-3": 6, "4-5": 4},
            "spells": {"utility": 6},
            "weapons": 1
        }
    }
}

class HearthstoneAPIFetcher:
    """하스스톤 카드 데이터를 API에서 가져오기"""
    
    # 클래스 이름 매핑 (한글 -> 영문)
    CLASS_MAPPING = {
        "전사": "WARRIOR",
        "법사": "MAGE",
        "성기사": "PALADIN",
        "흑마법사": "WARLOCK",
        "로그": "ROGUE",
        "사냥꾼": "HUNTER",
        "드루이드": "DRUID",
        "사제": "PRIEST",
        "주술사": "SHAMAN"
    }
    
    def __init__(self):
        self.base_url = "https://api.hearthstonejson.com/v1/latest/enUS"
        self.cards_data = None
        
    def fetch_cards(self) -> Dict:
        """모든 카드 데이터 가져오기"""
        try:
            response = requests.get(f"{self.base_url}/cards.json", timeout=10)
            response.raise_for_status()
            data = response.json()
            
            # API 응답이 딕셔너리인 경우 리스트로 변환
            if isinstance(data, dict):
                self.cards_data = []
                for card_id, card_info in data.items():
                    card_info['id'] = card_id
                    self.cards_data.append(card_info)
            else:
                self.cards_data = data
            
            print(f"API에서 {len(self.cards_data)} 장의 카드를 로드했습니다.")
            
            # 첫 번째 카드의 구조를 출력해서 디버깅
            if self.cards_data:
                print(f"카드 샘플: {self.cards_data[0]}")
            
            return self.cards_data
        except requests.RequestException as e:
            print(f"API 요청 실패: {e}. 기본 카드 데이터를 사용합니다.")
            self.cards_data = self._get_fallback_cards()
            return self.cards_data
    
    def _get_fallback_cards(self) -> list:
        """API 실패 시 기본 카드 데이터"""
        return [
            {"name": "Armor Plating", "cost": 1, "type": "MINION", "cardClass": "WARRIOR", "collectible": True},
            {"name": "Battle Rage", "cost": 1, "type": "SPELL", "cardClass": "WARRIOR", "collectible": True},
            {"name": "Damaged Golem", "cost": 2, "type": "MINION", "cardClass": "WARRIOR", "collectible": True},
            {"name": "Fiery War Axe", "cost": 2, "type": "WEAPON", "cardClass": "WARRIOR", "collectible": True},
            {"name": "Bash", "cost": 1, "type": "SPELL", "cardClass": "WARRIOR", "collectible": True},
            {"name": "Shield Block", "cost": 3, "type": "SPELL", "cardClass": "WARRIOR", "collectible": True},
            {"name": "Shieldbearer", "cost": 4, "type": "MINION", "cardClass": "WARRIOR", "collectible": True},
            {"name": "Armorsmith", "cost": 2, "type": "MINION", "cardClass": "WARRIOR", "collectible": True},
            {"name": "Fireball", "cost": 4, "type": "SPELL", "cardClass": "MAGE", "collectible": True},
            {"name": "Frost Bolt", "cost": 1, "type": "SPELL", "cardClass": "MAGE", "collectible": True},
            {"name": "Arcane Missiles", "cost": 1, "type": "SPELL", "cardClass": "MAGE", "collectible": True},
            {"name": "Mana Wyrm", "cost": 1, "type": "MINION", "cardClass": "MAGE", "collectible": True},
            {"name": "Water Elemental", "cost": 4, "type": "MINION", "cardClass": "MAGE", "collectible": True},
            {"name": "Flamestrike", "cost": 7, "type": "SPELL", "cardClass": "MAGE", "collectible": True},
            {"name": "Power Word Shield", "cost": 1, "type": "SPELL", "cardClass": "PRIEST", "collectible": True},
            {"name": "Northshire Cleric", "cost": 1, "type": "MINION", "cardClass": "PRIEST", "collectible": True},
            {"name": "Holy Nova", "cost": 5, "type": "SPELL", "cardClass": "PRIEST", "collectible": True},
            {"name": "Mind Control", "cost": 10, "type": "SPELL", "cardClass": "PRIEST", "collectible": True},
            {"name": "Shadow Word Death", "cost": 3, "type": "SPELL", "cardClass": "PRIEST", "collectible": True},
        ]
    
    def filter_by_class_and_set(self, hero_class: str) -> List[Dict]:
        """클래스와 포맷에 따라 카드 필터링"""
        if not self.cards_data:
            self.fetch_cards()
        
        # 한글 클래스명을 영문으로 변환
        en_class = self.CLASS_MAPPING.get(hero_class, hero_class)
        
        filtered = []
        for card in self.cards_data:
            card_class = card.get("cardClass")  # playerClass가 아니라 cardClass
            card_type = card.get("type")
            
            # collectible이 없는 경우 True로 처리
            card_collectible = card.get("collectible", True)
            
            # HERO와 ENCHANTMENT는 제외
            if (card_class == en_class and 
                card_type in ["MINION", "SPELL", "WEAPON"] and
                card_collectible):
                filtered.append(card)
        
        # 필터 후 첫 몇 개 카드 출력
        if filtered:
            print(f"{hero_class}({en_class})의 {len(filtered)}장의 카드를 필터링했습니다.")
            print(f"샘플: {filtered[0].get('name', 'Unknown')} ({filtered[0].get('type')})")
        else:
            print(f"{hero_class}({en_class})의 카드를 찾을 수 없습니다.")
        
        return filtered

class DeckBuilder:
    """메타 덱을 기반으로 덱 빌드"""
    
    def __init__(self, fetcher: HearthstoneAPIFetcher):
        self.fetcher = fetcher
        self.deck = []
    
    def build_deck(self, hero_class: str, archetype: str) -> List[Dict]:
        """주어진 아키타입 기반으로 덱 생성"""
        if hero_class not in META_DECK_TEMPLATES:
            raise ValueError(f"지원하지 않는 클래스: {hero_class}")
        
        if archetype not in META_DECK_TEMPLATES[hero_class]:
            raise ValueError(f"지원하지 않는 아키타입: {archetype}")
        
        template = META_DECK_TEMPLATES[hero_class][archetype]
        cards = self.fetcher.filter_by_class_and_set(hero_class)
        
        if not cards:
            raise ValueError(f"{hero_class}의 카드를 찾을 수 없습니다.")
        
        self.deck = []
        
        # 카드를 타입별로 분류
        minions = [c for c in cards if c.get("type") == "MINION"]
        spells = [c for c in cards if c.get("type") == "SPELL"]
        weapons = [c for c in cards if c.get("type") == "WEAPON"]
        
        print(f"사용 가능한 카드: 미니언 {len(minions)}, 주문 {len(spells)}, 무기 {len(weapons)}")
        
        # 미니언 추가
        if minions:
            self.deck.extend(self._select_random_cards(minions, 20))
        
        # 주문 추가
        if spells:
            self.deck.extend(self._select_random_cards(spells, 8))
        
        # 무기 추가
        if weapons:
            self.deck.extend(self._select_random_cards(weapons, 2))
        
        # 정확히 30장이 될 때까지 조정
        while len(self.deck) > 30 and cards:
            self.deck.pop()
        
        # 30장이 부족하면 나머지 채우기
        while len(self.deck) < 30 and cards:
            remaining_cards = [c for c in cards if c not in self.deck]
            if not remaining_cards:
                break
            self.deck.append(remaining_cards[0])
        
        print(f"덱 생성 완료: {len(self.deck)}장")
        return self.deck
    
    def _select_random_cards(self, cards: List[Dict], count: int) -> List[Dict]:
        """무작위로 카드 선택"""
        import random
        if not cards:
            return []
        selected_count = min(count, len(cards))
        return random.sample(cards, selected_count)
    
    def get_deck_string(self) -> str:
        """덱을 카드 이름 리스트로"""
        return "\n".join([card.get("name", "Unknown") for card in self.deck])
    
    def export_deck(self) -> str:
        """덱을 텍스트 형식으로 내보내기"""
        if not self.deck:
            return "=== 생성 실패 ===\n덱이 생성되지 않았습니다."
        
        output = "=== 생성된 덱 ===\n"
        output += f"총 카드 수: {len(self.deck)}\n\n"
        
        # 비용별로 정렬
        by_cost = defaultdict(list)
        for card in self.deck:
            cost = card.get("cost", 0)
            by_cost[cost].append(card.get("name", "Unknown"))
        
        for cost in sorted(by_cost.keys()):
            output += f"\n[비용 {cost}]\n"
            for card_name in by_cost[cost]:
                output += f"  - {card_name}\n"
        
        return output

class DeckBuilderGUI:
    """하스스톤 덱 빌더 GUI"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("하스스톤 덱 빌더")
        self.root.geometry("600x700")
        
        self.fetcher = HearthstoneAPIFetcher()
        self.builder = DeckBuilder(self.fetcher)
        
        self.setup_ui()
        self.load_cards()
    
    def setup_ui(self):
        """UI 구성"""
        # 제목
        title_label = ttk.Label(self.root, text="하스스톤 메타 덱 생성기", 
                               font=("Arial", 16, "bold"))
        title_label.pack(pady=10)
        
        # 클래스 선택
        class_frame = ttk.LabelFrame(self.root, text="클래스 선택", padding=10)
        class_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.class_var = tk.StringVar()
        self.class_combo = ttk.Combobox(class_frame, textvariable=self.class_var, 
                                        values=list(META_DECK_TEMPLATES.keys()),
                                        state="readonly", width=20)
        self.class_combo.pack(fill=tk.X)
        self.class_combo.bind("<<ComboboxSelected>>", self.on_class_selected)
        
        # 아키타입 선택
        archetype_frame = ttk.LabelFrame(self.root, text="아키타입 선택", padding=10)
        archetype_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.archetype_var = tk.StringVar()
        self.archetype_combo = ttk.Combobox(archetype_frame, textvariable=self.archetype_var,
                                            state="readonly", width=20)
        self.archetype_combo.pack(fill=tk.X)
        
        # 생성 버튼
        button_frame = ttk.Frame(self.root)
        button_frame.pack(pady=10)
        
        build_btn = ttk.Button(button_frame, text="덱 생성", command=self.build_deck)
        build_btn.pack(side=tk.LEFT, padx=5)
        
        export_btn = ttk.Button(button_frame, text="내보내기", command=self.export_deck)
        export_btn.pack(side=tk.LEFT, padx=5)
        
        # 결과 표시
        result_frame = ttk.LabelFrame(self.root, text="생성된 덱", padding=10)
        result_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        scrollbar = ttk.Scrollbar(result_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.result_text = tk.Text(result_frame, height=20, width=50,
                                   yscrollcommand=scrollbar.set)
        self.result_text.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.result_text.yview)
    
    def load_cards(self):
        """카드 데이터 로드"""
        try:
            print("카드 데이터를 로드하고 있습니다...")
            self.fetcher.fetch_cards()
            print("카드 데이터 로드 완료!")
        except Exception as e:
            print(f"카드 로드 중 오류: {e}")
            messagebox.showerror("오류", f"카드 로드 실패: {e}")
    
    def on_class_selected(self, event=None):
        """클래스 선택 시 아키타입 업데이트"""
        selected_class = self.class_var.get()
        if selected_class in META_DECK_TEMPLATES:
            archetypes = list(META_DECK_TEMPLATES[selected_class].keys())
            self.archetype_combo['values'] = archetypes
            if archetypes:
                self.archetype_combo.current(0)
    
    def build_deck(self):
        """덱 생성"""
        hero_class = self.class_var.get()
        archetype = self.archetype_var.get()
        
        if not hero_class or not archetype:
            messagebox.showwarning("경고", "클래스와 아키타입을 선택하세요.")
            return
        
        try:
            self.builder.build_deck(hero_class, archetype)
            self.display_deck()
        except Exception as e:
            messagebox.showerror("오류", f"덱 생성 중 오류 발생: {e}")
    
    def display_deck(self):
        """생성된 덱 표시"""
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(1.0, self.builder.export_deck())
    
    def export_deck(self):
        """덱을 파일로 내보내기"""
        if not self.builder.deck:
            messagebox.showwarning("경고", "먼저 덱을 생성하세요.")
            return
        
        filename = f"deck_{self.class_var.get()}_{self.archetype_var.get()}.txt"
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(self.builder.export_deck())
            messagebox.showinfo("성공", f"덱이 {filename}로 저장되었습니다.")
        except Exception as e:
            messagebox.showerror("오류", f"파일 저장 중 오류 발생: {e}")

def main():
    root = tk.Tk()
    app = DeckBuilderGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()

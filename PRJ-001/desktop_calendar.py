import tkinter as tk
from tkinter import font as tk_font
from datetime import datetime, timedelta
import calendar

class DesktopCalendar:
    def __init__(self, root):
        self.root = root
        self.root.title("Desktop Calendar")
        self.root.geometry("600x500")
        self.root.configure(bg="#f0f0f0")
        
        # 현재 날짜
        self.current_date = datetime.now()
        
        # 상단 프레임 - 제목 및 네비게이션
        self.setup_header()
        
        # 달력 프레임
        self.setup_calendar()
        
        # 각 항목 완료 처리
        self.setup_completion()
        
    def setup_header(self):
        """상단 헤더 구성 - 월/년도 및 네비게이션"""
        header_frame = tk.Frame(self.root, bg="#2c3e50")
        header_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # 이전 버튼
        prev_btn = tk.Button(
            header_frame, 
            text="◀ Previous", 
            command=self.prev_month,
            bg="#3498db",
            fg="white",
            padx=10,
            pady=5
        )
        prev_btn.pack(side=tk.LEFT, padx=5)
        
        # 현재 월/년도 표시
        self.title_label = tk.Label(
            header_frame,
            text="",
            bg="#2c3e50",
            fg="white",
            font=tk_font.Font(family="Helvetica", size=16, weight="bold")
        )
        self.title_label.pack(side=tk.LEFT, expand=True)
        
        # 오늘 버튼
        today_btn = tk.Button(
            header_frame,
            text="Today",
            command=self.go_today,
            bg="#27ae60",
            fg="white",
            padx=10,
            pady=5
        )
        today_btn.pack(side=tk.LEFT, padx=5)
        
        # 다음 버튼
        next_btn = tk.Button(
            header_frame,
            text="Next ▶",
            command=self.next_month,
            bg="#3498db",
            fg="white",
            padx=10,
            pady=5
        )
        next_btn.pack(side=tk.LEFT, padx=5)
    
    def setup_calendar(self):
        """달력 그리드 구성"""
        self.calendar_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.calendar_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.draw_calendar()
    
    def draw_calendar(self):
        """달력 그리기"""
        # 기존 위젯 삭제
        for widget in self.calendar_frame.winfo_children():
            widget.destroy()
        
        # 타이틀 업데이트
        self.title_label.config(
            text=self.current_date.strftime("%B %Y")
        )
        
        # 요일 헤더
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        for i, day in enumerate(days):
            day_label = tk.Label(
                self.calendar_frame,
                text=day[:3],
                bg="#34495e",
                fg="white",
                font=tk_font.Font(family="Helvetica", size=10, weight="bold"),
                padx=10,
                pady=8
            )
            day_label.grid(row=0, column=i, sticky="nsew")
        
        # 달력 날짜 계산
        year = self.current_date.year
        month = self.current_date.month
        
        cal = calendar.monthcalendar(year, month)
        today = datetime.now().date()
        current_month = self.current_date.date().replace(day=1)
        
        # 날짜 그리기
        self.dates = []
        
        for week_num, week in enumerate(cal, start=1):
            for day_num, day in enumerate(week):
                if day == 0:
                    # 빈 칸
                    empty_label = tk.Label(
                        self.calendar_frame,
                        text="",
                        bg="#ecf0f1"
                    )
                    empty_label.grid(row=week_num, column=day_num, sticky="nsew", padx=2, pady=2)
                else:
                    # 날짜
                    date_obj = current_month.replace(day=day)
                    
                    if date_obj == today:
                        # 오늘 날짜
                        bg_color = "#e74c3c"
                        fg_color = "white"
                        font_weight = "bold"
                    elif day_num == 5 or day_num == 6:
                        # 주말
                        bg_color = "#bdc3c7"
                        fg_color = "#2c3e50"
                        font_weight = "normal"
                    else:
                        # 평일
                        bg_color = "white"
                        fg_color = "#2c3e50"
                        font_weight = "normal"
                    
                    date_btn = tk.Button(
                        self.calendar_frame,
                        text=str(day),
                        bg=bg_color,
                        fg=fg_color,
                        font=tk_font.Font(family="Helvetica", size=11, weight=font_weight),
                        padx=10,
                        pady=15,
                        relief=tk.RAISED,
                        command=lambda d=day: self.on_date_click(d)
                    )
                    date_btn.grid(row=week_num, column=day_num, sticky="nsew", padx=2, pady=2)
        
        # 그리드 무게 설정
        for i in range(7):
            self.calendar_frame.columnconfigure(i, weight=1)
        for i in range(len(cal) + 1):
            self.calendar_frame.rowconfigure(i, weight=1)
    
    def setup_completion(self):
        """각 항목 완료 처리"""
        self.completion_frame = tk.Frame(self.root)
        self.completion_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.completed_items = []
        
        self.completed_listbox = tk.Listbox(
            self.completion_frame,
            selectmode="multiple",
            bg="#f0f0f0",
            fg="#2c3e50",
            font=tk_font.Font(family="Helvetica", size=12),
            selectbackground="#3498db",
            selectforeground="white",
            activestyle="none"
        )
        self.completed_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.completed_add_btn = tk.Button(
            self.completion_frame,
            text="Add",
            command=self.add_completion,
            bg="#27ae60",
            fg="white",
            padx=10,
            pady=5
        )
        self.completed_add_btn.pack(side=tk.RIGHT, padx=10)
    
    def add_completion(self):
        """완료된 항목 추가"""
        selected_items = [self.completed_listbox.get(idx) for idx in self.completed_listbox.curselection()]
        self.completed_items.extend(selected_items)
        self.update_completion_list()
    
    def update_completion_list(self):
        """완료된 항목 리스트 업데이트"""
        self.completed_listbox.delete(0, tk.END)
        for item in self.completed_items:
            self.completed_listbox.insert(tk.END, item)
    
    def on_date_click(self, day):
        """날짜 클릭 시 처리"""
        selected_date = self.current_date.replace(day=day)
        self.root.title(f"Desktop Calendar - Selected: {selected_date.strftime('%A, %B %d, %Y')}")
        
        # 달력에 추가
        if selected_date not in self.dates:
            self.dates.append(selected_date)
            self.update_completion_list()
        
        # 완료 처리
        if selected_date.date() == datetime.now().date():
            self.completed_items.append("Today")
            self.update_completion_list()
    
    def prev_month(self):
        """이전 달로 이동"""
        self.current_date = self.current_date - timedelta(days=self.current_date.day)
        self.draw_calendar()
    
    def next_month(self):
        """다음 달로 이동"""
        self.current_date = self.current_date + timedelta(days=(32 - self.current_date.day))
        self.draw_calendar()
    
    def go_today(self):
        """오늘로 이동"""
        self.current_date = datetime.now()
        self.draw_calendar()

if __name__ == '__main__':
    root = tk.Tk()
    app = DesktopCalendar(root)
    root.mainloop()

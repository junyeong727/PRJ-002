import tkinter as tk
from datetime import datetime

# 간단한 테스트용 앱
root = tk.Tk()
root.title("Calendar Test 1")
root.geometry("300x200")
root.configure(bg="#f0f0f0")

# 제목
title = tk.Label(root, text="Test Calendar App", font=("Arial", 16, "bold"), bg="#f0f0f0")
title.pack(pady=20)

# 현재 날짜 표시
date_label = tk.Label(root, text=datetime.now().strftime("%Y년 %m월 %d일"), font=("Arial", 12), bg="#f0f0f0")
date_label.pack(pady=10)

# 버튼
btn = tk.Button(root, text="확인", bg="#3498db", fg="white", padx=20, pady=10)
btn.pack(pady=20)

root.mainloop()

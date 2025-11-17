from customtkinter import *
from PL.screens.dashboard import Dashboard
from BE.db_init import init_db

if __name__ == '__main__':
    set_appearance_mode("light")
    screen = CTk()
    screen.geometry("1400x780+100+5")
    screen.iconbitmap("PL/assets/icons/business-management.ico")
    screen.title("پنل مدیریت آهن و فلزات")
    screen.resizable(False, False)
    # screen.config=(fg_color=MAIN_BG)
    # screen.config(bg=MAIN_BG)
    dashboard = Dashboard(screen)
    # راه انداز دیتابیس
    init_db()

    screen.mainloop()

    # test change

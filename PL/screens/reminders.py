from tkinter import ttk

from customtkinter import *

from PL.styles import colors, font


class RemindersScreen(CTkToplevel):
    def __init__(self, master):
        super().__init__(master, fg_color=colors.MAIN_BG)
        self.master = master
        self.create_win()
        self.create_widget()

    def create_win(self):
        self.geometry("900x550+350+120")
        self.title("یادآورها")
        self.grab_set()
        self.lift()

    def create_widget(self):
        main_frame = CTkFrame(self, fg_color=colors.SECONDARY_BG)
        main_frame.place(relwidth=1, relheight=1)

        title = CTkLabel(main_frame, text="یادآورها", font=font.TITLE_FONT, text_color=colors.TEXT_COLOR)
        title.place(relx=0.5, rely=0.05, anchor="center")

        route_title = CTkLabel(main_frame, text="داشبورد > یادآورها", font=font.ROUT_FONT, text_color=colors.TEXT_COLOR)
        route_title.place(relx=0.91, rely=0.03, anchor="center")

        columns = [ "توضیحات", "ساعت", "تاریخ", "عنوان یادآور"]
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor="center")
        self.tree.place(relx=0.03, rely=0.15, relwidth=0.94, relheight=0.7)

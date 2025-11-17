from customtkinter import *
from tkinter import messagebox
from PL.styles import colors, font


class SearchPopup(CTkToplevel):
    def __init__(self, master, search_callback):
        super().__init__(master, fg_color=colors.MAIN_BG)
        self.master = master
        self.search_callback = search_callback
        self.create_win()
        self.create_widgets()

    def create_win(self):
        self.title("جستجو")
        self.geometry("400x200+500+250")
        self.transient(self.master)
        self.grab_set()
        self.lift()

    def create_widgets(self):
        # ------------------------------ فریم اصلی ------------------------------
        main_frame = CTkFrame(self, fg_color=colors.SECONDARY_BG, corner_radius=12)
        main_frame.pack(fill="both", expand=True, padx=15, pady=15)

        # ---------------- عنوان ----------------
        title = CTkLabel(main_frame, text="جستجو در اطلاعات", font=font.POPUP_FONT,
                         text_color=colors.TEXT_COLOR)
        title.place(relx=0.5, rely=0.2, anchor="center")

        # ---------------- فیلد جستجو ----------------
        self.search_entry = CTkEntry(main_frame, placeholder_text="...عبارت مورد نظر را وارد کنید",
                                     font=font.POPUP_FONT, justify="right",
                                     width=250, height=35)
        self.search_entry.place(relx=0.5, rely=0.45, anchor="center")

        # ---------------- دکمه‌ها ----------------
        search_btn = CTkButton(main_frame, text="جستجو", width=100, height=35,
                               fg_color=colors.ACCENT_COLOR, hover_color=colors.HOVER_COLOR,
                               text_color="white", font=font.SECONDARY_BUTTON,
                               command=self.do_search)
        search_btn.place(relx=0.5, rely=0.8, anchor="center")


    def do_search(self):
        search_value = self.search_entry.get().strip()
        if not search_value:
            messagebox.showwarning("توجه", ".لطفاً عبارتی برای جستجو وارد کنید")
            return
        self.search_callback(search_value)
        self.destroy()

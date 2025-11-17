from tkinter import messagebox
from tkinter import ttk

from customtkinter import *

from BE.bepeople import BEPerson
from BLL.bllpeople import BLLPeople
from PL.screens.popup.popup_addPeople import AddPopup
from PL.screens.popup.popup_searchPeople import SearchPopup
from PL.styles import colors, font


class PeopleScreen(CTkToplevel):
    def __init__(self, master):
        super().__init__(master, fg_color=colors.MAIN_BG)
        self.master = master
        self.create_win()
        self.create_widget()
        self.load_table()
        self.select_id = None

    def create_win(self):
        self.geometry("1000x600+300+100")
        self.title("مدیریت مشتریان")
        self.transient(self.master)
        self.grab_set()
        self.lift()

    def create_widget(self):
        # ------------------------------ فریم اصلی ------------------------------
        main_frame = CTkFrame(self, fg_color=colors.SECONDARY_BG)
        main_frame.place(relwidth=1, relheight=1)

        # ------------------------------ عنوان فرم ------------------------------
        title = CTkLabel(main_frame, text="مشتریان", font=font.TITLE_FONT,
                         text_color=colors.TEXT_COLOR)
        title.place(relx=0.5, rely=0.05, anchor="center")

        route_title = CTkLabel(main_frame, text="داشبورد > مشتریان", font=font.ROUT_FONT,
                               text_color=colors.TEXT_COLOR)
        route_title.place(relx=0.91, rely=0.03, anchor="center")

        # ------------------------------ جدول کالاها ------------------------------
        columns = ["توضیحات", "آدرس", "کد پستی", "شناسه ملی", "نام معرف", "شماره تماس", "نوع شرکت/شخص", "نام شرکت/شخص",
                   "کد"]
        column_widths = {
            "کد": 30,
            "نام شرکت/شخص": 80,
            "نوع شرکت/شخص": 80,
            "شماره تماس": 100,
            "نام معرف": 80,
            "شناسه ملی": 80,
            "کد پستی": 80,
            "آدرس": 100,
            "توضیحات": 100
        }
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings")
        self.tree.place(relx=0.03, rely=0.15, relwidth=0.94, relheight=0.7)
        for cols in columns:
            self.tree.heading(cols, text=cols)
            self.tree.column(cols, width=column_widths.get(cols), anchor="center")

        self.tree.bind("<<TreeviewSelect>>", self.onRow_clicked)

        # اضافه کردن اسکرول‌بار عمودی
        scrollbar = ttk.Scrollbar(self.tree, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.place(relx=0.978, rely=0.06, relheight=0.93)

        # ------------------------------ دکمه ها ------------------------------
        add_button = CTkButton(main_frame, text="افزودن", font=font.SECONDARY_BUTTON,
                               fg_color=colors.ACCENT_COLOR, hover_color=colors.HOVER_COLOR,
                               text_color="white", width=100, height=35, command=self.open_add_popup)
        add_button.place(relx=0.1, rely=0.94, anchor="center")

        search_button = CTkButton(main_frame, text="جستجو", font=font.SECONDARY_BUTTON,
                                  fg_color=colors.ACCENT_COLOR, hover_color=colors.HOVER_COLOR,
                                  text_color="white", width=100, height=35, command=self.open_search_popup)
        search_button.place(relx=0.22, rely=0.94, anchor="center")

        update_button = CTkButton(main_frame, text="ویرایش", font=font.SECONDARY_BUTTON,
                                  fg_color=colors.ACCENT_COLOR, hover_color=colors.HOVER_COLOR,
                                  text_color="white", width=100, height=35, command=self.open_update)
        update_button.place(relx=0.34, rely=0.94, anchor="center")

        delete_button = CTkButton(main_frame, text="حذف", font=font.SECONDARY_BUTTON,
                                  fg_color=colors.ACCENT_COLOR, hover_color=colors.HOVER_COLOR,
                                  text_color="white", width=100, height=35, command=self.delete_row)
        delete_button.place(relx=0.46, rely=0.94, anchor="center")

    # ------------------------------ تابع لود کردن دیتاها در جدول ------------------------------
    def load_table(self):
        # اول جدول رو خالی میکنیم
        for item in self.tree.get_children():
            self.tree.delete(item)

        bl_people = BLLPeople()
        allPeople = bl_people.SelectAll(BEPerson)
        for p in allPeople:
            self.tree.insert("", "end",
                             values=[p.person_describe, p.person_address, p.person_postal_code, p.person_national_id,
                                     p.person_reagent, p.person_phone, p.person_kind,
                                     p.person_name, p.id])

    # برای انتخاب یک سطر از جدول:
    def onRow_clicked(self, event):
        select_item = self.tree.selection()
        if select_item:
            row = self.tree.item(select_item, "values")
            self.select_id = row[9]
            self.select_row = row

    def open_add_popup(self):
        AddPopup(self)

    def open_search_popup(self):
        SearchPopup(self, self.perform_search)

    def perform_search(self, search_value):
        bl_people = BLLPeople()
        results = bl_people.SearchPeople(BEPerson, search_value)

        # پاک کردن جدول
        for item in self.tree.get_children():
            self.tree.delete(item)

        # اگر چیزی پیدا نشد، کل داده‌ها رو لود کن
        if not results:
            messagebox.showinfo("جستجو", ".موردی یافت نشد، لیست کامل نمایش داده می‌شود")
            self.load_table()
            return

        # نمایش نتایج جدید
        for p in results:
            self.tree.insert("", "end",
                             values=[p.person_describe, p.person_address, p.person_postal_code,
                                     p.person_national_id, p.person_reagent, p.person_phone,
                                     p.person_kind, p.person_name, p.id])

    def open_update(self):
        if self.select_id is None:  # دفعه اول نمیدونه داخل select_id چی هست که ببینه none هست یا نه، پس توی مقداردهی اولیه none میزاریم
            messagebox.showwarning("توجه", "یک سطر را جهت ویرایش انتخاب کنید")
        else:
            # رکورد واقعی رو از دیتابیس میگیریم
            bl_people = BLLPeople()
            person = bl_people.SelectById(BEPerson, self.select_id)
            if person:
                # person_data به همون شکل لیستی که fill_fields نیاز داره آماده کن
                person_data = [
                    person.person_describe,
                    person.person_address,
                    person.person_postal_code,
                    person.person_national_id,
                    person.person_reagent,
                    person.person_phone,
                    person.person_kind,
                    person.person_name,
                    person.id
                ]
                AddPopup(self, person_data=person_data)

    def delete_row(self):
        if self.select_id is None:
            messagebox.showwarning("توجه", "یک سطر را جهت حذف انتخاب کنید")
        else:
            answer = messagebox.askyesno("حذف", "آیا مطمئن هستید میخواهید این شخص را حذف کنید؟")
            if answer:
                bl_people = BLLPeople()
                bl_people.Delete(BEPerson, self.select_id)
                self.load_table()
                messagebox.showinfo("حذف", "شخص با موفقیت حذف شد")

from tkinter import ttk
from customtkinter import *

from BE.besales import BESales
from BLL.bllsales import BLLSales
from PL.screens.popup.popup_sales import SalesPopup
from PL.styles import font, colors


class SalesScreen(CTkToplevel):
    def __init__(self, master):
        super().__init__(master, fg_color=colors.MAIN_BG)
        self.master = master
        self.create_win()
        self.create_widget()
        self.load_table()

    # -------------------- تنظیمات اولیه پنجره --------------------
    def create_win(self):
        self.geometry("1100x600+300+100")
        self.title("مدیریت فروش")
        self.grab_set()
        self.lift()

    # -------------------- ساخت ویجت‌ها --------------------
    def create_widget(self):
        # فریم اصلی
        main_frame = CTkFrame(self, fg_color=colors.SECONDARY_BG)
        main_frame.place(relwidth=1, relheight=1)

        # عنوان‌ها
        title = CTkLabel(main_frame, text="ثبت فروش", font=font.TITLE_FONT, text_color=colors.TEXT_COLOR)
        title.place(relx=0.5, rely=0.05, anchor="center")

        route_title = CTkLabel(main_frame, text="داشبورد > ثبت فروش", font=font.ROUT_FONT, text_color=colors.TEXT_COLOR)
        route_title.place(relx=0.91, rely=0.03, anchor="center")

        # -------------------- جدول --------------------
        columns = [ "توضیحات", "قیمت کل", "قیمت فروش","علی الحساب / قطعی", "وزن", "تاریخ فروش", "خریدار", "نام کالا", "کد کالا"]
        column_widths = {
            "کد کالا": 30,
            "نام کالا": 100,
            "خریدار": 100,
            "تاریخ فروش": 80,
            "وزن": 80,
            "علی الحساب / قطعی": 100,
            "قیمت فروش": 100,
            "قیمت کل": 100,
            "توضیحات": 100,
        }

        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings")
        self.tree.place(relx=0.03, rely=0.15, relwidth=0.94, relheight=0.7)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=column_widths.get(col, 100), anchor="center")

        # اسکرول‌بار عمودی
        scrollbar = ttk.Scrollbar(self.tree, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.place(relx=0.978, rely=0.06, relheight=0.93)

        # -------------------- دکمه‌ها --------------------
        add_button = CTkButton(
            main_frame,
            text="ثبت فروش جدید",
            font=font.SECONDARY_BUTTON,
            fg_color=colors.ACCENT_COLOR,
            hover_color=colors.HOVER_COLOR,
            text_color="white",
            width=150,
            height=37,
            command=self.open_add_popup
        )
        add_button.place(relx=0.11, rely=0.94, anchor="center")

    # -------------------- بارگذاری اطلاعات در جدول --------------------
    def load_table(self):
        # پاک کردن جدول قبل از بارگذاری جدید
        for item in self.tree.get_children():
            self.tree.delete(item)

        # گرفتن داده‌ها از دیتابیس
        bl_sales = BLLSales()
        all_sales = bl_sales.SelectAll(BESales)

        # پر کردن جدول
        for s in all_sales:
            self.tree.insert(
                "",
                "end",
                values=[
                    s.sales_description,
                    s.sales_total_price,
                    s.sales_price,
                    s.sales_weight_type,
                    s.sales_weight,
                    s.sales_date,
                    s.sales_customer_name,
                    s.sales_product_name,
                    s.id
                ]
            )

    # -------------------- باز کردن پاپ‌آپ ثبت فروش --------------------
    def open_add_popup(self):
        SalesPopup(self)

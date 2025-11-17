from tkinter import ttk

from customtkinter import *

from BE.bepurchase import BEPurchase
from BLL.bllpurchase import BLLPurchase
from PL.screens.popup.popup_purchase import PurchasesPopup
from PL.styles import colors, font


class PurchasesScreen(CTkToplevel):
    def __init__(self, master):
        super().__init__(master, fg_color=colors.MAIN_BG)
        self.master = master
        self.create_win()
        self.create_widget()
        self.load_table()

    def create_win(self):
        self.geometry("1000x600+300+100")
        self.title("مدیریت خرید")
        self.grab_set()
        self.lift()

    def create_widget(self):
        # ------------------------------ فریم اصلی ------------------------------
        main_frame = CTkFrame(self, fg_color=colors.SECONDARY_BG)
        main_frame.place(relwidth=1, relheight=1)

        # ------------------------------ عنوان فرم ------------------------------
        title = CTkLabel(main_frame, text="ثبت خرید", font=font.TITLE_FONT,
                         text_color=colors.TEXT_COLOR)
        title.place(relx=0.5, rely=0.05, anchor="center")

        route_title = CTkLabel(main_frame, text="داشبورد > ثبت خرید", font=font.ROUT_FONT,
                               text_color=colors.TEXT_COLOR)
        route_title.place(relx=0.91, rely=0.03, anchor="center")

        # ------------------------------ جدول کالاها ------------------------------
        columns = ["توضیحات", "قیمت کل", "قیمت خرید", "علی الحساب / قطعی", "وزن", "تاریخ خرید", "فروشنده", "نام کالا",
                   "کد کالا"]
        column_widths = {
            "توضیحات": 100,
            "قیمت کل": 100,
            "قیمت خرید": 100,
            "علی الحساب / قطعی": 100,
            "وزن": 80,
            "تاریخ خرید": 80,
            "فروشنده": 100,
            "نام کالا": 100,
            "کد کالا": 30,
        }
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings")
        self.tree.place(relx=0.03, rely=0.15, relwidth=0.94, relheight=0.7)
        for cols in columns:
            self.tree.heading(cols, text=cols)
            self.tree.column(cols, width=column_widths.get(cols), anchor="center")
        # اضافه کردن اسکرول‌بار عمودی
        scrollbar = ttk.Scrollbar(self.tree, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.place(relx=0.978, rely=0.06, relheight=0.93)

        # ------------------------------ دکمه ها ------------------------------
        add_button = CTkButton(main_frame, text="ثبت خرید جدید", font=font.SECONDARY_BUTTON,
                               fg_color=colors.ACCENT_COLOR, hover_color=colors.HOVER_COLOR,
                               text_color="white", width=150, height=37, command=self.open_add_popup)
        add_button.place(relx=0.11, rely=0.94, anchor="center")

    def load_table(self):
        # اول جدول رو پاک میکنیم
        for item in self.tree.get_children():
            self.tree.delete(item)

        # بعد به جدول اضافه میکنیم. البته اول ازش نمونه میگیریم، بعد تابع خواندن تمام اعضاش رو صدا میزنیم
        bl_purchase = BLLPurchase()
        allPurchase = bl_purchase.SelectAll(BEPurchase)

        for p in allPurchase:
            self.tree.insert("", "end",
                             values=[p.purchase_description, p.purchase_total_price, p.purchase_price,
                                     p.purchase_weight_type, p.purchase_weight, p.purchase_date,p.purchase_seller_name,p.purchase_product_name,p.id])

    def open_add_popup(self):
        PurchasesPopup(self)

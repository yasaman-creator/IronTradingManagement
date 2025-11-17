from tkinter import messagebox

import jdatetime
from customtkinter import *

from BE.bepeople import BEPerson
from BE.beproduct import BEProduct
from BE.bepurchase import BEPurchase
from BLL.bllpeople import BLLPeople
from BLL.bllproducts import BLLProducts
from BLL.bllpurchase import BLLPurchase
from PL.screens.popup.popup_addProducts import ProductsPopup
from PL.styles import colors, font


class PurchasesPopup(CTkToplevel):
    def __init__(self, parent_screen):
        super().__init__(parent_screen, fg_color=colors.MAIN_BG)
        self.parent_screen = parent_screen
        self.added_to_table = False
        self.create_win()
        self.create_widget()

    # ------------------ تنظیمات اولیه پنجره ------------------
    def create_win(self):
        self.geometry("700x520+500+150")
        self.title("افزودن خرید")
        self.transient(self.parent_screen)
        self.grab_set()
        self.focus()
        self.lift()

    # ------------------ ویجت‌ها ------------------
    def create_widget(self):
        main_frame = CTkFrame(self, fg_color=colors.SECONDARY_BG, corner_radius=12)
        main_frame.pack(fill="both", expand=True, padx=15, pady=15)

        # ============================================================
        # گروه ۱ : انتخاب کالا
        # ============================================================
        CTkLabel(main_frame, text=": انتخاب کالا", font=font.POPUP_FONT, text_color=colors.TEXT_COLOR).place(
            relx=0.85, rely=0.08)
        self.product_var = StringVar(value="انتخاب کنید")
        self.product_cb = CTkComboBox(main_frame, variable=self.product_var,
                                      values=self.get_products_list(),
                                      width=200, state="readonly", justify="center",
                                      font=font.POPUP_FONT)
        self.product_cb.place(relx=0.53, rely=0.08)

        CTkButton(main_frame, text="افزودن کالای جدید", font=font.SECONDARY_BUTTON,
                  fg_color=colors.ACCENT_COLOR, hover_color=colors.HOVER_COLOR,
                  text_color="white", width=130, height=30,
                  command=self.add_product).place(relx=0.3, rely=0.08)

        # ============================================================
        # گروه ۲ : فروشنده و تاریخ خرید
        # ============================================================
        CTkLabel(main_frame, text=": فروشنده", font=font.POPUP_FONT, text_color=colors.TEXT_COLOR).place(
            relx=0.85, rely=0.2)
        self.seller_var = StringVar(value="انتخاب کنید")
        CTkComboBox(main_frame, variable=self.seller_var, values=self.get_seller_list(),
                    width=200, state="readonly", justify="center",
                    font=font.POPUP_FONT).place(relx=0.53, rely=0.2)

        CTkLabel(main_frame, text=": تاریخ خرید", font=font.POPUP_FONT, text_color=colors.TEXT_COLOR).place(
            relx=0.38, rely=0.2)
        self.date_var = StringVar(value=self.get_shamsiDate())
        CTkEntry(main_frame, textvariable=self.date_var, width=120, justify="center",
                 font=font.POPUP_FONT).place(relx=0.18, rely=0.2)

        # ============================================================
        # گروه ۳ : وزن و نوع خرید
        # ============================================================
        CTkLabel(main_frame, text=": وزن", font=font.POPUP_FONT, text_color=colors.TEXT_COLOR).place(
            relx=0.85, rely=0.32)
        self.weight_var = StringVar(value="1")
        weight_entry = CTkEntry(main_frame, textvariable=self.weight_var, width=120,
                                justify="center", font=font.POPUP_FONT)
        weight_entry.place(relx=0.65, rely=0.32)
        weight_entry.configure(validate="key", validatecommand=(self.register(self.validate_int), "%P"))
        weight_entry.bind("<FocusOut>", lambda e: self.reset_default(self.weight_var, "1"))

        self.weight_type = StringVar(value="")
        CTkRadioButton(main_frame, text="علی الحساب", variable=self.weight_type,
                       value="علی الحساب", font=font.POPUP_FONT,
                       text_color=colors.TEXT_COLOR).place(relx=0.45, rely=0.32)
        CTkRadioButton(main_frame, text="قطعی", variable=self.weight_type,
                       value="قطعی", font=font.POPUP_FONT,
                       text_color=colors.TEXT_COLOR).place(relx=0.3, rely=0.32)

        # ============================================================
        # گروه ۴ : قیمت خرید
        # ============================================================
        CTkLabel(main_frame, text=": قیمت خرید", font=font.POPUP_FONT, text_color=colors.TEXT_COLOR).place(
            relx=0.85, rely=0.45)
        self.price_var = StringVar(value="0")
        price_entry = CTkEntry(main_frame, textvariable=self.price_var, width=120, justify="center",
                               font=font.POPUP_FONT)
        price_entry.place(relx=0.65, rely=0.45)
        price_entry.configure(validate="key", validatecommand=(self.register(self.validate_int), "%P"))
        price_entry.bind("<FocusOut>", lambda e: self.reset_default(self.price_var, "0"))
        CTkLabel(main_frame, text="(ریال)", font=font.POPUP_FONT, text_color=colors.TEXT_COLOR).place(
            relx=0.58, rely=0.45)

        # ============================================================
        # گروه ۵ : توضیحات
        # ============================================================
        CTkLabel(main_frame, text=": توضیحات", font=font.POPUP_FONT, text_color=colors.TEXT_COLOR).place(
            relx=0.85, rely=0.6)
        self.description_entry = CTkTextbox(main_frame, font=font.POPUP_FONT,
                                            height=100, width=500)
        self.description_entry.place(relx=0.08, rely=0.6)

        # ============================================================
        # دکمه ذخیره
        # ============================================================
        CTkButton(main_frame, text="ذخیره", font=font.SECONDARY_BUTTON,
                  fg_color=colors.ACCENT_COLOR, hover_color=colors.HOVER_COLOR,
                  text_color="white", width=120, height=35,
                  command=self.add_product_to_table).place(relx=0.1, rely=0.92, anchor="center")

    # --------------------- توابع کمکی ---------------------
    def get_shamsiDate(self):
        now = jdatetime.datetime.now()
        return now.strftime("%Y-%m-%d")

    def get_seller_list(self):
        bl_people = BLLPeople()
        all_people = bl_people.SelectAll(BEPerson)
        return [p.person_name for p in all_people]

    def get_products_list(self):
        bl_products = BLLProducts()
        all_products = bl_products.SelectAll(BEProduct)
        return [p.product_name for p in all_products]

    def validate_int(self, new_value):
        if new_value == "":
            return True
        try:
            int(new_value)
            return True
        except ValueError:
            return False

    def reset_default(self, var, default):
        if var.get() == "":
            var.set(default)

    def add_product(self):
        ProductsPopup(self)

    def refresh_products_list(self):
        self.product_cb.configure(values=self.get_products_list())

    # --------------------- افزودن و ذخیره در دیتابیس ---------------------
    def add_product_to_table(self):
        self.product_name = self.product_var.get().strip()
        self.seller_name = self.seller_var.get().strip()
        self.date = self.date_var.get().strip()
        self.weight = int(self.weight_var.get())
        self.type = self.weight_type.get()
        self.price = int(self.price_var.get())
        self.total_price = self.weight * self.price
        self.desc = self.description_entry.get("0.0", "end").strip()

        # اعتبارسنجی ورودی‌ها
        if self.product_name == "انتخاب کنید":
            messagebox.showerror("هشدار", "اسم کالا را انتخاب کنید")
        elif self.seller_name == "انتخاب کنید":
            messagebox.showerror("هشدار", "اسم فروشنده را انتخاب کنید")

        elif self.weight <= 0:
            messagebox.showerror("هشدار", "لطفا مقدار وزن را وارد کنید")
        elif self.type == "":
            messagebox.showerror("هشدار", "لطفا نوع خرید را مشخص کنید")
        elif self.price <= 0:
            messagebox.showerror("هشدار", "لطفا مقدار قیمت را وارد کنید")

        else:
            # افزودن به دیتابیس
            obj_be_purchase = BEPurchase(
                self.product_name, self.seller_name,
                self.date, self.weight, self.type, self.price, self.total_price, self.desc
            )
            obj_bl_purchase = BLLPurchase()
            obj_bl_purchase.Insert(obj_be_purchase)

            # ریفرش جدول اصلی
            self.parent_screen.load_table()
            messagebox.showinfo("ثبت", "اطلاعات خرید با موفقیت ثبت شد.")
            self.destroy()

from tkinter import ttk

from customtkinter import *
from tkinter import messagebox
from BE.beproduct import BEProduct
from BLL.bllproducts import BLLProducts
from PL.screens.popup.popup_addProducts import ProductsPopup
from PL.screens.popup.popup_searchProducts import SearchPopup
from PL.styles import colors, font


class ProductsScreen(CTkToplevel):
    def __init__(self, master):
        super().__init__(master, fg_color=colors.MAIN_BG)
        self.master = master
        self.create_win()
        self.create_widget()
        self.load_table()
        self.select_id=None

    def create_win(self):
        self.geometry("1000x600+300+100")
        self.title("مدیریت کالاها")
        self.transient(self.master)
        self.grab_set()
        self.lift()

    def create_widget(self):
        # ------------------------------ فریم اصلی ------------------------------
        main_frame = CTkFrame(self, fg_color=colors.SECONDARY_BG)
        main_frame.place(relwidth=1, relheight=1)

        # ------------------------------ عنوان فرم ------------------------------
        title = CTkLabel(main_frame, text="مدیریت کالا", font=font.TITLE_FONT,
                         text_color=colors.TEXT_COLOR)
        title.place(relx=0.5, rely=0.05, anchor="center")

        route_title = CTkLabel(main_frame, text="داشبورد > مدیریت کالا", font=font.ROUT_FONT,
                               text_color=colors.TEXT_COLOR)
        route_title.place(relx=0.91, rely=0.03, anchor="center")

        # ------------------------------ جدول کالاها ------------------------------
        columns = ["شناسه سامانه مؤدیان","شرح کالا", "کارخانه تولیدکننده", "واحد اندازه گیری", "نام کالا", "کد کالا"]
        column_widths = {
            "کد کالا": 50,
            "نام کالا": 150,
            "واحد اندازه گیری": 40,
            "کارخانه تولیدکننده": 120,
            "شرح کالا": 120,
            "شناسه سامانه مؤدیان":120
        }
        self.tree = ttk.Treeview(main_frame, columns=columns, show="headings")
        self.tree.place(relx=0.03, rely=0.15, relwidth=0.94, relheight=0.7)
        for cols in columns:
            self.tree.heading(cols, text=cols)
            self.tree.column(cols, width=column_widths.get(cols), anchor="center")

        # وقتی برای bindکردن، <1> میزاریم، دوبار هرردیفی رو میاره
        self.tree.bind("<<TreeviewSelect>>",self.onRow_click)

        # اضافه کردن اسکرول‌بار عمودی
        scrollbar = ttk.Scrollbar(self.tree, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.place(relx=0.978, rely=0.06, relheight=0.93)

        # ------------------------------ دکمه ها ------------------------------
        add_button = CTkButton(main_frame, text="افزودن کالا", font=font.SECONDARY_BUTTON,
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
        # اول حذف کردن دیتاهای جدول
        for item in self.tree.get_children():
            self.tree.delete(item)

        bl_products = BLLProducts()
        allProducts = bl_products.SelectAll(BEProduct)
        # بعد اضافه کردن اطلاعات از دیتابیس به جدول
        for p in allProducts:
            self.tree.insert("", "end",
                             values=[p.product_moadian, p.product_describe,p.product_factory, p.product_unit,
                                     p.product_name, p.id])

    def onRow_click(self, event):
        select_item=self.tree.selection()
        if select_item:
            row=self.tree.item(select_item,"values")
            self.select_id=row[5]
            print(row)

    def open_add_popup(self):
        ProductsPopup(self)  # پرنت واقعی، اینکه self.master باشه اشتباهه و میره به root اصلی

    def open_search_popup(self):
        SearchPopup(self, self.perform_search)

    def perform_search(self, search_value):
        bl_people = BLLProducts()
        results = bl_people.Search(BEProduct, search_value)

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
                             values=[p.product_moadian, p.product_describe,
                                     p.product_factory, p.product_unit, p.product_name, p.id])

    def open_update(self):
        if self.select_id is None:
            messagebox.showwarning("توجه", "یک سطر را جهت ویرایش انتخاب کنید")
        else:

            bl_products = BLLProducts()
            product=bl_products.SelectById(BEProduct,self.select_id)
            if product:
                product_data=[
                    product.product_moadian,
                    product.product_describe,
                    product.product_factory,
                    product.product_unit,
                    product.product_name,
                    product.id
                ]
                ProductsPopup(self,product_data=product_data)

    def delete_row(self):
        if self.select_id is None:
            messagebox.showwarning("توجه","یک سطر را جهت حذف انتخاب کنید")
        else:
            question=messagebox.askyesno("توجه", "ایا مطمئن هستید که میخواهید کالا را حذف کنید؟")
            if question:
                bl_products = BLLProducts()
                bl_products.Delete(BEProduct,self.select_id)
                self.load_table()
                messagebox.showinfo("حذف", "کالا با موفقیت حذف شد")

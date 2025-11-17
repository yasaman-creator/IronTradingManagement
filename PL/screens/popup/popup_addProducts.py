from tkinter import messagebox

from customtkinter import *

from BE.beproduct import BEProduct
from BLL.bllproducts import BLLProducts
from PL.styles import colors, font


class ProductsPopup(CTkToplevel):
    def __init__(self, parent_screen,product_data=None):
        super().__init__(parent_screen, fg_color=colors.MAIN_BG)
        self.parent_screen = parent_screen
        self.create_win()
        self.create_widget()
        self.product_data = product_data
        if self.product_data:
            self.fill_fields()

    def create_win(self):
        self.geometry("430x320+700+200")
        self.title("افزودن کالا")
        self.transient(self.parent_screen)  # پاپ اپ همیشه بالای parent میمونه
        self.grab_set()
        self.focus()  # فوکوس به پاپ اپ
        self.lift()

    def create_widget(self):
        # ------------------------------ فریم اصلی ------------------------------
        main_frame = CTkFrame(self, fg_color=colors.SECONDARY_BG, corner_radius=12)
        main_frame.pack(fill="both", expand=True, padx=15, pady=15)
        # ------------------------------ اعضای داخلی فریم ------------------------------
        CTkLabel(main_frame, text=" :کالا", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(relx=0.61,
                                                                                                          rely=0.1)
        self.nameEntryVar = StringVar()
        self.name_entry = CTkEntry(main_frame, textvariable=self.nameEntryVar, font=font.POPUP_FONT, width=200)
        self.name_entry.place(relx=0.11, rely=0.1)

        CTkLabel(main_frame, text=" :واحد اندازه گیری", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(relx=0.61,
                                                                                                      rely=0.25)
        self.unitEntryVar = StringVar()
        self.unit_entry = CTkEntry(main_frame, textvariable=self.unitEntryVar, font=font.POPUP_FONT, width=100)
        self.unit_entry.place(relx=0.35, rely=0.25)

        CTkLabel(main_frame, text=" :کارخانه تولیدکننده", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(
            relx=0.61, rely=0.4)
        self.factoryVar = StringVar()
        self.factory_entry = CTkEntry(main_frame, textvariable=self.factoryVar, font=font.POPUP_FONT, width=200)
        self.factory_entry.place(relx=0.11, rely=0.4)

        CTkLabel(main_frame, text=" :شرح کالا", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(
            relx=0.61, rely=0.55)
        self.describeVar = StringVar()
        self.describe_entry = CTkEntry(main_frame, textvariable=self.describeVar, font=font.POPUP_FONT, width=200)
        self.describe_entry.place(relx=0.11, rely=0.55)

        CTkLabel(main_frame,text=" :شناسه سامانه مؤدیان",text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(relx=0.61, rely=0.7)
        self.moadianVar = StringVar()
        self.moadian_entry=CTkEntry(main_frame,textvariable=self.moadianVar, font=font.POPUP_FONT, width=200)
        self.moadian_entry.place(relx=0.11, rely=0.7)
        # برای entry, سلف self گذاشتم تا از بیرون هم قابل دسترسی باشن و بشه دیتا ذخیره کرد
        # (وقتی self نباشه، فقط داخل تابع create_widget هستن و بیرون دیده نمی‌شن)

        # ------------------------------ دکمه ها ------------------------------
        save_btn = CTkButton(main_frame, text="ذخیره", font=font.SECONDARY_BUTTON, fg_color=colors.ACCENT_COLOR,
                             hover_color=colors.HOVER_COLOR, text_color="white", width=100, height=32,
                             command=self.on_click_save)
        save_btn.place(relx=0.15, rely=0.9, anchor=CENTER)


    def fill_fields(self):
        self.select_id=self.product_data[5]
        self.nameEntryVar.set(self.product_data[4])
        self.unitEntryVar.set(self.product_data[3])
        self.factoryVar.set(self.product_data[2])
        self.describeVar.set(self.product_data[1])
        self.moadianVar.set(self.product_data[0])


    def on_click_save(self):
        try:
            name = self.nameEntryVar.get()
            unit = self.unitEntryVar.get()
            factory = self.factoryVar.get()
            describe = self.describeVar.get()
            moadian = self.moadianVar.get()

            if name == "":
                messagebox.showerror("اخطار", "نام کالا را وارد کنید")
            elif unit == "":
                messagebox.showerror("اخطار", 'واحد کالا را مشخص کنید')
            elif factory == "":
                messagebox.showerror("اخطار", "کارخانه تولیدکننده را مشخص کنید")
            elif describe == "":
                messagebox.showerror("اخطار", "شرح کالا را وارد کنید")
            else:
                obj_beProducts = BEProduct(name, unit, factory, describe, moadian)
                obj_blProducts = BLLProducts()

                if self.product_data:
                    obj_beProducts.id=self.select_id
                    obj_blProducts.Update(BEProduct,
                                          obj_beProducts.id,
                                          product_name=name,
                                          product_unit=unit,
                                          product_factory=factory,
                                          product_describe=describe,
                                          product_moadian=moadian,
                                          )
                    messagebox.showinfo("ویرایش","اطلاعات کالا با موفقیت ویرایش شد")
                else:
                    obj_blProducts.Insert(obj_beProducts)
                    messagebox.showinfo("ثبت", "کالا با موفقیت به لیست اضافه شد")

            # ✅ اینجا بستگی داره از کجا باز شده باشه
            if hasattr(self.parent_screen, "load_table"):
                self.parent_screen.load_table()

            if hasattr(self.parent_screen, "refresh_products_list"):
                self.parent_screen.refresh_products_list()


            self.destroy()
        except Exception as e:
            messagebox.showerror("خطا", f"مشکلی پیش آمد:\n{e}")

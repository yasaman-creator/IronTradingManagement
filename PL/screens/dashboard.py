from PIL import Image
from customtkinter import *
from customtkinter import CTkImage

from PL.screens.contracts import ContractsScreen
from PL.screens.inventory import InventoryScreen
from PL.screens.people import PeopleScreen
from PL.screens.products import ProductsScreen
from PL.screens.purchase import PurchasesScreen
from PL.screens.reminders import RemindersScreen
from PL.screens.reports import ReportsScreen
from PL.screens.sales import SalesScreen
from PL.styles import colors, font


class Dashboard(CTkFrame):
    def __init__(self, master):  # پنجره اصلی برنامه که این داشبورد، برای نشون دادن داشبورد داخلش
        super().__init__(master,
                         fg_color=colors.MAIN_BG)  # بیا از پدر (CTkFrame) بخواه که یه فریم بسازه و رنگش هم اینه ک نوشتم
        self.master = master
        self.place(x=0, y=0, relwidth=1, relheight=1)  # این فریم رو درکل پنجره نشون بده، با اندازه کامل
        self.load_logo()
        self.create_menu()

        # بارگزاری لوگو

    def load_logo(self):
        logo_image = CTkImage(Image.open("PL/assets/logo/yas-1 (1).png"), size=(119, 70))
        logo_label = CTkLabel(self, image=logo_image, text="")
        logo_label.place(x=10, y=10)

        # ساخت دکمه های منو با متن و آیکن و جایگاه مشخص و تابع مشخص

    def create_menu(self):
        button_data = [
            ("مدیریت کالا", "goods.png", 90, self.productsPage, False),
            ("مشتریان", "people.png", 170, self.peoplePage, False),
            ("ثبت خرید", "sales.png", 250, self.purchasePage, False),
            ("ثبت فروش", "purchase.png", 330, self.salesPage, False),
            ("مدیریت انبار", "storeroom.png", 410, self.inventoryPage, True),
            ("گزارش ها", "reports.png", 490, self.reportsPage, True),
            ("یادآورها", "cross-icon.png", 570, self.reminderPage, True),
            ("تنظیمات", "cross-icon.png", 650, self.contractsPage, True),
        ]

        for text, icon_path, y_pos, command, disabled in button_data:
            icon = CTkImage(Image.open(f"PL/assets/icons/{icon_path}"), size=(25, 25))

            button = CTkButton(
                self,
                text=text,
                image=icon,
                compound="right",
                font=font.Dashboard_BUTTON,
                fg_color=colors.SECONDARY_BG,
                hover_color=colors.ACCENT_COLOR,
                text_color=colors.TEXT_COLOR,
                state="disabled" if disabled else "normal",
                width=220,
                height=50,
                command=command
            )
            button.place(relx=0.8, y=y_pos)

    def productsPage(self):
        ProductsScreen(self.master)

    def peoplePage(self):
        PeopleScreen(self.master)

    def purchasePage(self):
        PurchasesScreen(self.master)

    def salesPage(self):
        SalesScreen(self.master)

    def inventoryPage(self):
        InventoryScreen(self.master)

    def contractsPage(self):
        ContractsScreen(self.master)

    def reminderPage(self):
        RemindersScreen(self.master)

    def reportsPage(self):
        ReportsScreen(self.master)

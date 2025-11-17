from tkinter import messagebox

from customtkinter import *

from BE.bepeople import BEPerson
from BLL.bllpeople import BLLPeople
from PL.styles import colors, font


class AddPopup(CTkToplevel):
    def __init__(self, parent_screen, person_data=None):
        super().__init__(parent_screen, fg_color=colors.MAIN_BG)
        self.parent_screen = parent_screen
        self.person_data = person_data
        self.create_win()
        self.create_widget()
        if self.person_data:
            self.fill_fields()

    def create_win(self):
        self.geometry("750x520+500+150")
        self.title("افزودن مشتری")
        self.transient(self.parent_screen)
        self.grab_set()
        self.focus()
        self.lift()

    def create_widget(self):
        # ------------------------------ فریم اصلی ------------------------------
        main_frame = CTkFrame(self, fg_color=colors.SECONDARY_BG, corner_radius=12)
        main_frame.pack(fill="both", expand=True, padx=15, pady=15)

        # ------------------------------ فریم راست: اطلاعات اصلی ------------------------------
        right_frame = CTkFrame(main_frame, fg_color=colors.SECONDARY_BG)
        right_frame.place(relx=0.53, rely=0.05, relwidth=0.45, relheight=0.85)

        CTkLabel(right_frame, text=": نام شرکت \n/ شخص", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(
            relx=0.7, rely=0.05)
        self.name_entry = CTkEntry(right_frame, width=180, justify=CENTER, font=font.POPUP_FONT)
        self.name_entry.place(relx=0.1, rely=0.05)

        # ------------------------------ نوع شخص ------------------------------
        CTkLabel(right_frame, text=": نوع", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(
            relx=0.7, rely=0.18)
        self.user_type = StringVar(value="")
        CTkRadioButton(right_frame, text="حقیقی", variable=self.user_type, value="حقیقی",
                       text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(relx=0.4, rely=0.18)
        CTkRadioButton(right_frame, text="حقوقی", variable=self.user_type, value="حقوقی",
                       text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(relx=0.09, rely=0.18)

        # ------------------------------ شماره تماس ------------------------------
        CTkLabel(right_frame, text=": شماره تماس", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(
            relx=0.7, rely=0.32)
        vcmd = self.register(lambda P: P.isdigit() or P == "")
        self.phone_entry = CTkEntry(right_frame, validate="key", validatecommand=(vcmd, "%P"),
                                    width=180, justify=CENTER, font=font.POPUP_FONT)
        self.phone_entry.place(relx=0.1, rely=0.32)

        # ------------------------------ نام معرف ------------------------------
        CTkLabel(right_frame, text=": نام معرف", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(
            relx=0.7, rely=0.45)
        self.reagent_entry = CTkEntry(right_frame, width=180, justify=CENTER, font=font.POPUP_FONT)
        self.reagent_entry.place(relx=0.1, rely=0.45)

        # ------------------------------ شناسه ملی ------------------------------
        CTkLabel(right_frame, text=": شناسه ملی", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(
            relx=0.7, rely=0.58)
        self.national_id_entry = CTkEntry(right_frame, width=180, justify=CENTER, font=font.POPUP_FONT)
        self.national_id_entry.place(relx=0.1, rely=0.58)

        # ------------------------------ کد پستی ------------------------------
        CTkLabel(right_frame, text=": کد پستی", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(
            relx=0.7, rely=0.71)
        self.postal_code_entry = CTkEntry(right_frame, width=180, justify=CENTER, font=font.POPUP_FONT)
        self.postal_code_entry.place(relx=0.1, rely=0.71)

        # ------------------------------ فریم چپ: آدرس و توضیحات ------------------------------
        left_frame = CTkFrame(main_frame, fg_color=colors.SECONDARY_BG)
        left_frame.place(relx=0.05, rely=0.05, relwidth=0.45, relheight=0.85)

        # آدرس
        CTkLabel(left_frame, text=": آدرس", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(relx=0.8,
                                                                                                      rely=0.05)
        self.address_entry = CTkTextbox(left_frame, font=font.POPUP_FONT, height=150, width=230)
        self.address_entry.place(relx=0.1, rely=0.12)

        # توضیحات
        CTkLabel(left_frame, text=": توضیحات", text_color=colors.TEXT_COLOR, font=font.POPUP_FONT).place(relx=0.75,
                                                                                                         rely=0.5)
        self.description_entry = CTkTextbox(left_frame, font=font.POPUP_FONT, height=120, width=230)
        self.description_entry.place(relx=0.1, rely=0.57)

        # ------------------------------ دکمه ذخیره ------------------------------
        save_btn = CTkButton(main_frame, text="ذخیره", font=font.SECONDARY_BUTTON,
                             fg_color=colors.ACCENT_COLOR, hover_color=colors.HOVER_COLOR,
                             text_color="white", width=120, height=36,
                             command=self.on_click_save)
        save_btn.place(relx=0.5, rely=0.94, anchor=CENTER)

    def fill_fields(self):

        self.description_entry.insert("1.0", self.person_data[0])
        self.address_entry.insert("1.0", self.person_data[1])
        self.postal_code_entry.insert("1.0", self.person_data[2])
        self.national_id_entry.insert("1.0", self.person_data[3])
        self.reagent_entry.insert("1.0", self.person_data[4])
        self.phone_entry.insert(0, self.person_data[5])
        self.user_type.set(self.person_data[6])
        self.name_entry.insert(0, self.person_data[7])
        self.select_id = self.person_data[8]

    def on_click_save(self):
        #در Textbox همیشه باید با "1.0" و "end" خونده بشه
        # در Entry همیشه با .get() خالی کفایت می‌کنه چون تک‌ خطیه
        name = self.name_entry.get().strip()
        kind = self.user_type.get()
        national_id = self.national_id_entry.get().strip()
        postal_code = self.postal_code_entry.get().strip()
        phone = self.phone_entry.get().strip()
        reagent = self.reagent_entry.get().strip()
        address = self.address_entry.get("1.0", "end").strip()
        description = self.description_entry.get("1.0", "end").strip()

        if name == "":
            messagebox.showerror("اخطار", "لطفا نام شخص یا شرکت را وارد کنید")
        elif kind == "":
            messagebox.showerror("اخطار", "لطفا نوع (حقیقی/حقوقی) را مشخص کنید")
        elif national_id == "":
            messagebox.showerror("اخطار", "لطفا شناسه ملی را وارد کنید")
        elif postal_code == "":
            messagebox.showerror("اخطار", "لطفا کد پستی را وارد کنید")

        else:
            be_people = BEPerson(name, kind, phone, reagent, national_id, postal_code, address, description)
            bl_people = BLLPeople()

            if self.person_data:
                be_people.id = self.select_id
                bl_people.Update(BEPerson, be_people.id,
                                 person_name=name,
                                 person_kind=kind,
                                 person_phone=phone,
                                 person_reagent=reagent,
                                 person_national_id=national_id,
                                 person_postal_code=postal_code,
                                 person_address=address,
                                 person_describe=description)
                messagebox.showinfo("ویرایش", "اطلاعات شخص با موفقیت ویرایش شد")
            else:
                bl_people.Insert(be_people)
                messagebox.showinfo("ثبت", "فرد با موفقیت به لیست اضافه شد")

            self.parent_screen.load_table()
            self.destroy()

from tkinter import *
from tkinter import messagebox
from tkinter.ttk import Combobox
from datetime import datetime
from datetime import timedelta
import pickle
import uuid



place_list = []
button_list = []
place_amount_file = 'amount.dat'
place_file = 'places_states.dat'
filename_user = 'user.dat'
per_dict = {}
username = ''






class Place_Count:
    def __init__(self):
        self.__place_ELECTRO_count = 4
        self.__place_INAVALID_count = 3
        self.__place_NORMAL_count = 6
        self.__place_FAMILY_count = 2

    def get_inv(self):
        return self.__place_INAVALID_count

    def get_fam(self):
        return self.__place_FAMILY_count

    def get_norm(self):
        return self.__place_NORMAL_count

    def get_elec(self):
        return self.__place_ELECTRO_count

    def set_inv(self, count):
        if count.isnumeric():
            self.__place_INAVALID_count = int(count)

    def set_fam(self, count):
        if count.isnumeric():
            self.__place_FAMILY_count = int(count)

    def set_elec(self, count):
        if count.isnumeric():
            self.__place_ELECTRO_count = int(count)

    def set_norm(self, count):
        if count.isnumeric():
            self.__place_NORMAL_count = int(count)




class Place:
    def __init__(self, num):
        self.__place_state = True
        self.__place_number = num

    def get_place_number(self):
        return self.__place_number

    def set_place_number(self, num):
        if num.isnumeric():
            self.__place_state = num

    def get_place_state(self):
        return self.__place_state

    def set_place_state(self, state):    #True or False
        self.__place_state = state






class Order:
    def __init__(self, enter_date, planned_leave_date, parking_type, price):
        self.__order_enter_date = enter_date
        self.__order_leave_date = planned_leave_date
        self.__order_type = parking_type
        self.__order_price = price
        self.__order_id = uuid.uuid4()
        self.__leave_date = ''


    def get_leave(self):
        return self.__leave_date

    def get_enter(self):
        return self.__order_enter_date

    def get_planned_leave(self):
        return self.__order_leave_date

    def get_parking_type(self):
        return self.__order_type

    def get_price(self):
        return self.__order_price

    def get_id(self):
        return self.__order_id

    def set_enter(self, enter_time):
        self.__order_enter_date = enter_time

    def set_leave(self, leave_time):
        self.__leave_date = leave_time

    def set_type(self, place_type):
        self.__order_type = place_type

    def set_price(self, parking_price):
        if parking_price.isnumeric():
            self.__order_price = int(parking_price)

    def set_planned_leave(self, time):
        self.__order_leave_date = time







class Card:
    def __init__(self, expires, card_num, cvv, type):
        pust = ''
        for elem in expires:
            if elem.isnumeric():
                pust += elem
            else:
                break
        if int(pust) >= 10:
            self.__per_exp = expires
        else:
            self.__per_exp = '0' + expires

        self.__per_cardnum = card_num
        self.__per_cvv = cvv
        self.__per_card_type = type
        self.__per_bal = 100


    def get_type(self):
        return self.__per_card_type

    def get_exp(self):
        return self.__per_exp

    def get_num(self):
        return self.__per_cardnum

    def get_cvv(self):
        return self.__per_cvv

    def get_bal(self):
        return self.__per_bal

    def set_bal(self, balance):
        self.__per_bal = balance

    def set_num(self, num):
        if len(num) == 16 and num.isnumeric():
            self.__per_cardnum = num

    def set_cvv(self, cvv_inp):
        if len(cvv_inp) == 3 and cvv_inp.isnumeric():
            self.__per_cvv = cvv_inp

    def set_exp(self, exp_inp):
        if len(exp_inp) == 4 and exp_inp.isnumeric():
            self.__per_exp = exp_inp





class Person:
    def __init__(self, username, name, surname, password, car_number):
        self.__per_username = username
        self.__per_name = name.upper()
        self.__per_surname = surname.upper()
        self.__per_password = password
        self.__per_car = car_number.upper()
        self.__per_order = []
        self.__per_flag = True
        self.__per_cards_list = []
        self.__order_flag = True
        self.__total = 0
        self.__now = 0
        self.__hour = 0
        self.__button_num = 0
        self.__receipt_id = 0
        self.__card_ch = 0
        self.__place_type = ''

    def get_place_type(self):
        return self.__place_type

    def set_place_type(self, type):
        self.__place_type = type

    def get_card_ch(self):
        return self.__card_ch

    def set_card_ch(self, card_num):
        self.__card_ch = card_num

    def get_id(self):
        return self.__receipt_id

    def set_id(self, id):
        self.__receipt_id = id

    def get_button_num(self):
        return self.__button_num

    def set_button_num(self, num):
        self.__button_num = num

    def get_hour(self):
        return self.__hour

    def set_hour(self, hours):
        self.__hour = hours

    def get_now(self):
        return self.__now

    def set_now(self, time):
        self.__now = time

    def get_total(self):
        return self.__total

    def set_total(self, total):
        self.__total = total

    def get_order_flag(self):
        return self.__order_flag

    def set_order_flag(self, flag):
        self.__order_flag = flag

    def add_card(self, expires, card_num, cvv, type):
        self.__per_cards_list.append(Card(expires, card_num, cvv, type))

    def get_card_list(self):
        return self.__per_cards_list

    def get_flag(self):
        return self.__per_flag

    def set_flag(self, bool):
        self.__per_flag = bool

    def get_user_name(self):
        return self.__per_username

    def get_name(self):
        return self.__per_name

    def get_surname(self):
        return self.__per_surname

    def get_password(self):
        return self.__per_password

    def get_car_number(self):
        return self.__per_car

    def set_user_name(self, username_inp):
        if len(username_inp) >= 2:
            self.__per_username = username_inp

    def set_name(self, name_inp):
        if name_inp.isalpha and len(name_inp) >= 2:
            self.__per_name = name_inp.upper()

    def set_surname(self, surname_inp):
        if surname_inp.isalpha() and len(surname_inp) >= 2:
            self.__per_surname = surname_inp.upper()

    def set_password(self, password_inp):
        count_up = 0
        count_low = 0
        count_num = 0
        count_all = 0
        for elem in password_inp:
            if elem.isupper():
                count_up += 1
                count_all += 1
            elif elem.islower():
                count_all += 1
                count_low += 1
            elif elem.isnumeric():
                count_num += 1
                count_all += 1
            else:
                return False
        if count_up >= 1 and count_all >= 8 and count_low >= 1 and count_num >= 1:
            self.__per_password = password_inp
        else:
            return False

    def set_car_number(self, car_inp):
        pust = ''
        count = 0
        for elem in car_inp:
            if count < 2 or 7 >= count >= 4:
                if elem.isnumeric():
                    pust += elem
                    count += 1
                else:
                    return False
            else:
                if elem.isalpha():
                    pust += elem.upper()
                    count += 1
                else:
                    return False
            if count == 2 or count == 4:
                pust += '-'
            if count > 7:
                return False
        else:
            return pust

    def add_order(self, new_order):
        self.__per_order.append(new_order)

    def get_order_list(self):
        return self.__per_order


# me = Person(name='mirjalal', surname='seyidli', username='mirce85', password='H61OoI37', car_number='90-sl-010')
# username = me.get_user_name()
# per_dict[username] = me


place_count = Place_Count()





def signup():
    entry_username.delete(0, END)
    entry_password.delete(0, END)
    frame_login.place_forget()
    frame_sign_up.place(x=0, y=0)



def sign_up_frame():
    global username, per_dict
    flag1 = False
    flag2 = False
    flag3 = False
    flag4 = False
    flag5 = False
    flag6 = False

    if entry_new_password.get() == '' or entry_new_surname.get() == '' or entry_new_car1.get() == '' or entry_new_username.get() == '' or entry_new_name.get() == '' or entry_new_car2.get() == '' or entry_new_car3.get() == '' or entry_new_password_conf.get() == '':
        messagebox.showwarning('Empty!', 'Fill all polls!')
    else:
        if entry_new_username.get() in per_dict.keys():
            entry_new_username.delete(0, END)
            check_mark_label1.config(image='')
            new_username_error.config(text='there is already such person!')
        else:
            if len(entry_new_username.get()) >= 2:
                check_mark_label1.config(image=check_mark_img)
                new_username_error.config(text='')
                flag1 = True
            else:
                entry_new_username.delete(0, END)
                check_mark_label1.config(image='')
                new_username_error.config(text='wrong input!')


        if entry_new_password_conf.get() == entry_new_password.get():
            new_password_conf_error.config(text='')
            check_mark_label3.config(image=check_mark_img)
            flag6 = True
        else:
            entry_new_password_conf.delete(0, END)
            check_mark_label3.config(image='')
            new_password_conf_error.config(text='wrong password!')

        flag = True
        count_up = 0
        count_low = 0
        count_num = 0
        count_all = 0
        for elem in entry_new_password.get():
            if elem.isupper():
                count_up += 1
                count_all += 1
            elif elem.islower():
                count_all += 1
                count_low += 1
            elif elem.isnumeric():
                count_num += 1
                count_all += 1
            else:
                flag = False
                entry_new_password_conf.delete(0, END)
                check_mark_label3.config(image='')
                entry_new_password.delete(0, END)
                new_password_error.config(text='Password include wrong symbols!')
        if flag:
            if count_up >= 1:
                if count_num >= 1:
                    if count_low >= 1:
                        if count_all >= 8:
                            if count_up >= 2 and count_num >= 2 and count_low >= 2:
                                check_mark_label2.config(image=check_mark_img)
                                new_password_error.config(fg='#0b9c2d', text='Your password is difficult!')
                                flag2 = True
                            else:
                                check_mark_label2.config(image=check_mark_img)
                                new_password_error.config(fg='#fcba03', text='Your password is not so difficult!')
                                flag2 = True
                        else:
                            entry_new_password_conf.delete(0, END)
                            check_mark_label3.config(image='')
                            check_mark_label2.config(image='')
                            entry_new_password.delete(0, END)
                            new_password_error.config(text='Password must include not less than 8 symbols!', fg='red')
                    else:
                        entry_new_password_conf.delete(0, END)
                        check_mark_label3.config(image='')
                        check_mark_label2.config(image='')
                        entry_new_password.delete(0, END)
                        new_password_error.config(text='Password must include not less than 1 letter in lowercase!', fg='red')
                else:
                    entry_new_password_conf.delete(0, END)
                    check_mark_label3.config(image='')
                    check_mark_label2.config(image='')
                    entry_new_password.delete(0, END)
                    new_password_error.config(text='Password must include not less than 1 number!', fg='red')
            else:
                entry_new_password_conf.delete(0, END)
                check_mark_label3.config(image='')
                check_mark_label2.config(image='')
                entry_new_password.delete(0, END)
                new_password_error.config(text='Password must include not less than 1 letter in uppercase!', fg='red')




        if entry_new_name.get().isalpha() and len(entry_new_name.get()) >= 2:
            check_mark_label4.config(image=check_mark_img)
            new_name_error.config(text='')
            flag3 = True
        else:
            entry_new_name.delete(0, END)
            check_mark_label4.config(image='')
            new_name_error.config(text='wrong input!')


        if entry_new_surname.get().isalpha() and len(entry_new_surname.get()) >= 2:
            check_mark_label5.config(image=check_mark_img)
            new_surname_error.config(text='')
            flag4 = True
        else:
            entry_new_surname.delete(0, END)
            check_mark_label5.config(image='')
            new_surname_error.config(text='wrong input!')


        flag_car = True
        for elem in per_dict.values():
            if entry_new_car1.get() + '-' + entry_new_car2.get().upper() + '-' + entry_new_car3.get() == elem.get_car_number():
                flag_car = False
                entry_new_car1.delete(0, END)
                entry_new_car2.delete(0, END)
                entry_new_car3.delete(0, END)
                check_mark_label6.config(image='')
                new_car_error.config(text='there is already such car!')
        if flag_car:
            if len(entry_new_car1.get()) == 2 and entry_new_car1.get().isnumeric():
                if len(entry_new_car2.get()) == 2 and entry_new_car2.get().isalpha():
                    if len(entry_new_car3.get()) == 3 and entry_new_car3.get().isnumeric():
                        check_mark_label6.config(image=check_mark_img)
                        new_car_error.config(text='')
                        flag5 = True
                    else:
                        check_mark_label6.config(image='')
                        entry_new_car3.delete(0, END)
                        new_car_error.config(text='wrong input!')
                else:
                    check_mark_label6.config(image='')
                    entry_new_car2.delete(0, END)
                    new_car_error.config(text='wrong input!')
            else:
                check_mark_label6.config(image='')
                entry_new_car1.delete(0, END)
                new_car_error.config(text='wrong input!')

        if flag1 and flag2 and flag3 and flag4 and flag5 and flag6:
            temp_per = Person(name=entry_new_name.get(), surname=entry_new_surname.get(), password=entry_new_password.get(), username=entry_new_username.get(), car_number=entry_new_car1.get() + '-' + entry_new_car2.get() + '-' + entry_new_car3.get())
            per_dict[entry_new_username.get()] = temp_per
            frame_sign_up.place_forget()
            frame_login.pack(fill=BOTH)
            username = entry_new_username.get()
            with open(filename_user, 'wb') as file:
                pickle.dump(per_dict, file)




def return1():
    frame_sign_up.place_forget()
    frame_login.pack(fill=BOTH)


# +++++
def login():
    global username, temp_list1
    flag = True
    if entry_username.get() != '' and entry_password.get() != '':
        if entry_username.get() in per_dict.keys():
            if entry_password.get() == per_dict[entry_username.get()].get_password():
                username = entry_username.get()
                entry_password.delete(0, END)
                entry_username.delete(0, END)
                menu_nickname.config(text=username)
                menu_label.config(text='WELCOME ' + username + '!' + '\n\n Let`s get into it!')
                frame_login.place_forget()
                frame_menu.place(x=0, y=0)
                for elem1 in per_dict[username].get_card_list():
                    card_listbox.insert(END, elem1.get_type() + '    ' + elem1.get_num())

                listbox_history.delete(0, END)
                for elem2 in per_dict[username].get_order_list():
                    listbox_history.insert(END, elem2.get_parking_type() + '  ' + elem2.get_enter() + '  ' + str(elem2.get_id()))



                for elem in per_dict[username].get_card_list():
                    temp_list1.append(elem.get_type() + ' ' + elem.get_num())
                else:
                    combo_card['values'] = temp_list1

            else:
                password_error.config(text='incorrect password!')
                name_error.config(text='')
                messagebox.showwarning('WRONG!', 'Incorrect Password!')

        else:
            entry_password.delete(0, END)
            name_error.config(text='incorrect login!')
            password_error.config(text='')
            messagebox.showwarning('WRONG!', 'Incorrect Login!')

    else:
        if entry_username.get() == '':
            name_error.config(text='fill name poll!')
        if entry_password.get() == '':
            password_error.config(text='fill password poll!')
        messagebox.showwarning('WARNING!', 'Fill all polls!')




def order_history():
    frame_menu_res2.place_forget()
    card_frame.place_forget()
    frame_profile.place_forget()
    frame_order.place_forget()
    frame_ch_password.place_forget()
    frame_history_details.place_forget()
    frame_history.place(relx=0.179, rely=0)







def make_order():
    if per_dict[username].get_flag():
        frame_menu_res2.place_forget()
        frame_history.place_forget()
        frame_profile.place_forget()
        frame_ch_password.place_forget()
        frame_history_details.place_forget()
        card_frame.place(relx=0.179, rely=0)
    else:
        if per_dict[username].get_order_flag():
            frame_menu_res2.place_forget()
            frame_history.place_forget()
            frame_profile.place_forget()
            frame_ch_password.place_forget()
            frame_history_details.place_forget()
            frame_order.place(relx=0.179, rely=0)
        else:
            order_btn.config(text='Stop Parking', activebackground='red', command=stop_parking)
            combo.config(state=DISABLED)
            combo1.config(state=DISABLED)
            combo_card.config(state=DISABLED)
            frame_menu_res2.place_forget()
            frame_history.place_forget()
            frame_profile.place_forget()
            frame_ch_password.place_forget()
            frame_history_details.place_forget()
            frame_order.place(relx=0.179, rely=0)


def add_card():
    global temp_list1, temp_list1
    flag1_card = False
    flag2_card = False
    flag3_card = False

    if entry_card1.get() != '' and entry_card2.get() != '' and entry_card3.get() != '' and entry_card4.get() != '' and combo_type.get() != '' and combo_exp1.get() != '' and combo_exp2.get() != '' and cvv_entry.get() != '':
        if cvv_entry.get().isnumeric() and len(cvv_entry.get()) == 3:
            cvv_error.config(text='')
            flag1_card = True
        else:
            cvv_error.config(text='wrong input!')
            cvv_entry.delete(0, END)

        print(datetime.today().year)
        print(combo_exp2.get())
        if datetime.today().year <= int(combo_exp2.get()):
            if int(combo_exp2.get()) == datetime.today().year:
                if datetime.today().month < int(combo_exp1.get()):
                    flag3_card = True
                else:
                    messagebox.showwarning('WRONG!', 'wrong expires!')
            elif int(combo_exp2.get()) > datetime.today().year:
                flag3_card = True
        else:
            messagebox.showwarning('WRONG!', 'wrong expires!')

        if entry_card1.get().isnumeric() and len(entry_card1.get()) == 4:
            if entry_card2.get().isnumeric() and len(entry_card2.get()) == 4:
                if entry_card3.get().isnumeric() and len(entry_card3.get()) == 4:
                    if entry_card4.get().isnumeric() and len(entry_card4.get()) == 4:
                        for elem in per_dict[username].get_card_list():
                            if entry_card1.get() + '/' + entry_card2.get() + '/' + entry_card3.get() + '/' + entry_card4.get() == elem.get_num():
                                card_error.config(text='this card has already added!')
                                break
                        else:
                            card_error.config(text='')
                            flag2_card = True
                    else:
                        card_error.config(text='wrong input!')
                        entry_card4.delete(0, END)
                else:
                    card_error.config(text='wrong input!')
                    entry_card3.delete(0, END)
            else:
                card_error.config(text='wrong input!')
                entry_card2.delete(0, END)
        else:
            card_error.config(text='wrong input!')
            entry_card1.delete(0, END)


        if flag1_card and flag2_card and flag3_card:
            per_dict[username].add_card(cvv=cvv_entry.get(), expires=combo_exp1.get() + '/' + combo_exp2.get(), card_num=entry_card1.get() + '/' + entry_card2.get() + '/' + entry_card3.get() + '/' + entry_card4.get(), type=combo_type.get())
            card_listbox.delete(0, END)
            for elem1 in per_dict[username].get_card_list():
                temp_list1.append(elem1.get_type() + ' ' + elem1.get_num())
                card_listbox.insert(END, elem1.get_type() + '    ' + elem1.get_num())
            else:
                combo_card['values'] = temp_list1
            per_dict[username].set_flag(False)
            with open(filename_user, 'wb') as file:
                pickle.dump(per_dict, file)
            card_frame.place_forget()
            frame_order.place(relx=0.179, rely=0)

    else:
        messagebox.showwarning('Empty!', 'Fill all polls!')



def order():
    global hours
    per_dict[username].set_card_ch(combo_card.get()[-19:])
    if combo.get() == '' or combo1.get() == '' or combo_card.get() == '':
        messagebox.showwarning('EMPTY!', 'Choose all polls')
    else:
        num1 = int(combo1.get())
        answer = False
        if combo.get() == 'Electro':
            if place_count.get_elec() > 0:
                per_dict[username].set_total(num1 * 1.5)
                answer = messagebox.askyesno('Payment', 'Total : ' + str(per_dict[username].get_total()) + '$' + '\nAre you sure to book a parking place?')
            else:
                messagebox.showwarning('', 'ELECTRO places are busy!')
        elif combo.get() == 'Family':
            if place_count.get_fam() > 0:
                per_dict[username].set_total(num1 * 1.5)
                answer = messagebox.askyesno('Payment', 'Total : ' + str(per_dict[username].get_total()) + '$' + '\nAre you sure to book a parking place?')
            else:
                messagebox.showwarning('', 'FAMILY places are busy!')

        elif combo.get() == 'Invalid':
            if place_count.get_inv() > 0:
                per_dict[username].set_total(num1 * 1.5)
                answer = messagebox.askyesno('Payment', 'Total : ' + str(per_dict[username].get_total()) + '$' + '\nAre you sure to book a parking place?')
            else:
                messagebox.showwarning('', 'INVALID places are busy!')

        else:
            if place_count.get_norm() > 0:
                per_dict[username].set_total(num1 * 1.5)
                answer = messagebox.askyesno('Payment', 'Total : ' + str(per_dict[username].get_total()) + '$' + '\nAre you sure to book a parking place?')
            else:
                messagebox.showwarning('', 'NORMAL places are busy!')

        with open(filename_user, 'wb') as file:
            pickle.dump(per_dict, file)

        if answer:
            for elem in per_dict[username].get_card_list():
                if elem.get_num() == per_dict[username].get_card_ch():
                    if elem.get_bal() >= per_dict[username].get_total():
                        per_dict[username].set_hour(int(combo1.get()))
                        per_dict[username].set_place_type(combo.get())
                        receipt_lbl.config(image=receipt_img)
                        receipt_car_num_lbl.config(text='Car Number : ' + per_dict[username].get_car_number())
                        receipt_lbl_type.config(text='Place Type : ' + combo.get())
                        receipt_total_lbl.config(text=str(per_dict[username].get_total()) + ' $')
                        for elem25 in button_list:
                            elem25.config(state=NORMAL, bg='green')
                        for elem5 in button_list:
                            if per_dict[username].get_place_type().upper() not in elem5.cget('text'):
                                elem5.config(state=DISABLED, bg='grey')
                        for elem6 in button_list:
                            for elem3 in place_list:
                                if per_dict[username].get_place_type().upper() not in elem6.cget('text'):
                                    elem6.config(state=DISABLED, bg='grey')
                                elif separate_number_from_text(elem6.cget('text')) == elem3.get_place_number():
                                    if elem3.get_place_state():
                                        elem6.config(state=NORMAL, bg='green')
                                        break
                                    else:
                                        elem6.config(state=DISABLED, bg='red')
                                        break
                        else:
                            frame_order.place_forget()
                            frame_place.place(relx=0.179, rely=0)

                        break

                    else:
                        messagebox.showwarning('', 'You don`t have enough money!')
                        break







def place_btn(pressed_button_number):
    global place_count
    per_dict[username].set_button_num(pressed_button_number)
    answer = messagebox.askyesno('PLACE SELECTION', 'Are you sure to book a parking place?')
    if answer:
        for elem_ind in range(len(button_list)):
            if pressed_button_number in button_list[elem_ind].cget('text'):
                for elem2 in place_list:
                    if elem2.get_place_number() == per_dict[username].get_button_num():
                        elem2.set_place_state(False)
                        break
                per_dict[username].set_order_flag(False)
                now = datetime.now()
                per_dict[username].set_now(datetime.now())
                hours_added = timedelta(hours=per_dict[username].get_hour())
                future_date_and_time = now + hours_added
                temp_order = Order(enter_date=now.strftime('%c'), planned_leave_date=future_date_and_time.strftime('%c'), parking_type=per_dict[username].get_place_type(), price=int(per_dict[username].get_total()))
                per_dict[username].add_order(temp_order)
                per_dict[username].set_id(temp_order.get_id())
                index = per_dict[username].get_order_list().index(temp_order)
                listbox_history.insert(END, per_dict[username].get_order_list()[index].get_parking_type() + '  ' + per_dict[username].get_order_list()[index].get_enter() + '  ' + str(per_dict[username].get_order_list()[index].get_id()))
                for elem1 in per_dict[username].get_card_list():
                    if elem1.get_num() == per_dict[username].get_card_ch():
                        elem1.set_bal(elem1.get_bal() - per_dict[username].get_total())
                        break
                if per_dict[username].get_place_type() == 'Electro':
                    new_amount = place_count.get_elec() - 1
                    place_count.set_elec(str(new_amount))
                elif per_dict[username].get_place_type() == 'Invalid':
                    new_amount = place_count.get_inv() - 1
                    place_count.set_inv(str(new_amount))
                elif per_dict[username].get_place_type() == 'Normal':
                    new_amount = place_count.get_norm() - 1
                    place_count.set_norm(str(new_amount))
                else:
                    new_amount = place_count.get_fam() - 1
                    place_count.set_fam(str(new_amount))

                with open(place_amount_file, 'wb') as file:
                    pickle.dump(place_count, file)
                with open(filename_user, 'wb') as file:
                    pickle.dump(per_dict, file)
                with open(place_file, 'wb') as file:
                    pickle.dump(place_list, file)
                receipt_date_lbl.config(text='Date : ' + now.strftime('%c'))
                order_btn.config(text='Stop Parking', activebackground='red', command=stop_parking)
                combo.config(state=DISABLED)
                combo1.config(state=DISABLED)
                combo_card.config(state=DISABLED)
                frame_place.place_forget()
                frame_order.place(relx=0.179, rely=0)
                break



def stop_parking():
    global place_count
    now1 = datetime.now()
    receipt_car_num_lbl.config(text='', bg='#f5f5f5')
    receipt_date_lbl.config(text='', bg='#f5f5f5')
    receipt_lbl_type.config(text='', bg='#f5f5f5')
    receipt_total_lbl.config(text='', bg='#f5f5f5')
    for elem5 in per_dict[username].get_order_list():
        if elem5.get_id() == per_dict[username].get_id():
            elem5.set_leave(now1.strftime('%c'))
            per_dict[username].set_order_flag(True)
            with open(filename_user, 'wb') as file:
                pickle.dump(per_dict, file)
            break


    difference = (now1 - per_dict[username].get_now())
    if difference.total_seconds() // 60 <= 15:
        for elem8 in per_dict[username].get_card_list():
            if elem8.get_num() == per_dict[username].get_card_ch():
                elem8.set_bal(elem8.get_bal() + per_dict[username].get_total())
                messagebox.showinfo('Payment', 'We have returned to your wallet ' + str(per_dict[username].get_total()) + '$')
                combo.config(state='readonly')
                combo1.config(state='readonly')
                combo_card.config(state='readonly')
                order_btn.config(text='ORDER', activebackground='white', command=order)
                cardbal_lbl_prof.config(text='Balance : ' + str(elem8.get_bal()))
                receipt_lbl.config(image='')
                receipt_car_num_lbl.config(text='', bg='white')
                receipt_date_lbl.config(text='', bg='white')
                receipt_lbl_type.config(text='', bg='white')
                receipt_total_lbl.config(text='', bg='white')
                with open(filename_user, 'wb') as file:
                    pickle.dump(per_dict, file)
                if per_dict[username].get_place_type() == 'Electro':
                    new_amount = place_count.get_elec() + 1
                    place_count.set_elec(str(new_amount))
                elif per_dict[username].get_place_type() == 'Invalid':
                    new_amount = place_count.get_inv() + 1
                    place_count.set_inv(str(new_amount))
                elif per_dict[username].get_place_type() == 'Normal':
                    new_amount = place_count.get_norm() + 1
                    place_count.set_norm(str(new_amount))
                else:
                    new_amount = place_count.get_fam() + 1
                    place_count.set_fam(str(new_amount))
                for elem2 in place_list:
                    if elem2.get_place_number() == per_dict[username].get_button_num():
                        elem2.set_place_state(True)
                with open(place_amount_file, 'wb') as file:
                    pickle.dump(place_count, file)
                with open(place_file, 'wb') as file:
                    pickle.dump(place_list, file)
                break


    else:
        if difference.total_seconds() // 60 / 60 > per_dict[username].get_hour():
            if per_dict[username].get_place_type() == 'Normal' or per_dict[username].get_place_type() == 'Invalid':
                for elem8 in per_dict[username].get_card_list():
                    if elem8.get_num() == per_dict[username].get_card_ch():
                        elem8.set_bal(elem8.get_bal() - round(per_dict[username].get_total() - (difference.total_seconds() // 60 / 60), 2))
                        messagebox.showinfo('Payment', 'We have taken' + str(round(per_dict[username].get_total() - (difference.total_seconds() // 60 / 60), 2)) + '$' + 'from your wallet')
                        combo.config(state='readonly')
                        combo1.config(state='readonly')
                        combo_card.config(state='readonly')
                        order_btn.config(text='ORDER', activebackground='white', command=order)
                        cardbal_lbl_prof.config(text='Balance : ' + str(elem8.get_bal()))
                        receipt_lbl.config(image='')
                        receipt_car_num_lbl.config(text='', bg='white')
                        receipt_date_lbl.config(text='', bg='white')
                        receipt_lbl_type.config(text='', bg='white')
                        receipt_total_lbl.config(text='', bg='white')
                        with open(filename_user, 'wb') as file:
                            pickle.dump(per_dict, file)
                        if per_dict[username].get_place_type() == 'Invalid':
                            new_amount = place_count.get_inv() + 1
                            place_count.set_inv(str(new_amount))
                        else:
                            new_amount = place_count.get_norm() + 1
                            place_count.set_norm(str(new_amount))
                        for elem2 in place_list:
                            if elem2.get_place_number() == per_dict[username].get_button_num():
                                elem2.set_place_state(True)
                        with open(place_amount_file, 'wb') as file:
                            pickle.dump(place_count, file)
                        with open(place_file, 'wb') as file:
                            pickle.dump(place_list, file)
                        break



            else:
                for elem8 in per_dict[username].get_card_list():
                    if elem8.get_num() == per_dict[username].get_card_ch():
                        messagebox.showinfo('Payment', 'We have taken' + str(round(per_dict[username].get_total() - (difference.total_seconds() // 60 / 60 * 1.5), 2)) + '$' + 'from your wallet')
                        elem8.set_bal(elem8.get_bal() - round(per_dict[username].get_total() - (difference.total_seconds() // 60 / 60 * 1.5), 2))
                        combo.config(state='readonly')
                        combo1.config(state='readonly')
                        combo_card.config(state='readonly')
                        order_btn.config(text='ORDER', activebackground='white', command=order)
                        cardbal_lbl_prof.config(text='Balance : ' + str(elem8.get_bal()))
                        receipt_lbl.config(image='')
                        receipt_car_num_lbl.config(text='', bg='white')
                        receipt_date_lbl.config(text='', bg='white')
                        receipt_lbl_type.config(text='', bg='white')
                        receipt_total_lbl.config(text='', bg='white')
                        with open(filename_user, 'wb') as file:
                            pickle.dump(per_dict, file)
                        if per_dict[username].get_place_type() == 'Electro':
                            new_amount = place_count.get_elec() + 1
                            place_count.set_elec(str(new_amount))
                        else:
                            new_amount = place_count.get_fam() + 1
                            place_count.set_fam(str(new_amount))

                        for elem2 in place_list:
                            if elem2.get_place_number() == per_dict[username].get_button_num():
                                elem2.set_place_state(True)
                        with open(place_amount_file, 'wb') as file:
                            pickle.dump(place_count, file)
                        with open(place_file, 'wb') as file:
                            pickle.dump(place_list, file)
                        break


        elif difference.total_seconds() // 60 / 60 < per_dict[username].get_hour():
            if per_dict[username].get_place_type() == 'Normal' or per_dict[username].get_place_type() == 'Invalid':
                for elem8 in per_dict[username].get_card_list():
                    if elem8.get_num() == per_dict[username].get_card_ch():
                        elem8.set_bal(elem8.get_bal() + round(per_dict[username].get_total() - (difference.total_seconds() // 60 / 60), 2))
                        messagebox.showinfo('Payment', 'We have returned to your wallet ' + str(round(per_dict[username].get_total() - (difference.total_seconds() // 60 / 60), 2)) + '$')
                        combo.config(state='readonly')
                        combo1.config(state='readonly')
                        combo_card.config(state='readonly')
                        order_btn.config(text='ORDER', activebackground='white', command=order)
                        cardbal_lbl_prof.config(text='Balance : ' + str(elem8.get_bal()))
                        receipt_lbl.config(image='')
                        receipt_car_num_lbl.config(text='', bg='white')
                        receipt_date_lbl.config(text='', bg='white')
                        receipt_lbl_type.config(text='', bg='white')
                        receipt_total_lbl.config(text='', bg='white')
                        with open(filename_user, 'wb') as file:
                            pickle.dump(per_dict, file)
                        if per_dict[username].get_place_type() == 'Invalid':
                            new_amount = place_count.get_inv() + 1
                            place_count.set_inv(str(new_amount))
                        else:
                            new_amount = place_count.get_norm() + 1
                            place_count.set_norm(str(new_amount))

                        for elem2 in place_list:
                            if elem2.get_place_number() == per_dict[username].get_button_num():
                                elem2.set_place_state(True)
                        with open(place_amount_file, 'wb') as file:
                            pickle.dump(place_count, file)
                        with open(place_file, 'wb') as file:
                            pickle.dump(place_list, file)
                        break



            else:
                for elem8 in per_dict[username].get_card_list():
                    if elem8.get_num() == per_dict[username].get_card_ch():
                        elem8.set_bal(elem8.get_bal() + round(per_dict[username].get_total() - (difference.total_seconds() // 60 / 60 * 1.5), 2))
                        combo.config(state='readonly')
                        combo1.config(state='readonly')
                        combo_card.config(state='readonly')
                        order_btn.config(text='ORDER', activebackground='white', command=order)
                        messagebox.showinfo('Payment', 'We have returned to your wallet ' + str(round(per_dict[username].get_total() - (difference.total_seconds() // 60 / 60 * 1.5), 2)) + '$')
                        cardbal_lbl_prof.config(text='Balance : ' + str(elem8.get_bal()))
                        receipt_lbl.config(image='')
                        receipt_car_num_lbl.config(text='', bg='white')
                        receipt_date_lbl.config(text='', bg='white')
                        receipt_lbl_type.config(text='', bg='white')
                        receipt_total_lbl.config(text='', bg='white')
                        with open(filename_user, 'wb') as file:
                            pickle.dump(per_dict, file)
                        if per_dict[username].get_place_type() == 'Electro':
                            new_amount = place_count.get_elec() + 1
                            place_count.set_elec(str(new_amount))
                        else:
                            new_amount = place_count.get_fam() + 1
                            place_count.set_fam(str(new_amount))

                        for elem2 in place_list:
                            if elem2.get_place_number() == per_dict[username].get_button_num():
                                elem2.set_place_state(True)
                        with open(place_amount_file, 'wb') as file:
                            pickle.dump(place_count, file)
                        with open(place_file, 'wb') as file:
                            pickle.dump(place_list, file)
                        break

        else:
            combo.config(state='readonly')
            combo1.config(state='readonly')
            combo_card.config(state='readonly')
            order_btn.config(text='ORDER', activebackground='white', command=order)
            receipt_lbl.config(image='')
            receipt_car_num_lbl.config(text='', bg='white')
            receipt_date_lbl.config(text='', bg='white')
            receipt_lbl_type.config(text='', bg='white')
            receipt_total_lbl.config(text='', bg='white')
            if per_dict[username].get_place_type() == 'Electro':
                new_amount = place_count.get_elec() + 1
                place_count.set_elec(str(new_amount))
            elif per_dict[username].get_place_type() == 'Invalid':
                new_amount = place_count.get_inv() + 1
                place_count.set_inv(str(new_amount))
            elif per_dict[username].get_place_type() == 'Normal':
                new_amount = place_count.get_norm() + 1
                place_count.set_norm(str(new_amount))
            else:
                new_amount = place_count.get_fam() + 1
                place_count.set_fam(str(new_amount))
            with open(place_amount_file, 'wb') as file:
                pickle.dump(place_count, file)


def profile():
    frame_menu_res2.place_forget()
    frame_order.place_forget()
    card_frame.place_forget()
    frame_history.place_forget()
    frame_ch_password.place_forget()
    frame_history_details.place_forget()
    frame_profile.place(relx=0.179, rely=0)
    password_lbl_prof.config(text='Password : ' + per_dict[username].get_password())
    name_lbl_prof.config(text='Name : ' + per_dict[username].get_name())
    username_lbl_prof.config(text='User Name : ' + username)
    surname_lbl_prof.config(text='Surname : ' + per_dict[username].get_surname())
    carnum_lbl_prof.config(text='Car Number : ' + per_dict[username].get_car_number())




def change_password_frame():
    entry_new.delete(0, END)
    entry_new_rep.delete(0, END)
    entry_username_password.delete(0, END)
    frame_profile.place_forget()
    frame_ch_password.place(relx=0.179, rely=0)



def change_password():
    global per_dict
    if entry_new.get() != '' and entry_new_rep.get() != '' and entry_username_password.get() != '':
        if entry_username_password.get() == per_dict[username].get_password():
            current_error.config(text='')
            flag = False
            flag1 = False
            count_up = 0
            count_low = 0
            count_num = 0
            count_all = 0
            for elem in entry_new.get():
                if elem.isupper():
                    count_up += 1
                    count_all += 1
                elif elem.islower():
                    count_all += 1
                    count_low += 1
                elif elem.isnumeric():
                    count_num += 1
                    count_all += 1
                else:
                    entry_new.delete(0, END)
                    entry_new_rep.delete(0, END)
                    new_error.config(text='Password include wrong symbols!')
                    break
            else:
                if count_up >= 1:
                    if count_num >= 1:
                        if count_low >= 1:
                            if count_all >= 8:
                                if count_up >= 2 and count_num >= 2 and count_low >= 2:
                                    new_error.config(fg='#0b9c2d', text='Your password is difficult!')
                                    flag = True
                                else:
                                    new_error.config(fg='#fcba03', text='Your password is not so difficult!')
                                    flag = True
                            else:
                                entry_new.delete(0, END)
                                entry_new_rep.delete(0, END)
                                new_password_error.config(text='Password must include not less than 8 symbols!', fg='red')
                        else:
                            entry_new.delete(0, END)
                            entry_new_rep.delete(0, END)
                            new_error.config(text='Password must include not less than 1 letter in lowercase!', fg='red')
                    else:
                        entry_new.delete(0, END)
                        entry_new_rep.delete(0, END)
                        new_error.config(text='Password must include not less than 1 number!', fg='red')
                else:
                    entry_new.delete(0, END)
                    entry_new_rep.delete(0, END)
                    new_error.config(text='Password must include not less than 1 letter in uppercase!', fg='red')

                if entry_new.get() == entry_new_rep.get():
                    flag1 = True
                    rep_error.config(text='')
                else:
                    entry_new_rep.delete(0, END)
                    rep_error.config(text='wrong!')

                if flag and flag1:
                    per_dict[username].set_password(entry_new.get())
                    with open(filename_user, 'wb') as file:
                        pickle.dump(per_dict, file)
                    frame_ch_password.place_forget()
                    frame_profile.place(relx=0.179, rely=0)
                    password_lbl_prof.config(text='Password : ' + entry_new.get())
                    entry_username_password.delete(0, END)
                    entry_new.delete(0, END)
                    entry_new_rep.delete(0, END)
                    rep_error.config(text='')
                    new_error.config(text='')
                    current_error.config(text='')
                    messagebox.showinfo('Password', 'Your Password has been successfully changed!')

        else:
            entry_new.delete(0, END)
            entry_new_rep.delete(0, END)
            current_error.config(text='wrong password!')
    else:
        messagebox.showwarning('Empty!', 'Fill all polls!')



def return2():
    frame_ch_password.place_forget()
    frame_profile.place(relx=0.179, rely=0)


def change_username_frame():
    entry_password_ch_user.delete(0, END)
    entry_new_username_ch.delete(0, END)
    frame_profile.place_forget()
    frame_change_username.place(relx=0.179, rely=0)


def change_username():
    global username
    if entry_new_username_ch.get() != '' and entry_password_ch_user.get() != '':
        if entry_password_ch_user.get() == per_dict[username].get_password():
            if entry_new_username_ch.get() not in per_dict.keys():
                if len(entry_new_username_ch.get()) >= 2:
                    per_dict[entry_new_username_ch.get()] = per_dict[username]
                    per_dict.pop(username)
                    per_dict[entry_new_username_ch.get()].set_user_name(entry_new_username_ch.get())
                    username = entry_new_username_ch.get()
                    with open(filename_user, 'wb') as file:
                        pickle.dump(per_dict, file)
                    username_lbl_prof.config(text='Username : ' + entry_new_username_ch.get())
                    new_username_error_ch.config(text='')
                    password_ch_user_error.config(text='')
                    entry_new_username_ch.delete(0, END)
                    entry_password_ch_user.delete(0, END)
                    frame_change_username.place_forget()
                    frame_profile.place(relx=0.179, rely=0)
                    messagebox.showinfo('Username', 'Your Username has been successfully changed!')
                else:
                    password_ch_user_error.config(text='')
                    new_username_error_ch.config(text='wrong input!')
            else:
                password_ch_user_error.config(text='')
                new_username_error_ch.config(text='there is already such person!')
                entry_new_username_ch.delete(0, END)
        else:
            password_ch_user_error.config(text='wrong password!')
            entry_new_username_ch.delete(0, END)
    else:
        messagebox.showwarning('Empty', 'Fill all polls!')



def details():
    if card_listbox.get(0) != '':
        if card_listbox.curselection() != tuple():
            for elem in per_dict[username].get_card_list():
                if card_listbox.get(card_listbox.curselection()[0])[-19:] == elem.get_num():
                    frame_profile.place_forget()
                    frame_card_details.place(relx=0.179, rely=0)
                    card_lbl_prof.config(text='Card Data :')
                    cardcvv_lbl_prof.config(text='CVV : ' + elem.get_cvv())
                    cardexp_lbl_prof.config(text='Expires : ' + elem.get_exp())
                    cardnum_lbl_prof.config(text='Card Number : ' + elem.get_num())
                    cardbal_lbl_prof.config(text='Balance : ' + str(elem.get_bal()))
                    cardtype_lbl_prof.config(text='Type : ' + elem.get_type())
                    break
        else:
            messagebox.showwarning('Choose!', 'Choose card!')
    else:
        messagebox.showwarning('Empty!', 'There is no card!')


def details_return():
    frame_card_details.place_forget()
    frame_profile.place(relx=0.179, rely=0)



def add_card_res():
    entry_card1.delete(0, END)
    entry_card2.delete(0, END)
    entry_card3.delete(0, END)
    entry_card4.delete(0, END)
    combo_exp1.delete(0, END)
    combo_exp2.delete(0, END)
    cvv_entry.delete(0, END)
    combo_type.delete(0, END)
    frame_profile.place_forget()
    card_frame.place(relx=0.179, rely=0)




def root_files():
    global per_dict, place_list, place_count
    with open(filename_user, 'rb') as file:
        per_dict = pickle.load(file)
    with open(place_file, 'rb') as file:
        place_list = pickle.load(file)
    # with open(place_amount_file, 'rb') as file:
    #     count_list = pickle.load(file)
    with open(place_amount_file, 'rb') as file:
        place_count = pickle.load(file)




def return3():
    frame_change_username.place_forget()
    frame_profile.place(relx=0.179, rely=0)






def receipt_details():
    for elem in per_dict[username].get_order_list():
        if str(elem.get_id()) == str(listbox_history.get(listbox_history.curselection()[0])[-36:]):
            total_str.set(str(elem.get_price()) + ' $')
            print(elem.get_leave())
            leave_str.set('Leave Date : ' + str(elem.get_leave()))
            planned_leave_str.set('Planned Leave Date : ' + str(elem.get_planned_leave()))
            type_str.set('Place Type : ' + elem.get_parking_type())
            enter_str.set('Enter Date : ' + elem.get_enter())
            number_str.set('Car Number : ' + per_dict[username].get_car_number())
            id_str.set('ID : ' + str(elem.get_id()))
            frame_history.place_forget()
            frame_history_details.place(relx=0.179, rely=0)
            break



def history_details_return():
    frame_history_details.place_forget()
    frame_history.place(relx=0.179, rely=0)




def separate_number_from_text(string):
    pust=''
    for elem in string:
        if elem.isnumeric():
            pust += elem
    else:
        return pust



def return_to_order():
    receipt_lbl.config(image='')
    receipt_car_num_lbl.config(text='', bg='white')
    receipt_date_lbl.config(text='', bg='white')
    receipt_lbl_type.config(text='', bg='white')
    receipt_total_lbl.config(text='', bg='white')
    frame_place.place_forget()
    frame_order.place(relx=0.179, rely=0)



window = Tk()
window.geometry('700x400+300+50')
window.minsize(width=700, height=700)
window.maxsize(width=700, height=700)
window.title('   online parking')
window.iconbitmap('C:image/parking.ico')




frame_login = Frame(width=700, height=700, bg='white')
frame_login.pack(fill="both")

sign_in = PhotoImage(file='C:image/login_in.png')
sign_in_btn = Button(frame_login, text='SIGN IN', borderwidth=0, command=login, image=sign_in, bg='white', activebackground='white')
sign_in_btn.place(relx=0.55, rely=0.35)

sign_up = PhotoImage(file='C:image/signup.png')
sign_up_btn = Button(frame_login, text='SIGN UP',  borderwidth=0, command=signup, image=sign_up, bg='white', activebackground='white')
sign_up_btn.place(relx=0.36, rely=0.35)


name_label = Label(frame_login, text='User Name:', font='bold', bg='white')
name_label.place(relx=0.38, rely=0.14)

entry_username = Entry(frame_login, width=32, bd=2, bg='white')
entry_username.place(relx=0.38, rely=0.18)



name_error = Label(frame_login, fg='red', bg='white')
name_error.place(relx=0.38, rely=0.21)


password_label = Label(frame_login, text='Password:', font='bold', bg='white')
password_label.place(relx=0.38, rely=0.24)
entry_password = Entry(frame_login, width=32, bd=2, show='*', bg='white')
entry_password.place(relx=0.38, rely=0.28)
password_error = Label(frame_login, fg='red', bg='white')
password_error.place(relx=0.38, rely=0.31)


login_img = PhotoImage(file='C:image/login.png')
login_label = Label(frame_login, image=login_img, bg='white')
login_label.place(relx=0.38, rely=0.01)




frame_sign_up = Frame(width=700, height=700, bg='white')

return_button = Button(frame_sign_up, text='Return', font='bold', command=return1, bg='white')
return_button.place(relx=0.01, rely=0.01)

check_mark_img = PhotoImage(file='C:image/check.png')

check_mark_label1 = Label(frame_sign_up, image='', bg='white')
check_mark_label1.place(relx=0.33, rely=0.175)

check_mark_label2 = Label(frame_sign_up, image='', bg='white')
check_mark_label2.place(relx=0.33, rely=0.275)

check_mark_label3 = Label(frame_sign_up, image='', bg='white')
check_mark_label3.place(relx=0.33, rely=0.375)

check_mark_label4 = Label(frame_sign_up, image='', bg='white')
check_mark_label4.place(relx=0.33, rely=0.475)

check_mark_label5 = Label(frame_sign_up, image='', bg='white')
check_mark_label5.place(relx=0.33, rely=0.575)

check_mark_label6 = Label(frame_sign_up, image='', bg='white')
check_mark_label6.place(relx=0.33, rely=0.675)

sign_up_img = PhotoImage(file='C:image/signup2.png')
sign_up_label = Label(frame_sign_up, image=sign_up_img, bg='white', activebackground='white')
sign_up_label.place(relx=0.38, rely=0.009)


entry_new_username_text = StringVar()
entry_new_username_label = Label(frame_sign_up, text='User Name:', font='bold', bg='white')
entry_new_username_label.place(relx=0.38, rely=0.14)
entry_new_username = Entry(frame_sign_up, width=32, bd=2, bg='white')
entry_new_username.place(relx=0.38, rely=0.18)
new_username_error = Label(frame_sign_up, fg='red', bg='white')
new_username_error.place(relx=0.38, rely=0.21)

entry_new_password_label = Label(frame_sign_up, text='Password:', font='bold', bg='white')
entry_new_password_label.place(relx=0.38, rely=0.24)
entry_new_password = Entry(frame_sign_up, width=32, bd=2, show='*', bg='white')
entry_new_password.place(relx=0.38, rely=0.28)
new_password_error = Label(frame_sign_up, fg='red', bg='white')
new_password_error.place(relx=0.38, rely=0.31)

entry_new_password_conf_label = Label(frame_sign_up, text='Password again:', font='bold', bg='white')
entry_new_password_conf_label.place(relx=0.38, rely=0.34)
entry_new_password_conf = Entry(frame_sign_up, width=32, bd=2, show='*', bg='white')
entry_new_password_conf.place(relx=0.38, rely=0.38)
new_password_conf_error = Label(frame_sign_up, fg='red', bg='white')
new_password_conf_error.place(relx=0.38, rely=0.41)

entry_new_name_label = Label(frame_sign_up, text='Name:', font='bold', bg='white')
entry_new_name_label.place(relx=0.38, rely=0.44)
entry_new_name = Entry(frame_sign_up, width=32, bd=2, bg='white')
entry_new_name.place(relx=0.38, rely=0.48)
new_name_error = Label(frame_sign_up, fg='red', bg='white')
new_name_error.place(relx=0.38, rely=0.51)

entry_new_surname_label = Label(frame_sign_up, text='Surname:', font='bold', bg='white')
entry_new_surname_label.place(relx=0.38, rely=0.54)
entry_new_surname = Entry(frame_sign_up, width=32, bd=2)
entry_new_surname.place(relx=0.38, rely=0.58)
new_surname_error = Label(frame_sign_up, fg='red', bg='white')
new_surname_error.place(relx=0.38, rely=0.61)

entry_new_car_label = Label(frame_sign_up, text='Car Number:', font='bold', bg='white')
entry_new_car_label.place(relx=0.38, rely=0.64)

entry_new_car1 = Entry(frame_sign_up, width=10, bd=2, bg='white')
entry_new_car1.place(relx=0.38, rely=0.68)
entry_new_car2 = Entry(frame_sign_up, width=10, bd=2, bg='white')
entry_new_car2.place(relx=0.48, rely=0.68)
entry_new_car3 = Entry(frame_sign_up, width=10, bd=2, bg='white')
entry_new_car3.place(relx=0.58, rely=0.68)
new_car_error = Label(frame_sign_up, fg='red', bg='white')
new_car_error.place(relx=0.38, rely=0.71)

new_sign_up_btn = Button(frame_sign_up, image=sign_up, borderwidth=0, command=sign_up_frame, bg='white')
new_sign_up_btn.place(relx=0.45, rely=0.75)






frame_menu = Frame(width=700, height=700, bg='white')
frame_menu.pack(fill=BOTH)



frame_menu_res1 = Frame(frame_menu, width=125, height=700, bg='white')
frame_menu_res1.place(relx=0, rely=0)

image12 = PhotoImage(file='image/clipart1005846.png')

menu_profile_lbl = Label(frame_menu_res1, image=image12, bg='white')
menu_profile_lbl.place(relx=0.025, rely=0)

menu_nickname = Label(frame_menu_res1, font='bold', bg='white')
menu_nickname.place(relx=0.21, rely=0.18)

menu_btn_1 = Button(frame_menu_res1, text='Make Order', width=16, height=11, command=make_order, bd=3, bg='#3253e3', activebackground='#1076FF', fg='white')
menu_btn_1.place(relx=0, rely=0.24)

menu_btn_2 = Button(frame_menu_res1, text='Order History', width=16, height=11, command=order_history, bd=3, bg='#3253e3', activebackground='#1076FF', fg='white')
menu_btn_2.place(relx=0, rely=0.494)

menu_btn_3 = Button(frame_menu_res1, text='Profile', width=16, height=11, command=profile, bd=3, bg='#3253e3', activebackground='#1076FF', fg='white')
menu_btn_3.place(relx=0, rely=0.748)


frame_menu_res2 = Frame(frame_menu, width=575, height=700, bg='white')
frame_menu_res2.place(relx=0.179, rely=0)

menu_img = PhotoImage(file='C:image/menu1.png')
menu_label = Label(frame_menu_res2, font='helvetica', bg='white')
menu_label.place(relx=0.32, rely=0.45)





frame_history = Frame(frame_menu, width=575, height=700, bg='white')

ord_history_lbl = Label(frame_history, text='Order History', font='helvetica 25 underline', bg='white')
ord_history_lbl.place(relx=0.34, rely=0.001)

listbox_history = Listbox(frame_history, width=85, height=34, bd=10, selectmode=SINGLE, bg='#7db3f5')
listbox_history.place(relx=0.035, rely=0.1)

history_details_btn = Button(frame_history, text='Receipt Details', font='bold', bd=3, bg='#3253e3', fg='white', activebackground='#1076FF', command=receipt_details)
history_details_btn.place(relx=0.37, rely=0.92)



frame_history_details = Frame(frame_menu, width=575, height=700, bg='white')


receipt_img1 = PhotoImage(file='image/receipt-simple-icon-with-barcode-invoice-vector-15892680.png')


history_receipt_lbl = Label(frame_history_details, image=receipt_img1)
history_receipt_lbl.place(relx=-0.078, rely=0)

type_str = StringVar()
parking_type_history = Label(frame_history_details, bg='#fafafa', width=34, textvariable=type_str)
parking_type_history.place(relx=0.28, rely=0.36)

number_str = StringVar()
parking_number_history = Label(frame_history_details, bg='#fafafa', width=34, textvariable=number_str)
parking_number_history.place(relx=0.28, rely=0.39)

enter_str = StringVar()
parking_enter_history = Label(frame_history_details, bg='#fafafa', width=34, textvariable=enter_str)
parking_enter_history.place(relx=0.28, rely=0.42)

planned_leave_str = StringVar()
parking_planned_leave_history = Label(frame_history_details, bg='#fafafa', width=34, textvariable=planned_leave_str)
parking_planned_leave_history.place(relx=0.28, rely=0.45)

leave_str = StringVar()
parking_leave_history = Label(frame_history_details, bg='#fafafa', width=34, textvariable=leave_str)
parking_leave_history.place(relx=0.28, rely=0.48)

id_str = StringVar()
parking_id_history = Label(frame_history_details, bg='#fafafa', width=34, textvariable=id_str)
parking_id_history.place(relx=0.28, rely=0.51)

total_str = StringVar()
parking_total_history = Label(frame_history_details, bg='#fafafa', width=10, height=2, textvariable=total_str, font='bold')
parking_total_history.place(relx=0.52, rely=0.577)

history_details_return1 = Button(frame_history_details, font='bold', text='RETURN', command=history_details_return, bg='white')
history_details_return1.place(relx=0.01, rely=0.01)


card_frame = Frame(frame_menu, width=575, height=700, bg='white')

card_label = Label(card_frame, text='Card Data', font='helvetica 25 underline', bg='white')
card_label.place(relx=0.35, rely=0.13)

combo_type_lbl = Label(card_frame, text='Card Type :', bg='white')
combo_type_lbl.place(relx=0.17, rely=0.21)
combo_type = Combobox(card_frame, width=12, state='readonly')
combo_type.place(relx=0.17, rely=0.24)
tuple_type = 'Visa', 'Mastercard', 'Visa Mastercard'
combo_type['values'] = tuple_type


card_num_lbl = Label(card_frame, text='Card Number :', bg='white')
card_num_lbl.place(relx=0.17, rely=0.323)
entry_card1 = Entry(card_frame, width=15, bd=2, bg='white')
entry_card1.place(relx=0.17, rely=0.35)

entry_card2 = Entry(card_frame, width=15, bd=2, bg='white')
entry_card2.place(relx=0.33, rely=0.35)

entry_card3 = Entry(card_frame, width=15, bd=2, bg='white')
entry_card3.place(relx=0.49, rely=0.35)

entry_card4 = Entry(card_frame, width=15, bd=2, bg='white')
entry_card4.place(relx=0.65, rely=0.35)

card_error = Label(card_frame, fg='red', text='', bg='white')
card_error.place(relx=0.17, rely=0.38)



combo_exp_month_lbl = Label(card_frame, text='Month :', bg='white')
combo_exp_month_lbl.place(relx=0.17, rely=0.453)
combo_exp1 = Combobox(card_frame, width=10, state='readonly')
combo_exp1.place(relx=0.17, rely=0.48)
tuple_month1 = '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12'
combo_exp1['values'] = tuple_month1

combo_exp_year_lbl = Label(card_frame, text='Year :', bg='white')
combo_exp_year_lbl.place(relx=0.315, rely=0.453)
combo_exp2 = Combobox(card_frame, width=10, state='readonly')
combo_exp2.place(relx=0.315, rely=0.48)
tuple_month2 = '2021', '2022', '2023', '2024', '2025', '2026', '2027', '2028', '2029', '2030', '2031'
combo_exp2['values'] = tuple_month2

cvv_lbl = Label(card_frame, text='CVV :', bg='white')
cvv_lbl.place(relx=0.65, rely=0.453)
cvv_entry = Entry(card_frame, width=15, bd=2, bg='white')
cvv_entry.place(relx=0.65, rely=0.48)
cvv_error = Label(card_frame, text='', fg='red', bg='white')
cvv_error.place(relx=0.65, rely=0.51)


card_btn = Button(card_frame, text='Add Card', font='bold', command=add_card, bg='white')
card_btn.place(relx=0.4, rely=0.6)



frame_order = Frame(frame_menu, width=575, height=700, bg='white')

order_lbl = Label(frame_order, text='Order', font='helvetica 25', bg='white')
order_lbl.place(relx=0.4, rely=0.01)

combo_lbl_order = Label(frame_order, text='Place Type :', bg='white')
combo_lbl_order.place(relx=0.35, rely=0.12)
combo = Combobox(frame_order, state='readonly')
combo.place(relx=0.35, rely=0.15)
tuple_ch = 'Electro', 'Normal', 'Invalid', 'Family'
combo['values'] = tuple_ch


combo_lbl_order1 = Label(frame_order, text='Hours :', bg='white')
combo_lbl_order1.place(relx=0.35, rely=0.22)
combo1 = Combobox(frame_order, state='readonly')
combo1.place(relx=0.35, rely=0.25)
tuple_ch1 = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 24
combo1['values'] = tuple_ch1


combo_card = Label(frame_order, text='Cards :', bg='white')
combo_card.place(relx=0.35, rely=0.32)
combo_card = Combobox(frame_order, state='readonly', width=32)
combo_card.place(relx=0.3, rely=0.35)
temp_list1 = []



order_btn = Button(frame_order, text='ORDER', font='bold', command=order, width=20, bg='white')
order_btn.place(relx=0.28, rely=0.42)


receipt_img = PhotoImage(file='image/receipt.png')


receipt_lbl = Label(frame_order, font='bold', bg='white')
receipt_lbl.place(relx=0.257, rely=0.51)

receipt_lbl_type = Label(frame_order, bg='white')
receipt_lbl_type.place(relx=0.32, rely=0.675)

receipt_date_lbl = Label(frame_order, bg='white')
receipt_date_lbl.place(relx=0.32, rely=0.74)

receipt_car_num_lbl = Label(frame_order, bg='white')
receipt_car_num_lbl.place(relx=0.32, rely=0.81)

receipt_total_lbl = Label(frame_order, width=16, bg='white')
receipt_total_lbl.place(relx=0.445, rely=0.915)





frame_place = Frame(frame_menu, width=575, height=700)

place_img = PhotoImage(file='image/parking_plan_res.png')

take_place_lbl = Label(frame_place, text='Select a Place :', font='helvetica25', bg='white')
take_place_lbl.place(relx=0.38, rely=0.01)

place_lbl = Label(frame_place, image=place_img)
place_lbl.place(relx=-0.005, rely=0.07)

return_place_btn = Button(frame_place, text='Return', font='bold', command=return_to_order, bg='white')
return_place_btn.place(relx=0.01, rely=0.01)


button1 = Button(frame_place, text='ELECTRO 1', font='bold', bg='green', width=10, height=2, command=lambda num='1': place_btn(num))
button1.place(relx=0.687, rely=0.085)
button_list.append(button1)
# temp_place = Place('1')
# place_list.append(temp_place)

button2 = Button(frame_place, text='NORMAL 2', font='bold', bg='green', width=10, height=2, command=lambda num='2': place_btn(num))
button2.place(relx=0.687, rely=0.188)
button_list.append(button2)
# temp_place = Place('2')
# place_list.append(temp_place)



button3 = Button(frame_place, text='NORMAL 3', font='bold', bg='green', width=10, height=2, command=lambda num='3': place_btn(num))
button3.place(relx=0.687, rely=0.29)
button_list.append(button3)
# temp_place = Place('3')
# place_list.append(temp_place)

button4 = Button(frame_place, text='NORMAL 4', font='bold', bg='green', width=10, height=2, command=lambda num='4': place_btn(num))
button4.place(relx=0.687, rely=0.39)
button_list.append(button4)
# temp_place = Place('4')
# place_list.append(temp_place)

button5 = Button(frame_place, text='FAMILY 5', font='bold', bg='green', width=10, height=2, command=lambda num='5': place_btn(num))
button5.place(relx=0.685, rely=0.493)
button_list.append(button5)
# temp_place = Place('5')
# place_list.append(temp_place)

button6 = Button(frame_place, text='NORMAL 6', font='bold', bg='green', width=10, height=2, command=lambda num='6': place_btn(num))
button6.place(relx=0.685, rely=0.594)
button_list.append(button6)
# temp_place = Place('6')
# place_list.append(temp_place)

button7 = Button(frame_place, text='NORMAL 7', font='bold', bg='green', width=10, height=2, command=lambda num='7': place_btn(num))
button7.place(relx=0.685, rely=0.697)
button_list.append(button7)
# temp_place = Place('7')
# place_list.append(temp_place)

button8 = Button(frame_place, text='FAMILY 8', font='bold', bg='green', width=10, height=2, command=lambda num='8': place_btn(num))
button8.place(relx=0.685, rely=0.797)
button_list.append(button8)
# temp_place = Place('8')
# place_list.append(temp_place)

button9 = Button(frame_place, text='ELECTRO 9', font='bold', bg='green', width=10, height=2, command=lambda num='9': place_btn(num))
button9.place(relx=0.685, rely=0.897)
button_list.append(button9)
# temp_place = Place('9')
# place_list.append(temp_place)

button15 = Button(frame_place, text='NORMAL 15', bg='green', width=10, height=7, command=lambda num='15': place_btn(num))
button15.place(relx=0.335, rely=0.12)
button_list.append(button15)
# temp_place = Place('15')
# place_list.append(temp_place)

button14 = Button(frame_place, text='INVALID 14', bg='green', width=10, height=7, command=lambda num='14': place_btn(num))
button14.place(relx=0.184, rely=0.12)
button_list.append(button14)
# temp_place = Place('14')
# place_list.append(temp_place)

button13 = Button(frame_place, text='INVALID 13', bg='green', width=10, height=7, command=lambda num='13': place_btn(num))
button13.place(relx=0.032, rely=0.12)
button_list.append(button13)
# temp_place = Place('13')
# place_list.append(temp_place)

button10 = Button(frame_place, text='ELECTRO 10', bg='green', width=10, height=6, command=lambda num='10': place_btn(num))
button10.place(relx=0.334, rely=0.788)
button_list.append(button10)
# temp_place = Place('10')
# place_list.append(temp_place)

button11 = Button(frame_place, text='ELECTRO 11', bg='green', width=10, height=6, command=lambda num='11': place_btn(num))
button11.place(relx=0.183, rely=0.788)
button_list.append(button11)
# temp_place = Place('11')
# place_list.append(temp_place)

button12 = Button(frame_place, text='INVALID 12', bg='green', width=10, height=6, command=lambda num='12': place_btn(num))
button12.place(relx=0.032, rely=0.788)
button_list.append(button12)
# temp_place = Place('12')
# place_list.append(temp_place)



# with open(place_file, 'wb') as file:
#     pickle.dump(place_list, file)





frame_profile = Frame(frame_menu, width=575, height=700, bg='white')

profile_lbl = Label(frame_profile, text='Profile :', font='helvetica 25', bg='white')
profile_lbl.place(relx=0.4, rely=0.01)

username_lbl_prof = Label(frame_profile, font='Courier', fg='#3253e3', bg='white')
username_lbl_prof.place(relx=0.05, rely=0.1)

password_lbl_prof = Label(frame_profile, font='Courier', fg='#3253e3', bg='white')
password_lbl_prof.place(relx=0.05, rely=0.2)

name_lbl_prof = Label(frame_profile, font='Courier', fg='#3253e3', bg='white')
name_lbl_prof.place(relx=0.05, rely=0.3)

surname_lbl_prof = Label(frame_profile, font='Courier', fg='#3253e3', bg='white')
surname_lbl_prof.place(relx=0.05, rely=0.4)

carnum_lbl_prof = Label(frame_profile, font='Courier', fg='#3253e3', bg='white')
carnum_lbl_prof.place(relx=0.05, rely=0.5)


card_lbl_prof = Label(frame_profile, text='Cards :', font='bold', fg='#3253e3', bg='white')
card_lbl_prof.place(relx=0.43, rely=0.6)


card_listbox = Listbox(frame_profile, width=90, height=11, bd=5, selectmode=SINGLE, bg='#7db3f5')
card_listbox.place(relx=0.02, rely=0.65)

card_details_btn = Button(frame_profile, font='bold', bd=3, bg='#3253e3', fg='white', activebackground='#1076FF', text='Details', command=details)
card_details_btn.place(relx=0.425, rely=0.93)

add_card_btn1 = Button(frame_profile, text=' + Add Card', font='bold', command=add_card_res, bg='white')
add_card_btn1.place(relx=0.75, rely=0.58)






frame_card_details = Frame(frame_menu, width=575, height=700, bg='white')

cardnum_lbl_prof = Label(frame_card_details, font='Courier', fg='#3253e3', bg='white')
cardnum_lbl_prof.place(relx=0.05, rely=0.37)

cardcvv_lbl_prof = Label(frame_card_details, font='Courier', fg='#3253e3', bg='white')
cardcvv_lbl_prof.place(relx=0.05, rely=0.47)

cardexp_lbl_prof = Label(frame_card_details, font='Courier', fg='#3253e3', bg='white')
cardexp_lbl_prof.place(relx=0.05, rely=0.57)

cardbal_lbl_prof = Label(frame_card_details, font='Courier', fg='#3253e3', bg='white')
cardbal_lbl_prof.place(relx=0.5, rely=0.57)

cardtype_lbl_prof = Label(frame_card_details, font='Courier', fg='#3253e3', bg='white')
cardtype_lbl_prof.place(relx=0.5, rely=0.47)

details_return_btn = Button(frame_card_details, text='Return', font='bold', command=details_return, bg='white')
details_return_btn.place(relx=0, rely=0)










change_password_btn = Button(frame_profile, text='Change Password', bd=3, bg='#3253e3', fg='white', activebackground='#1076FF', command=change_password_frame)
change_password_btn.place(relx=0.8, rely=0.2)

change_username_btn = Button(frame_profile, text='Change Username', bd=3, bg='#3253e3', fg='white', activebackground='#1076FF', command=change_username_frame)
change_username_btn.place(relx=0.8, rely=0.1)





frame_ch_password = Frame(frame_menu, width=575, height=700, bg='white')
ch_password_return = Button(frame_ch_password, text='RETURN', font='bold', bd=3, bg='#3253e3', fg='white', activebackground='#1076FF', command=return2)
ch_password_return.place(relx=0.01, rely=0.01)

ch_password_lbl1 = Label(frame_ch_password, text='Change Password', font='bold', bg='white')
ch_password_lbl1.place(relx=0.35, rely=0.25)



entry_current_lbl = Label(frame_ch_password, text='Current Password :', bg='white')
entry_current_lbl.place(relx=0.33, rely=0.32)

entry_username_password = Entry(frame_ch_password, bd=2, width=30, show='*', bg='white')
entry_username_password.place(relx=0.33, rely=0.35)
current_error = Label(frame_ch_password, fg='red', bg='white')
current_error.place(relx=0.33, rely=0.38)

entry_new_lbl = Label(frame_ch_password, text='New Password :', bg='white')
entry_new_lbl.place(relx=0.33, rely=0.42)

entry_new = Entry(frame_ch_password, bd=2, width=30, show='*', bg='white')
entry_new.place(relx=0.33, rely=0.45)
new_error = Label(frame_ch_password, fg='red', bg='white')
new_error.place(relx=0.33, rely=0.48)


entry_new_rep_lbl = Label(frame_ch_password, text='New Password Again :', bg='white')
entry_new_rep_lbl.place(relx=0.33, rely=0.52)

entry_new_rep = Entry(frame_ch_password, bd=2, width=30, show='*', bg='white')
entry_new_rep.place(relx=0.33, rely=0.55)
rep_error = Label(frame_ch_password, fg='red', bg='white')
rep_error.place(relx=0.33, rely=0.58)


change_pas_btn = Button(frame_ch_password, text='CHANGE', font='bold', bd=3, bg='#3253e3', fg='white', activebackground='#1076FF', command=change_password)
change_pas_btn.place(relx=0.4, rely=0.65)





frame_change_username = Frame(frame_menu, width=575, height=700, bg='white')

ch_username_lbl1 = Label(frame_change_username, text='Change Username', font='bold', bg='white')
ch_username_lbl1.place(relx=0.35, rely=0.25)



entry_current_passw_lbl = Label(frame_change_username, text='Password :', bg='white')
entry_current_passw_lbl.place(relx=0.33, rely=0.32)
entry_password_ch_user = Entry(frame_change_username, bd=2, width=30, show='*', bg='white')
entry_password_ch_user.place(relx=0.33, rely=0.35)
password_ch_user_error = Label(frame_change_username, fg='red', bg='white')
password_ch_user_error.place(relx=0.33, rely=0.38)



entry_new_username_lbl = Label(frame_change_username, text='New Username :', bg='white')
entry_new_username_lbl.place(relx=0.33, rely=0.42)

entry_new_username_ch = Entry(frame_change_username, bd=2, width=30, bg='white')
entry_new_username_ch.place(relx=0.33, rely=0.45)
new_username_error_ch = Label(frame_change_username, fg='red', bg='white')
new_username_error_ch.place(relx=0.33, rely=0.48)

change_username_btn = Button(frame_change_username, text='CHANGE', font='bold', bd=3, bg='#3253e3', fg='white', activebackground='#1076FF', command=change_username)
change_username_btn.place(relx=0.4, rely=0.55)


ch_username_return = Button(frame_change_username, text='RETURN', font='bold', bd=3, bg='#3253e3', fg='white', activebackground='#1076FF', command=return3)
ch_username_return.place(relx=0.01, rely=0.01)




root_files()
# for elem in place_list:
#     print(elem.get_place_state())
window.mainloop()

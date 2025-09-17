from kivy import Config
import os, sys
app_data_dir = os.path.join(os.environ.get("ANDROID_PRIVATE", "/data/data/org.fidel.app.myapp/files"), "logs")
os.makedirs(app_data_dir, exist_ok=True)

Config.set("kivy", "log_dir", app_data_dir)

Config.set("kivy", "window_icon", "")

from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.core.window import Window
from kivymd.uix.label import MDLabel
from kivy.utils import platform
from kivymd.uix.boxlayout import MDBoxLayout
from kivy.properties import StringProperty, ObjectProperty
from kivymd.uix.button import MDIconButton, MDButtonText, MDButton
from kivy.metrics import dp, sp
from sqlalchemy import func, desc, asc
from kivymd.uix.widget import Widget
from kivymd.uix.gridlayout import MDGridLayout
from kivymd.uix.snackbar import MDSnackbar, MDSnackbarText
from kivymd.uix.textfield import MDTextField, MDTextFieldHintText
from kivymd.uix.dialog import MDDialog, MDDialogIcon, MDDialogHeadlineText, MDDialogContentContainer, MDDialogButtonContainer

from datetime import datetime, timedelta


def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.dirname(__file__), relative_path)

class VaultsRow(MDBoxLayout):
    vault_name = StringProperty("")
    vault_balance = StringProperty("")
    edit_vault = ObjectProperty("")
    delete_vault = ObjectProperty("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.height = dp(50)
        self.padding = dp(10)
        self.spacing = dp(10)
        self.md_bg_color = (0, 0, 0, 0)
        self.radius = (0, 0, 0, 0)

        self.name_label = MDLabel(theme_text_color="Custom", text_color="brown", bold = True, theme_font_size = "Custom", font_size = sp(16), halign = "center", shorten = True, shorten_from = "right")
        self.amount_label = MDLabel(theme_text_color="Custom", text_color="purple", bold = True, theme_font_size = "Custom", font_size = sp(16), halign = "center", shorten = True, shorten_from = "right")
        
        remove_vault_btn = MDIconButton(icon = "trash-can", on_release = lambda x: self.delete_vault())
        edit_vault_btn = MDIconButton(icon = "pencil-outline", on_release = lambda x: self.edit_vault())

        self.add_widget(self.name_label)
        self.add_widget(self.amount_label)
        self.add_widget(edit_vault_btn)
        self.add_widget(remove_vault_btn)

        self.bind(vault_name=lambda inst, val: setattr(self.name_label, 'text', val))
        self.bind(vault_balance=lambda inst, val: setattr(self.amount_label, 'text', f"Ksh. {val}"))
    
class BorrowingsRow(MDBoxLayout):
    borrower_name = StringProperty("")
    amount_borrowed = StringProperty("")
    limit = StringProperty("")
    date_borrowed = StringProperty("")
    return_date = StringProperty("")
    loan_duration = StringProperty("")
    loan_interest = StringProperty("")
    loan_status = StringProperty("")
    delete_borrower = ObjectProperty("")
    edit_borrower = ObjectProperty("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.height = dp(200)
        self.padding = dp(10)
        self.spacing = dp(10)
        self.md_bg_color = (0, 0, 0, 0)
        self.radius = (0, 0, 0, 0)

        self.borrower_name_label = MDLabel(theme_text_color="Custom", text_color="brown", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.borrowed_amount_label = MDLabel(theme_text_color="Custom", text_color="cyan", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.limit_label = MDLabel(theme_text_color="Custom", text_color="purple", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.borrow_date_label = MDLabel(theme_text_color="Custom", text_color="yellow", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.return_date_label = MDLabel(theme_text_color="Custom", text_color="blue", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.loan_interest_label = MDLabel(theme_text_color="Custom", text_color="navy", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.loan_duration_label = MDLabel(theme_text_color="Custom", text_color="tomato", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.loan_status_label = MDLabel(theme_text_color="Custom", text_color="magenta", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")

        edit_debtor_btn = MDIconButton(icon = "pencil-outline", on_release = lambda x: self.edit_borrower())
        remove_debtor = MDIconButton(icon = "trash-can", on_release = lambda x: self.delete_borrower())

        cont_box = MDBoxLayout(orientation = "vertical")
        actions_cont = MDGridLayout(cols = 3, spacing = dp(10), padding = dp(5))

        cont_box.add_widget(self.borrower_name_label)
        cont_box.add_widget(self.borrowed_amount_label)
        cont_box.add_widget(self.loan_interest_label)
        cont_box.add_widget(self.limit_label)
        cont_box.add_widget(self.borrow_date_label)
        cont_box.add_widget(self.loan_duration_label)
        cont_box.add_widget(self.return_date_label)
        cont_box.add_widget(self.loan_status_label)
        cont_box.add_widget(Widget())
        actions_cont.add_widget(Widget())
        actions_cont.add_widget(edit_debtor_btn)
        actions_cont.add_widget(remove_debtor)
        cont_box.add_widget(actions_cont)

        self.add_widget(cont_box)

        self.bind(borrower_name=lambda inst, val: setattr(self.borrower_name_label, 'text', f"Name: {val}"))
        self.bind(amount_borrowed=lambda inst, val: setattr(self.borrowed_amount_label, 'text', f"Amount: Ksh. {val}"))
        self.bind(loan_interest=lambda inst, val: setattr(self.loan_interest_label, 'text', f"Interest: {val}"))
        self.bind(limit=lambda inst, val: setattr(self.limit_label, 'text', f"Limit: Ksh. {val}"))
        self.bind(date_borrowed=lambda inst, val: setattr(self.borrow_date_label, 'text', f"Borrowed On: {val}"))
        self.bind(loan_duration=lambda inst, val: setattr(self.loan_duration_label, 'text', f"Duration: {val}"))
        self.bind(return_date=lambda inst, val: setattr(self.return_date_label, 'text', f"Returns On: {val}"))
        self.bind(loan_status=lambda inst, val: setattr(self.loan_status_label, 'text', f"Status: {val}"))
    
class LendingsRow(MDBoxLayout):
    lender_name = StringProperty("")
    amount_lent = StringProperty("")
    limit = StringProperty("")
    date_lent = StringProperty("")
    return_date = StringProperty("")
    loan_duration = StringProperty("")
    loan_interest = StringProperty("")
    loan_status = StringProperty("")
    edit_lender = ObjectProperty("")
    delete_lender = ObjectProperty("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.height = dp(200)
        self.padding = dp(10)
        self.spacing = dp(10)
        self.md_bg_color = (0, 0, 0, 0)
        self.radius = (0, 0, 0, 0)

        self.lender_name_label = MDLabel(theme_text_color="Custom", text_color="brown", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.lent_amount_label = MDLabel(theme_text_color="Custom", text_color="cyan", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.limit_label = MDLabel(theme_text_color="Custom", text_color="purple", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.lend_date_label = MDLabel(theme_text_color="Custom", text_color="yellow", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.return_date_label = MDLabel(theme_text_color="Custom", text_color="blue", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.loan_interest_label = MDLabel(theme_text_color="Custom", text_color="navy", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.loan_duration_label = MDLabel(theme_text_color="Custom", text_color="tomato", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.loan_status_label = MDLabel(theme_text_color="Custom", text_color="magenta", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")

        edit_lender_btn = MDIconButton(icon = "pencil-outline", on_release = lambda x: self.edit_lender())
        remove_lender = MDIconButton(icon = "trash-can", on_release = lambda x: self.delete_lender())

        cont_box = MDBoxLayout(orientation = "vertical")
        actions_cont = MDGridLayout(cols = 3, spacing = dp(10), padding = dp(5))

        cont_box.add_widget(self.lender_name_label)
        cont_box.add_widget(self.lent_amount_label)
        cont_box.add_widget(self.loan_interest_label)
        cont_box.add_widget(self.limit_label)
        cont_box.add_widget(self.lend_date_label)
        cont_box.add_widget(self.loan_duration_label)
        cont_box.add_widget(self.return_date_label)
        cont_box.add_widget(self.loan_status_label)
        cont_box.add_widget(Widget())
        actions_cont.add_widget(Widget())
        actions_cont.add_widget(edit_lender_btn)
        actions_cont.add_widget(remove_lender)
        cont_box.add_widget(actions_cont)

        self.add_widget(cont_box)

        self.bind(lender_name=lambda inst, val: setattr(self.lender_name_label, 'text', f"Name: {val}"))
        self.bind(amount_lent=lambda inst, val: setattr(self.lent_amount_label, 'text', f"Amount: Ksh. {val}"))
        self.bind(loan_interest=lambda inst, val: setattr(self.loan_interest_label, 'text', f"Interest: {val}"))
        self.bind(limit=lambda inst, val: setattr(self.limit_label, 'text', f"Limit: Ksh. {val}"))
        self.bind(date_lent=lambda inst, val: setattr(self.lend_date_label, 'text', f"Lent On: {val}"))
        self.bind(loan_duration=lambda inst, val: setattr(self.loan_duration_label, 'text', f"Duration: {val}"))
        self.bind(return_date=lambda inst, val: setattr(self.return_date_label, 'text', f"Returns On: {val}"))
        self.bind(loan_status=lambda inst, val: setattr(self.loan_status_label, 'text', f"Status: {val}"))

class ExpensesRow(MDBoxLayout):
    expense_name = StringProperty("")
    expense_amount = StringProperty("")
    expense_type = StringProperty("")
    occurence_date = StringProperty("")
    status = StringProperty("")
    edit_expense = ObjectProperty("")
    delete_expense = ObjectProperty("")

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'horizontal'
        self.size_hint_y = None
        self.height = dp(200)
        self.padding = dp(10)
        self.spacing = dp(10)
        self.md_bg_color = (0, 0, 0, 0)
        self.radius = (0, 0, 0, 0)

        self.name_label = MDLabel(theme_text_color="Custom", text_color="brown", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.amount_label = MDLabel(theme_text_color="Custom", text_color="purple", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.type_label = MDLabel(theme_text_color="Custom", text_color="yellow", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.date_label = MDLabel(theme_text_color="Custom", text_color="navy", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        self.status_label = MDLabel(theme_text_color="Custom", text_color="cyan", bold = True, theme_font_size = "Custom", font_size = sp(16), shorten = True, shorten_from = "right")
        
        remove_expens_btn = MDIconButton(icon = "trash-can", on_release = lambda x: self.delete_expense())
        edit_expens_btn = MDIconButton(icon = "pencil-outline", on_release = lambda x: self.edit_expense())

        cont_box = MDBoxLayout(orientation = "vertical", padding = dp(10))
        actions_box = MDGridLayout(cols = 3, spacing = dp(10), padding = dp(5))

        cont_box.add_widget(self.name_label)
        cont_box.add_widget(self.type_label)
        cont_box.add_widget(self.amount_label)
        cont_box.add_widget(self.date_label)
        cont_box.add_widget(self.status_label)

        actions_box.add_widget(Widget())
        actions_box.add_widget(edit_expens_btn)
        actions_box.add_widget(remove_expens_btn)
        cont_box.add_widget(actions_box)

        self.add_widget(cont_box)

        self.bind(expense_name=lambda inst, val: setattr(self.name_label, 'text', f"Name: {val}"))
        self.bind(expense_amount=lambda inst, val: setattr(self.amount_label, 'text', f"Amount: Ksh. {val}"))
        self.bind(expense_type=lambda inst, val: setattr(self.type_label, 'text', f"Type: {val}"))
        self.bind(occurence_date=lambda inst, val: setattr(self.date_label, 'text', f"Date: {val}"))
        self.bind(status=lambda inst, val: setattr(self.status_label, 'text', f"Status: {val}"))

        
class MoneyManager(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.icon = resource_path('coin.png')

    def build(self):
        self.theme_cls.primary_palette = "Lightgreen"
        try:
            print("Build Reached!!")
            print("KV Path:", resource_path("moneymanager.kv"))
            return Builder.load_file(resource_path("moneymanager.kv"))
        except Exception as e:
            print("Error", e)
            if platform == "android":
                import traceback
                traceback.print_exc()
            return MDLabel(text="Something went wrong!", halign="center")
    def on_start(self):
        import database
        from database import session

        self.database = database
        self.session = session
        self.get_vaults()
        self.get_borrowers()
        self.get_lenders()
        self.get_expenses()

    def get_vaults(self):
        vaults = self.session.query(self.database.Vault).all()
        if not vaults:
            return
        total = 0
        for vault in vaults:
            total += vault.vault_amount
        vault_count = len(vaults)
        richest_vault = (
            self.session.query(
                self.database.Vault.vault_name,
                func.sum(self.database.Vault.vault_amount).label("total_amount")
            )
            .group_by(self.database.Vault.vault_name)
            .order_by(desc("total_amount"))
            .first()
        )
        poorest_vault = (
            self.session.query(
                self.database.Vault.vault_name,
                func.sum(self.database.Vault.vault_amount).label("total_amount")
            )
            .group_by(self.database.Vault.vault_name)
            .order_by(asc("total_amount"))
            .first()
        )        
        self.root.ids.vault_richest.text = richest_vault[0] if richest_vault else "None"
        self.root.ids.vault_poorest.text = poorest_vault[0] if poorest_vault else "None"
        self.root.ids.vault_count.text = str(vault_count)
        self.root.ids.vault_amount.text = f"Ksh. {str(total)}"
        self.root.ids.vault_no.text = str(vault_count)
        self.root.ids.vault_val.text = f"Ksh. {str(total)}"

    def get_borrowers(self):
        borrowers = self.session.query(self.database.Lending).all()
        if not borrowers:
            return
        total = 0
        for borrower in borrowers:
            total += borrower.amount_lent
        vault_count = len(borrowers)
        highest_borrower = (
            self.session.query(
                self.database.Lending.borrower_name,
                func.sum(self.database.Lending.amount_lent).label("total_borrowed")
            )
            .group_by(self.database.Lending.borrower_name)
            .order_by(desc("total_borrowed"))
            .first()
        )
        lowest_borrower = (
            self.session.query(
                self.database.Lending.borrower_name,
                func.sum(self.database.Lending.amount_lent).label("total_borrowed")
            )
            .group_by(self.database.Lending.borrower_name)
            .order_by(asc("total_borrowed"))
            .first()
        )
        self.root.ids.borrow_highest.text = highest_borrower[0] if highest_borrower else "None"
        self.root.ids.borrow_lowest.text = lowest_borrower[0] if lowest_borrower else "None"
        self.root.ids.borrower_count.text = str(vault_count)
        self.root.ids.owed_amount.text = f"Ksh. {str(total)}"
        self.root.ids.borrower_no.text = str(vault_count)
        self.root.ids.borrower_val.text = f"Ksh. {str(total)}"

    def get_lenders(self):
        lenders = self.session.query(self.database.Borrowing).all()
        total = 0
        if not lenders:
            return
        for lender in lenders:
            total += lender.amount_borrowed
        vault_count = len(lenders)
        highest_lender = (
            self.session.query(
                self.database.Borrowing.lender_name,
                func.sum(self.database.Borrowing.amount_borrowed).label("total_lent")
            )
            .group_by(self.database.Borrowing.lender_name)
            .order_by(desc("total_lent"))
            .first()
        )
        lowest_lender = (
            self.session.query(
                self.database.Borrowing.lender_name,
                func.sum(self.database.Borrowing.amount_borrowed).label("total_lent")
            )
            .group_by(self.database.Borrowing.lender_name)
            .order_by(asc("total_lent"))
            .first()
        )
        self.root.ids.lender_highest.text = highest_lender[0] if highest_lender else "None"
        self.root.ids.lender_lowest.text = lowest_lender[0] if lowest_lender else "None"
        self.root.ids.lender_count.text = str(vault_count)
        self.root.ids.debt_amount.text = f"Ksh. {str(total)}"
        self.root.ids.lender_no.text = str(vault_count)
        self.root.ids.lender_val.text = f"Ksh. {str(total)}"

    def get_expenses(self):
        expenses = self.session.query(self.database.Expens).all()
        if not expenses:
            return
        total = 0
        for expense in expenses:
            total += expense.total_amount
        vault_count = len(expenses)
        self.root.ids.expense_count.text = str(vault_count)
        self.root.ids.expense_amount.text = f"Ksh. {str(total)}"
        self.root.ids.expense_no.text = str(vault_count)
        self.root.ids.expense_val.text = f"Ksh. {str(total)}"
        self.root.ids.expense_primary.text = str(len(self.session.query(self.database.Expens).filter_by(expense_type = "PRIMARY").all()))
        self.root.ids.expense_secondary.text = str(len(self.session.query(self.database.Expens).filter_by(expense_type = "SECONDARY").all()))

    def show_vaults(self):
        prev = self.root.ids.vault_prev
        vaults = self.session.query(self.database.Vault).all()

        header = self.root.ids.vault_header
        header.clear_widgets()

        header.add_widget(MDLabel(text = "Vault Name", halign = "center", theme_text_color = "Custom", text_color = "navy", bold = True, theme_font_size = "Custom", font_size = sp(17)))
        header.add_widget(MDLabel(text = "Amount Available", halign = "center", theme_text_color = "Custom", text_color = "navy", bold = True, theme_font_size = "Custom", font_size = sp(17)))
        header.add_widget(Widget(size_hint_x = None, width = dp(110)))

        data = []

        self.root.ids.vrvb.default_size = (None, dp(50))

        prev.viewclass = "VaultsRow"
        for vault in vaults:
            data.append({
                'vault_name': vault.vault_name,
                'vault_balance': str(vault.vault_amount),
                'edit_vault': lambda x = vault.vault_id: self.edit_vault_form(x),
                'delete_vault': lambda x = vault.vault_id: self.delete_vault(x)
            })
        
        prev.data = data
    
    def show_expenses(self):
        prev = self.root.ids.expense_prev
        expenses = self.session.query(self.database.Expens).all()

        data = []

        self.root.ids.ervb.default_size = (None, dp(200))

        prev.viewclass = "ExpensesRow"
        for expense in expenses:
            data.append({
                'expense_name': expense.expense_name,
                'expense_amount': str(expense.total_amount),
                'expense_type': str(expense.expense_type),
                'occurence_date': f"{expense.occurence_date}",
                'status': expense.status,
                'edit_expense': lambda x=expense.expens_id: self.edit_expense_form(x),
                'delete_expense': lambda x=expense.expens_id: self.delete_expense(x)
            })
        
        prev.data = data

    def show_borrowers(self):
        prev = self.root.ids.borrower_prev
        borrowers = self.session.query(self.database.Lending).all()

        data = []

        self.root.ids.brvb.default_size = (None, dp(300))

        prev.viewclass = "BorrowingsRow"
        for borrower in borrowers:
            data.append({
                'borrower_name': borrower.borrower_name,
                'amount_borrowed': str(borrower.amount_lent),
                'limit': str(borrower.limit),
                'loan_interest': str(borrower.interest),
                'loan_duration': str(borrower.duration),
                'date_borrowed': f"{borrower.date_lent}",
                'loan_status': borrower.status,
                'return_date': f"{borrower.date_lent + timedelta(days=borrower.duration*30)}",
                'edit_borrower': lambda x = borrower.lending_id: self.edit_borrower_form(x),
                'delete_borrower': lambda x = borrower.lending_id: self.delete_borrower(x)
            })
        
        prev.data = data
    
    def show_lenders(self):
        prev = self.root.ids.lender_prev
        lenders = self.session.query(self.database.Borrowing).all()

        data = []

        self.root.ids.lrvb.default_size = (None, dp(300))

        prev.viewclass = "LendingsRow"
        for lender in lenders:
            data.append({
                'lender_name': lender.lender_name,
                'amount_lent': str(lender.amount_borrowed),
                'limit': str(lender.limit),
                'loan_interest': str(lender.interest),
                'loan_duration': str(lender.duration),
                'date_lent': f"{lender.date_borrowed}",
                'loan_status': lender.status,
                'return_date': f"{lender.date_borrowed + timedelta(days=lender.duration*30)}",
                'edit_lender': lambda x = lender.borrowing_id: self.edit_lender_form(x),
                'delete_lender': lambda x = lender.borrowing_id: self.delete_lender(x)
            })
        
        prev.data = data
    
    def vaults_form(self):
        self.new_vault_name = MDTextField(MDTextFieldHintText(text = "Vault Name"))
        self.new_amount = MDTextField(MDTextFieldHintText(text = "Amount"), input_filter = "float")

        content = MDDialogContentContainer(orientation = "vertical", spacing = dp(20), padding = dp(10))
        content.add_widget(self.new_vault_name)
        content.add_widget(self.new_amount)

        self.vault_dialog = MDDialog(
            MDDialogIcon(icon = "safe"),
            MDDialogHeadlineText(text = "Register Vault"),
            content,
            MDDialogButtonContainer(
                Widget(),
                MDButton(MDButtonText(text = "Create"), on_release = lambda x: self.add_vault()),
                MDButton(MDButtonText(text = "Cancel"), on_release = lambda x: self.vault_dialog.dismiss()),
                spacing = dp(20),
                padding = dp(10)
            )
        )
        self.vault_dialog.open()
    
    def add_vault(self):
        vault_name = self.new_vault_name.text.strip().upper()
        vault_amount  = int(self.new_amount.text.strip())

        vault = self.session.query(self.database.Vault).filter_by(vault_name = vault_name).first()
        if vault:
            self.show_snack("Vault already exixts!")
            return
        
        new_vault = self.database.Vault(
            vault_name = vault_name,
            vault_amount = vault_amount
        )

        self.session.add(new_vault)
        self.session.commit()
        self.show_snack("Vault added successfully...")
        self.get_vaults()
        self.show_vaults()
        self.vault_dialog.dismiss()
        self.show_snack("Vault added successfully.")
    
    def borrowers_form(self):
        self.new_borrower_name = MDTextField(MDTextFieldHintText(text = "Full Name: "))
        self.amount_to_borrow = MDTextField(MDTextFieldHintText(text = "Amount: "), input_filter = "float")
        self.borrowing_interest = MDTextField(MDTextFieldHintText(text = "Interest: "), input_filter = "int")
        self.borrowing_duration = MDTextField(MDTextFieldHintText(text = "Duration(Months): "), input_filter = "int")
        self.borrowing_vault = MDTextField(MDTextFieldHintText(text = "Vault: "))

        content = MDDialogContentContainer(orientation = "vertical", padding = dp(10), spacing = dp(20))
        content.add_widget(self.new_borrower_name)
        content.add_widget(self.amount_to_borrow)
        content.add_widget(self.borrowing_interest)
        content.add_widget(self.borrowing_duration)
        content.add_widget(self.borrowing_vault)

        self.borrowers_dialog = MDDialog(
            MDDialogIcon(icon = "account-cash"),
            MDDialogHeadlineText(text = "Lend Money"),
            content,
            MDDialogButtonContainer(
                Widget(),
                MDButton(MDButtonText(text = "Lend"), on_release = lambda x: self.lend_money()),
                MDButton(MDButtonText(text = "Cancel"), on_release = lambda x: self.borrowers_dialog.dismiss()),
                padding = dp(10),
                spacing = dp(20)
            )
        )
        self.borrowers_dialog.open()
    
    def lend_money(self):
        borrower_name = self.new_borrower_name.text.strip().upper()
        amount = float(self.amount_to_borrow.text.strip())
        interest = int(self.borrowing_interest.text.strip())
        duration = int(self.borrowing_duration.text.strip())
        vault = self.borrowing_vault.text.strip().upper()

        borrower = self.session.query(self.database.Lending).filter_by(borrower_name = borrower_name).first()
        
        new_borrower = self.database.Lending(
            borrower_name = borrower_name,
            amount_lent = amount + ((interest/100)*amount*(duration//12)),
            interest = interest,
            duration = duration,
        )

        existing = self.session.query(self.database.Lending).filter_by(borrower_name = borrower).first()
        if existing:
            if amount > existing.limit:
                self.show_snack("Try a lower amount.")
                return
            existing.amount_lent += amount
            self.session.commit()
        if amount > 1000:
            self.show_snack("Try a lower amount.")
            return
        vault = self.session.query(self.database.Vault).filter_by(vault_name = vault).first()
        if not vault:
            self.show_snack("Vault not found. Please create one")
            return
        if vault.vault_amount < amount:
            self.show_snack("Failed! Not enough money in vault.")
            return
        vault.vault_amount -= amount
        self.session.add(new_borrower)
        self.session.commit()
        self.show_borrowers()
        self.get_borrowers()
        self.get_vaults()
        self.borrowers_dialog.dismiss()
        self.show_snack("Lent successfully")
    
    def lenders_form(self):
        self.new_lender_name = MDTextField(MDTextFieldHintText(text = "Full Name: "))
        self.amount_to_lend = MDTextField(MDTextFieldHintText(text = "Amount: "), input_filter = "float")
        self.lending_interest = MDTextField(MDTextFieldHintText(text = "Interest: "), input_filter = "int")
        self.lending_duration = MDTextField(MDTextFieldHintText(text = "Duration(Months): "), input_filter = "int")
        self.lending_vault = MDTextField(MDTextFieldHintText(text = "Vault: "))

        content = MDDialogContentContainer(orientation = "vertical", padding = dp(10), spacing = dp(20))
        content.add_widget(self.new_lender_name)
        content.add_widget(self.amount_to_lend)
        content.add_widget(self.lending_interest)
        content.add_widget(self.lending_duration)
        content.add_widget(self.lending_vault)

        self.lenders_dialog = MDDialog(
            MDDialogIcon(icon = "hand-coin-outline"),
            MDDialogHeadlineText(text = "Borrow Money"),
            content,
            MDDialogButtonContainer(
                Widget(),
                MDButton(MDButtonText(text = "Borrow"), on_release = lambda x: self.borrow_money()),
                MDButton(MDButtonText(text = "Cancel"), on_release = lambda x: self.lenders_dialog.dismiss()),
                padding = dp(10),
                spacing = dp(20)
            )
        )
        self.lenders_dialog.open()
    
    def borrow_money(self):
        lender_name = self.new_lender_name.text.strip().upper()
        amount = float(self.amount_to_lend.text.strip())
        interest = int(self.lending_interest.text.strip())
        duration = int(self.lending_duration.text.strip())
        vault = self.lending_vault.text.strip().upper()
        
        new_lender = self.database.Borrowing(
            lender_name = lender_name,
            amount_borrowed = amount + ((interest/100)*amount*(duration//12)),
            interest = interest,
            duration = duration,
        )

        existing = self.session.query(self.database.Borrowing).filter_by(lender_name = lender_name).first()
        if existing:
            if amount > existing.limit:
                self.show_snack("Try a lower amount.")
                return
            existing.amount_lent += amount
            self.session.commit()
        if amount > 1000:
            self.show_snack("Try a lower amount.")
            return
        vault = self.session.query(self.database.Vault).filter_by(vault_name = vault).first()
        if not vault:
            self.show_snack("Vault not found. Please create one")
            return
        vault.vault_amount += amount
        self.session.add(new_lender)
        self.session.commit()
        self.show_lenders()
        self.get_lenders()
        self.get_vaults()
        self.lenders_dialog.dismiss()
        self.show_snack("Borrowed successfully")
    
    def expenses_form(self):
        self.new_expense_name = MDTextField(MDTextFieldHintText(text = "Expense: "))
        self.expense_amount = MDTextField(MDTextFieldHintText(text = "Amount: "), input_filter = "float")
        self.expense_type = MDTextField(MDTextFieldHintText(text = "Type: "))
        self.expense_vault = MDTextField(MDTextFieldHintText(text = "Vault: "))

        content = MDDialogContentContainer(orientation = "vertical", padding = dp(10), spacing = dp(20))
        content.add_widget(self.new_expense_name)
        content.add_widget(self.expense_type)
        content.add_widget(self.expense_amount)
        content.add_widget(self.expense_vault)

        self.expenses_dialog = MDDialog(
            MDDialogIcon(icon = "cart-minus"),
            MDDialogHeadlineText(text = "Add Expense"),
            content,
            MDDialogButtonContainer(
                Widget(),
                MDButton(MDButtonText(text = "Add"), on_release = lambda x: self.add_expense()),
                MDButton(MDButtonText(text = "Cancel"), on_release = lambda x: self.expenses_dialog.dismiss()),
                padding = dp(10),
                spacing = dp(20)
            )
        )
        self.expenses_dialog.open()
    
    def add_expense(self):
        expense_name = self.new_expense_name.text.strip().upper()
        amount = float(self.expense_amount.text.strip())
        type = self.expense_type.text.strip().upper()
        vault = self.expense_vault.text.strip().upper()
        
        new_expense = self.database.Expens(
            expense_name = expense_name,
            total_amount = amount,
            expense_type = type
        )

        vault = self.session.query(self.database.Vault).filter_by(vault_name = vault).first()
        if not vault:
            self.show_snack("Vault not found. Please create one")
            return
        if vault.vault_amount < amount:
            self.show_snack("Failed! Not enough money in vault.")
            return
        vault.vault_amount -= amount
        self.session.add(new_expense)
        self.session.commit()
        self.show_expenses()
        self.get_expenses()
        self.get_vaults()
        self.expenses_dialog.dismiss()
        self.show_snack("Expense added successfully")
    
    def edit_vault_form(self, vault_id: int):
        vault = self.session.query(self.database.Vault).filter_by(vault_id = vault_id).first()
        if not vault:
            self.show_snack("Vault not found")
            return
        
        vault_name = vault.vault_name
        vault_amount = vault.vault_amount

        self.edit_vault_name = MDTextField(MDTextFieldHintText(text = "Vault Name"), text = vault_name)
        self.edit_vault_amount = MDTextField(MDTextFieldHintText(text = "Vault Amount"), text = str(vault_amount))

        content = MDDialogContentContainer(orientation = "vertical", spacing = dp(20), padding = dp(10))
        content.add_widget(self.edit_vault_name)
        content.add_widget(self.edit_vault_amount)

        self.edit_vault_dialog = MDDialog(
            MDDialogIcon(icon = "safe"),
            MDDialogHeadlineText(text = "Edit Vault"),
            content,
            MDDialogButtonContainer(
                Widget(),
                MDButton(MDButtonText(text = "Edit"), on_release = lambda x, vault = vault: self.edit_vault(vault)),
                MDButton(MDButtonText(text = "Cancel"), on_release = lambda x: self.edit_vault_dialog.dismiss()),
                spacing = dp(20),
                padding = dp(10)
            )
        )
        self.edit_vault_dialog.open()
    
    def edit_vault(self, vault):
        vault.vault_name = self.edit_vault_name.text.strip().upper()
        vault.vault_amount = float(self.edit_vault_amount.text.strip())
        self.session.commit()
        self.show_vaults()
        self.get_vaults()
        self.edit_vault_dialog.dismiss()
        self.show_snack("Vault edited successfully!")
    
    def delete_vault(self, vault_id: int):
        vault = self.session.query(self.database.Vault).filter_by(vault_id = vault_id).first()
        if not vault:
            self.show_snack("Vault not found")
            return
        self.session.delete(vault)
        self.session.commit()
        self.show_vaults()
        self.get_vaults()
        self.show_snack("Vault deleted successfully!")
    
    def edit_borrower_form(self, lending_id: int):
        borrower = self.session.query(self.database.Lending).filter_by(lending_id = lending_id).first()
        if not borrower:
            self.show_snack("Borrower not found")
            return
        
        borrower_name = borrower.borrower_name
        amount_lent = borrower.amount_lent
        limmit = borrower.limit

        self.edit_borrower_name = MDTextField(MDTextFieldHintText(text = "Name"), text = borrower_name)
        self.edit_amount_borrowed = MDTextField(MDTextFieldHintText(text = "Amount"), text = str(amount_lent))
        self.edit_borrower_limit = MDTextField(MDTextFieldHintText(text = "Limit"), text = str(limmit))

        content = MDDialogContentContainer(orientation = "vertical", spacing = dp(20), padding = dp(10))
        content.add_widget(self.edit_borrower_name)
        content.add_widget(self.edit_amount_borrowed)
        content.add_widget(self.edit_borrower_limit)

        self.edit_borrower_dialog = MDDialog(
            MDDialogIcon(icon = "account-cash"),
            MDDialogHeadlineText(text = "Edit Borrower"),
            content,
            MDDialogButtonContainer(
                Widget(),
                MDButton(MDButtonText(text = "Edit"), on_release = lambda x, borrower = borrower: self.edit_borrower(borrower)),
                MDButton(MDButtonText(text = "Cancel"), on_release = lambda x: self.edit_borrower_dialog.dismiss()),
                spacing = dp(20),
                padding = dp(10)
            )
        )
        self.edit_borrower_dialog.open()
    
    def edit_borrower(self, borrower):
        borrower.borrower_name = self.edit_borrower_name.text.strip().upper()
        borrower.amount_lent = float(self.edit_amount_borrowed.text.strip())
        borrower.limit = self.edit_borrower_limit.text.strip().upper()
        self.session.commit()
        self.show_borrowers()
        self.get_borrowers()
        self.edit_borrower_dialog.dismiss()
        self.show_snack("Borrower edited successfully!")
    
    def delete_borrower(self, lending_id: int):
        borrower = self.session.query(self.database.Lending).filter_by(lending_id = lending_id).first()
        if not borrower:
            self.show_snack("Borrower not found")
            return
        self.session.delete(borrower)
        self.session.commit()
        self.show_borrowers()
        self.get_borrowers()
        self.show_snack("Borrower deleted successfully!")
    
    def edit_lender_form(self, borrowing_id: int):
        lender = self.session.query(self.database.Borrowing).filter_by(borrowing_id = borrowing_id).first()
        if not lender:
            self.show_snack("Lender not found")
            return
        
        lender_name = lender.lender_name
        amount_borrowed = lender.amount_borrowed
        limmit = lender.limit

        self.edit_lender_name = MDTextField(MDTextFieldHintText(text = "Name"), text = lender_name)
        self.edit_amount_lent = MDTextField(MDTextFieldHintText(text = "Amount"), text = str(amount_borrowed))
        self.edit_lender_limit = MDTextField(MDTextFieldHintText(text = "Limit"), text = str(limmit))

        content = MDDialogContentContainer(orientation = "vertical", spacing = dp(20), padding = dp(10))
        content.add_widget(self.edit_lender_name)
        content.add_widget(self.edit_amount_lent)
        content.add_widget(self.edit_lender_limit)

        self.edit_lender_dialog = MDDialog(
            MDDialogIcon(icon = "hand-coin-outline"),
            MDDialogHeadlineText(text = "Edit Lender"),
            content,
            MDDialogButtonContainer(
                Widget(),
                MDButton(MDButtonText(text = "Edit"), on_release = lambda x, lender = lender: self.edit_lender(lender)),
                MDButton(MDButtonText(text = "Cancel"), on_release = lambda x: self.edit_lender_dialog.dismiss()),
                spacing = dp(20),
                padding = dp(10)
            )
        )
        self.edit_lender_dialog.open()
    
    def edit_lender(self, lender):
        lender.borrower_name = self.edit_lender_name.text.strip().upper()
        lender.amount_lent = float(self.edit_amount_lent.text.strip())
        lender.limit = self.edit_lender_limit.text.strip().upper()
        self.session.commit()
        self.show_lenders()
        self.get_lenders()
        self.edit_lender_dialog.dismiss()
        self.show_snack("Lender edited successfully!")
    
    def delete_lender(self, borrowing_id: int):
        lender = self.session.query(self.database.Borrowing).filter_by(borrowing_id = borrowing_id).first()
        if not lender:
            self.show_snack("Lender not found")
            return
        self.session.delete(lender)
        self.session.commit()
        self.show_lenders()
        self.get_lenders()
        self.show_snack("Lender deleted successfully!")
    
    def edit_expense_form(self, expense_id: int):
        expense = self.session.query(self.database.Expens).filter_by(expens_id = expense_id).first()
        if not expense:
            self.show_snack("Expense not found")
            return
        
        expense_name = expense.expense_name
        expense_amount = expense.total_amount

        self.edit_expense_name = MDTextField(MDTextFieldHintText(text = "Name"), text = expense_name)
        self.edit_expense_amount = MDTextField(MDTextFieldHintText(text = "Amount"), text = str(expense_amount))

        content = MDDialogContentContainer(orientation = "vertical", spacing = dp(20), padding = dp(10))
        content.add_widget(self.edit_expense_name)
        content.add_widget(self.edit_expense_amount)

        self.edit_expense_dialog = MDDialog(
            MDDialogIcon(icon = "cart-minus"),
            MDDialogHeadlineText(text = "Edit Expense"),
            content,
            MDDialogButtonContainer(
                Widget(),
                MDButton(MDButtonText(text = "Edit"), on_release = lambda x, expense = expense: self.edit_expense(expense)),
                MDButton(MDButtonText(text = "Cancel"), on_release = lambda x: self.edit_expense_dialog.dismiss()),
                spacing = dp(20),
                padding = dp(10)
            )
        )
        self.edit_expense_dialog.open()
    
    def edit_expense(self, expense):
        expense.expense_name = self.edit_expense_name.text.strip().upper()
        expense.total_amount = float(self.edit_expense_amount.text.strip())
        self.session.commit()
        self.show_expenses()
        self.get_expenses()
        self.edit_expense_dialog.dismiss()
        self.show_snack("Expense edited successfully!")
    
    def delete_expense(self, expense_id: int):
        expense = self.session.query(self.database.Expens).filter_by(expens_id = expense_id).first()
        if not expense:
            self.show_snack("Expense not found")
            return
        self.session.delete(expense)
        self.session.commit()
        self.show_expenses()
        self.get_expenses()
        self.show_snack("Expense deleted successfully!")


    def show_snack(self, text):
        MDSnackbar(
            MDSnackbarText(text=text), 
            pos_hint={'center_x': 0.5}, 
            size_hint_x=0.5, 
            orientation='horizontal'
        ).open()


if __name__ == "__main__":
    app = MoneyManager()
    app.run()
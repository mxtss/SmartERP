from flask import Flask, render_template, request, redirect, url_for
from config import Config
from database.db import db
from models.customer import Customer
from models.product import Product
from models.supplier import Supplier
from models.purchase import Purchase
from models.sale import Sale
from models.company import Company
from models.ledger import Ledger
from models.group import Group
from models.stock_group import StockGroup
from models.unit import Unit
from models.contra import Contra
from models.payment import Payment
from models.receipt import Receipt
from models.journal import Journal
from models.credit_note import CreditNote
from models.debit_note import DebitNote
from models.invoice import Invoice
from models.bank import Bank
from models.stock_adjustment import StockAdjustment
from models.stock_transfer import StockTransfer
from xhtml2pdf import pisa
from io import BytesIO
from flask import make_response
from models.cheque import Cheque
from models.fund_transfer import FundTransfer
from models.gst_record import GSTRecord

app = Flask(__name__)

app.config.from_object(Config)

db.init_app(app)

USERNAME = "admin"
PASSWORD = "admin123"


@app.route("/")
def home():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            return redirect(url_for("select_company"))

        return render_template(
            "login.html",
            error="Invalid Username or Password"
        )

    return render_template("login.html")

@app.route("/customers", methods=["GET", "POST"])
def customers():

    if request.method == "POST":

        customer = Customer(
            
            name=request.form["name"],
            
            phone=request.form["phone"],
            
            gst_number=request.form["gst_number"],
            
            email=request.form["email"],
            
            address=request.form["address"],
            
            outstanding=request.form["outstanding"]
            
        )

        db.session.add(customer)

        db.session.commit()

        return redirect(url_for("customers"))

    all_customers = Customer.query.all()

    return render_template(

        "customer/customer.html",

        customers=all_customers

    )

@app.route("/inventory", methods=["GET", "POST"])
def inventory():

    if request.method == "POST":

        product = Product(

    name=request.form["name"],

    sku=request.form["sku"],

    hsn=request.form["hsn"],

    category=request.form["category"],

    stock_group=request.form["stock_group"],

    unit=request.form["unit"],

    quantity=int(request.form["quantity"]),

    purchase_price=float(request.form["purchase_price"]),

    price=float(request.form["price"]),

    gst=float(request.form["gst"])

)

        db.session.add(product)

        db.session.commit()

        return redirect(url_for("inventory"))

    products = Product.query.all()
    units = Unit.query.all()

    return render_template(
        "inventory/inventory.html",
        products=products,
        units=units
    )

@app.route("/suppliers", methods=["GET", "POST"])
def suppliers():

    if request.method == "POST":

        supplier = Supplier(

    name=request.form["name"],

    phone=request.form["phone"],

    email=request.form["email"],

    address=request.form["address"],

    outstanding=request.form["outstanding"]

)

        db.session.add(supplier)

        db.session.commit()

        return redirect(url_for("suppliers"))

    suppliers = Supplier.query.all()

    return render_template(
        "supplier/supplier.html",
        suppliers=suppliers
    )

@app.route("/purchase", methods=["GET", "POST"])
def purchase():

    if request.method == "POST":

        purchase = Purchase(
            supplier=request.form["supplier"],
            product=request.form["product"],
            quantity=int(request.form["quantity"]),
            price=float(request.form["price"])
        )

        db.session.add(purchase)

        # Update Stock
        product = Product.query.filter_by(
            name=request.form["product"]
        ).first()

        if product:
            product.quantity += int(request.form["quantity"])

        db.session.commit()

        return redirect(url_for("purchase"))

    suppliers = Supplier.query.all()

    products = Product.query.all()

    return render_template(
    "purchase/purchase.html",
    suppliers=suppliers,
    products=products,
    purchases=Purchase.query.all()
)

@app.route("/sales", methods=["GET", "POST"])
def sales():

    if request.method == "POST":

        quantity = int(request.form["quantity"])

        product = Product.query.filter_by(
            name=request.form["product"]
        ).first()

        if product.quantity < quantity:

            sales = Sale.query.all()

            return render_template(
                "sales/sales.html",
                customers=Customer.query.all(),
                products=Product.query.all(),
                sales=sales,
                error="Not enough stock available!"
            )

        product.quantity -= quantity

        sale = Sale(
            customer=request.form["customer"],
            product=request.form["product"],
            quantity=quantity,
            price=float(request.form["price"])
        )

        db.session.add(sale)
        db.session.commit()

        return redirect(url_for("sales"))

    return render_template(
        "sales/sales.html",
        customers=Customer.query.all(),
        products=Product.query.all(),
        sales=Sale.query.all(),
        error=None
    )

@app.route("/reports")
def reports():

    return render_template(

        "reports/report.html",

        customer_count=Customer.query.count(),

        supplier_count=Supplier.query.count(),

        product_count=Product.query.count(),

        sale_count=Sale.query.count(),

        purchase_count=Purchase.query.count(),

        products=Product.query.all()

    )

@app.route("/select_company")
def select_company():

    return render_template(
        "company/select_company.html",
        companies=Company.query.all()
    )

@app.route("/dashboard")
def dashboard():

    return render_template(

        "dashboard.html",

        customer_count=Customer.query.count(),

        supplier_count=Supplier.query.count(),

        product_count=Product.query.count(),

        sale_count=Sale.query.count()

    )

@app.route("/logout")
def logout():

    return redirect(url_for("login"))

@app.route("/delete_customer/<int:id>")
def delete_customer(id):

    customer = Customer.query.get(id)

    db.session.delete(customer)

    db.session.commit()

    return redirect(url_for("customers"))

@app.route("/company", methods=["GET","POST"])
def company():

    if request.method=="POST":

        c=Company(

            name=request.form["name"],

            address=request.form["address"],

            gst=request.form["gst"],

            financial_year=request.form["financial_year"],

            phone=request.form["phone"],

            state=request.form["state"]

        )

        db.session.add(c)

        db.session.commit()

        return redirect(url_for("company"))

    return render_template(
        "company/company.html",
        companies=Company.query.all()
    )


@app.route("/delete_company/<int:id>")
def delete_company(id):

    company=Company.query.get(id)

    db.session.delete(company)

    db.session.commit()

    return redirect(url_for("company"))

@app.route("/ledger", methods=["GET","POST"])
def ledger():

    if request.method=="POST":

        l=Ledger(

            name=request.form["name"],

            group=request.form["group"],

            opening_balance=request.form["opening_balance"],

            ledger_type=request.form["ledger_type"]

        )

        db.session.add(l)

        db.session.commit()

        return redirect(url_for("ledger"))

    return render_template(
        "ledger/ledger.html",
        ledgers=Ledger.query.all()
    )


@app.route("/delete_ledger/<int:id>")
def delete_ledger(id):

    ledger=db.session.get(Ledger,id)

    db.session.delete(ledger)

    db.session.commit()

    return redirect(url_for("ledger"))

@app.route("/group", methods=["GET","POST"])
def group():

    if request.method=="POST":

        g=Group(

            name=request.form["name"],

            nature=request.form["nature"]

        )

        db.session.add(g)

        db.session.commit()

        return redirect(url_for("group"))

    return render_template(
        "group/group.html",
        groups=Group.query.all()
    )


@app.route("/delete_group/<int:id>")
def delete_group(id):

    group=db.session.get(Group,id)

    db.session.delete(group)

    db.session.commit()

    return redirect(url_for("group"))

@app.route("/stock_group", methods=["GET","POST"])
def stock_group():

    if request.method=="POST":

        sg = StockGroup(

            name=request.form["name"],

            description=request.form["description"]

        )

        db.session.add(sg)

        db.session.commit()

        return redirect(url_for("stock_group"))

    return render_template(

        "stock_group/stock_group.html",

        groups=StockGroup.query.all()

    )


@app.route("/delete_stock_group/<int:id>")
def delete_stock_group(id):

    group = db.session.get(StockGroup, id)

    db.session.delete(group)

    db.session.commit()

    return redirect(url_for("stock_group"))

@app.route("/unit", methods=["GET", "POST"])
def unit():

    if request.method == "POST":

        unit = Unit(
            name=request.form["name"],
            symbol=request.form["symbol"]
        )

        db.session.add(unit)
        db.session.commit()

        return redirect(url_for("unit"))

    units = Unit.query.all()

    return render_template(
        "unit/unit.html",
        units=units
    )


@app.route("/delete_unit/<int:id>")
def delete_unit(id):

    unit=db.session.get(Unit,id)

    db.session.delete(unit)

    db.session.commit()

    return redirect(url_for("unit"))

@app.route("/contra", methods=["GET","POST"])
def contra():

    if request.method=="POST":

        c = Contra(

            from_account=request.form["from_account"],

            to_account=request.form["to_account"],

            amount=request.form["amount"]

        )

        db.session.add(c)

        db.session.commit()

        return redirect(url_for("contra"))

    return render_template(

        "contra/contra.html",

        vouchers=Contra.query.all()

    )

@app.route("/payment", methods=["GET","POST"])
def payment():

    if request.method=="POST":

        payment = Payment(

            ledger=request.form["ledger"],

            purpose=request.form["purpose"],

            amount=request.form["amount"]

        )

        db.session.add(payment)

        db.session.commit()

        return redirect(url_for("payment"))

    return render_template(

        "payment/payment.html",

        payments=Payment.query.all()

    )

@app.route("/receipt", methods=["GET","POST"])
def receipt():

    if request.method=="POST":

        r = Receipt(

            customer=request.form["customer"],

            purpose=request.form["purpose"],

            amount=request.form["amount"]

        )

        db.session.add(r)

        db.session.commit()

        return redirect(url_for("receipt"))

    return render_template(

        "receipt/receipt.html",

        receipts=Receipt.query.all()

    )

@app.route("/journal", methods=["GET","POST"])
def journal():

    if request.method=="POST":

        j = Journal(

            debit=request.form["debit"],

            credit=request.form["credit"],

            amount=request.form["amount"],

            narration=request.form["narration"]

        )

        db.session.add(j)

        db.session.commit()

        return redirect(url_for("journal"))

    return render_template(
        "journal/journal.html",
        journals=Journal.query.all()
    )

@app.route("/credit_note",methods=["GET","POST"])
def credit_note():

    if request.method=="POST":

        c=CreditNote(

            customer=request.form["customer"],

            product=request.form["product"],

            quantity=request.form["quantity"],

            reason=request.form["reason"]

        )

        db.session.add(c)

        db.session.commit()

        return redirect(url_for("credit_note"))

    return render_template(
        "credit_note/credit_note.html",
        notes=CreditNote.query.all()
    )

@app.route("/debit_note",methods=["GET","POST"])
def debit_note():

    if request.method=="POST":

        d=DebitNote(

            supplier=request.form["supplier"],

            product=request.form["product"],

            quantity=request.form["quantity"],

            reason=request.form["reason"]

        )

        db.session.add(d)

        db.session.commit()

        return redirect(url_for("debit_note"))

    return render_template(
        "debit_note/debit_note.html",
        notes=DebitNote.query.all()
    )

@app.route("/invoice", methods=["GET","POST"])
def invoice():

    if request.method=="POST":

        quantity = int(request.form["quantity"])

        price = float(request.form["price"])

        gst = float(request.form["gst"])

        subtotal = quantity * price

        total = subtotal + (subtotal * gst / 100)

        invoice = Invoice(

            invoice_no="INV-"+str(Invoice.query.count()+1).zfill(4),

            invoice_type=request.form["invoice_type"],

            customer=request.form["customer"],

            product=request.form["product"],

            quantity=quantity,

            price=price,

            gst=gst,

            total=total

        )

        db.session.add(invoice)

        db.session.commit()

        return redirect(url_for("invoice"))

    return render_template(

        "billing/invoice.html",

        invoices=Invoice.query.all(),

        customers=Customer.query.all(),

        products=Product.query.all()

    )

@app.route("/print_invoice/<int:id>")
def print_invoice(id):

    invoice = db.session.get(Invoice,id)

    return render_template(

        "billing/print_invoice.html",

        invoice=invoice

    )

@app.route("/bank", methods=["GET","POST"])
def bank():

    if request.method=="POST":

        bank = Bank(

            bank_name=request.form["bank_name"],

            account_number=request.form["account_number"],

            ifsc=request.form["ifsc"],

            balance=request.form["balance"]

        )

        db.session.add(bank)

        db.session.commit()

        return redirect(url_for("bank"))

    return render_template(

        "bank/bank.html",

        banks=Bank.query.all()

    )

@app.route("/gst")
def gst():

    sales = Sale.query.all()

    purchases = Purchase.query.all()

    total_sales = sum(s.price * s.quantity for s in sales)

    total_purchase = sum(p.price * p.quantity for p in purchases)

    gst_sales = total_sales * 0.18

    gst_purchase = total_purchase * 0.18

    return render_template(

        "gst/gst.html",

        sales_gst=gst_sales,

        purchase_gst=gst_purchase,

        payable=gst_sales-gst_purchase

    )

@app.route("/low_stock")
def low_stock():

    products = Product.query.filter(Product.quantity < 10).all()

    return render_template(

        "reports/low_stock.html",

        products=products

    )

@app.route("/balance_sheet")
def balance_sheet():

    assets = Product.query.count()

    liabilities = Supplier.query.count()

    return render_template(

        "reports/balance_sheet.html",

        assets=assets,

        liabilities=liabilities

    )

@app.route("/stock_adjustment", methods=["GET","POST"])
def stock_adjustment():

    if request.method=="POST":

        product = Product.query.filter_by(
            name=request.form["product"]
        ).first()

        old_qty = product.quantity

        new_qty = int(request.form["new_quantity"])

        product.quantity = new_qty

        adjustment = StockAdjustment(

            product=product.name,

            old_quantity=old_qty,

            new_quantity=new_qty,

            reason=request.form["reason"]

        )

        db.session.add(adjustment)

        db.session.commit()

        return redirect(url_for("stock_adjustment"))

    return render_template(

        "inventory/stock_adjustment.html",

        products=Product.query.all(),

        adjustments=StockAdjustment.query.all()

    )

@app.route("/stock_transfer", methods=["GET", "POST"])
def stock_transfer():

    if request.method == "POST":

        transfer = StockTransfer(

            product=request.form["product"],

            from_location=request.form["from_location"],

            to_location=request.form["to_location"],

            quantity=int(request.form["quantity"])

        )

        db.session.add(transfer)

        db.session.commit()

        return redirect(url_for("stock_transfer"))

    return render_template(

        "inventory/stock_transfer.html",

        products=Product.query.all(),

        transfers=StockTransfer.query.all()

    )

@app.route("/inventory_valuation")
def inventory_valuation():

    products = Product.query.all()

    total_value = 0

    for product in products:

        total_value += product.quantity * product.price

    return render_template(

        "inventory/inventory_valuation.html",

        products=products,

        total_value=total_value

    )

@app.route("/reserved_stock")
def reserved_stock():

    products = Product.query.all()

    return render_template(

        "inventory/reserved_stock.html",

        products=products

    )

@app.route("/damaged_stock")
def damaged_stock():

    return render_template(

        "inventory/damaged_stock.html",

        products=Product.query.all()

    )

@app.route("/reorder_level")
def reorder_level():

    products = Product.query.filter(

        Product.quantity <= Product.reorder_level

    ).all()

    return render_template(

        "inventory/reorder_level.html",

        products=products

    )

@app.route("/invoice/pdf/<int:id>")
def invoice_pdf(id):

    invoice = db.session.get(Invoice, id)

    html = render_template(

        "billing/print_invoice.html",

        invoice=invoice

    )

    pdf = BytesIO()

    pisa.CreatePDF(html, pdf)

    response = make_response(pdf.getvalue())

    response.headers["Content-Type"] = "application/pdf"

    response.headers["Content-Disposition"] = f"attachment; filename={invoice.invoice_no}.pdf"

    return response

@app.route("/invoice/email/<int:id>")
def email_invoice(id):

    invoice = db.session.get(Invoice, id)

    return render_template(

        "billing/email_invoice.html",

        invoice=invoice

    )

@app.route("/edit_customer/<int:id>", methods=["GET","POST"])
def edit_customer(id):

    customer = db.session.get(Customer, id)

    if request.method == "POST":

        customer.name = request.form["name"]
        customer.phone = request.form["phone"]
        customer.email = request.form["email"]
        customer.address = request.form["address"]
        customer.gst_number = request.form["gst_number"]
        customer.outstanding = request.form["outstanding"]

        db.session.commit()

        return redirect(url_for("customers"))

    return render_template(

        "customer/edit_customer.html",

        customer=customer

    )

@app.route("/customer_statement/<int:id>")
def customer_statement(id):

    customer = db.session.get(Customer, id)

    sales = Sale.query.filter_by(

        customer=customer.name

    ).all()

    return render_template(

        "customer/customer_statement.html",

        customer=customer,

        sales=sales

    )

@app.route("/customer_ledger/<int:id>")
def customer_ledger(id):

    customer = db.session.get(Customer, id)

    sales = Sale.query.filter_by(

        customer=customer.name

    ).all()

    total = sum(s.price * s.quantity for s in sales)

    return render_template(

        "customer/customer_ledger.html",

        customer=customer,

        sales=sales,

        total=total

    )

@app.route("/supplier_purchase/<int:id>")
def supplier_purchase(id):

    supplier = db.session.get(Supplier, id)

    purchases = Purchase.query.filter_by(

        supplier=supplier.name

    ).all()

    return render_template(

        "supplier/purchase_history.html",

        supplier=supplier,

        purchases=purchases

    )

@app.route("/supplier_payment/<int:id>")
def supplier_payment(id):

    supplier = db.session.get(Supplier, id)

    purchases = Purchase.query.filter_by(

        supplier=supplier.name

    ).all()

    total = sum(

        p.price * p.quantity

        for p in purchases

    )

    return render_template(

        "supplier/payment_history.html",

        supplier=supplier,

        purchases=purchases,

        total=total

    )

@app.route("/supplier_dues/<int:id>")
def supplier_dues(id):

    supplier = db.session.get(Supplier, id)

    return render_template(

        "supplier/dues.html",

        supplier=supplier

    )

@app.route("/fund_transfer", methods=["GET","POST"])
def fund_transfer():

    if request.method == "POST":

        transfer = FundTransfer(

            from_bank=request.form["from_bank"],

            to_bank=request.form["to_bank"],

            amount=request.form["amount"]

        )

        db.session.add(transfer)

        db.session.commit()

        return redirect(url_for("fund_transfer"))

    return render_template(

        "bank/fund_transfer.html",

        banks=Bank.query.all(),

        transfers=FundTransfer.query.all()

    )

@app.route("/bank_reconciliation")
def bank_reconciliation():

    banks = Bank.query.all()

    return render_template(

        "bank/bank_reconciliation.html",

        banks=banks

    )

@app.route("/cheque", methods=["GET","POST"])
def cheque():

    if request.method == "POST":

        cheque = Cheque(

            cheque_number=request.form["cheque_number"],

            bank=request.form["bank"],

            amount=request.form["amount"],

            status=request.form["status"]

        )

        db.session.add(cheque)

        db.session.commit()

        return redirect(url_for("cheque"))

    return render_template(

        "bank/cheque.html",

        cheques=Cheque.query.all()

    )

@app.route("/gst_register")
def gst_register():

    invoices = Invoice.query.all()

    records = []

    for invoice in invoices:

        taxable = invoice.quantity * invoice.price

        cgst = taxable * 0.09
        sgst = taxable * 0.09
        igst = taxable * 0.18

        records.append({

            "invoice": invoice.invoice_no,

            "customer": invoice.customer,

            "taxable": taxable,

            "cgst": cgst,

            "sgst": sgst,

            "igst": igst

        })

    return render_template(

        "gst/register.html",

        records=records

    )

@app.route("/tax_summary")
def tax_summary():

    invoices = Invoice.query.all()

    taxable = 0

    cgst = 0

    sgst = 0

    igst = 0

    for invoice in invoices:

        amount = invoice.quantity * invoice.price

        taxable += amount

        cgst += amount * 0.09

        sgst += amount * 0.09

        igst += amount * 0.18

    return render_template(

        "gst/tax_summary.html",

        taxable=taxable,

        cgst=cgst,

        sgst=sgst,

        igst=igst

    )

@app.route("/tax_report")
def tax_report():

    invoices = Invoice.query.all()

    return render_template(

        "gst/tax_report.html",

        invoices=invoices

    )

@app.route("/profit_loss")
def profit_loss():

    sales = Sale.query.all()

    purchases = Purchase.query.all()

    total_sales = sum(s.price * s.quantity for s in sales)

    total_purchase = sum(p.price * p.quantity for p in purchases)

    profit = total_sales - total_purchase

    return render_template(

        "reports/profit_loss.html",

        sales=total_sales,

        purchase=total_purchase,

        profit=profit

    )

@app.route("/trial_balance")
def trial_balance():

    sales = sum(s.price * s.quantity for s in Sale.query.all())

    purchase = sum(p.price * p.quantity for p in Purchase.query.all())

    return render_template(

        "reports/trial_balance.html",

        debit=purchase,

        credit=sales

    )

@app.route("/cash_flow")
def cash_flow():

    income = sum(s.price * s.quantity for s in Sale.query.all())

    expense = sum(p.price * p.quantity for p in Purchase.query.all())

    cash = income - expense

    return render_template(

        "reports/cash_flow.html",

        income=income,

        expense=expense,

        cash=cash

    )

@app.route("/item_movement")
def item_movement():

    return render_template(

        "reports/item_movement.html",

        purchases=Purchase.query.all(),

        sales=Sale.query.all()

    )

@app.route("/daily_sales")
def daily_sales():

    return render_template(

        "reports/daily_sales.html",

        sales=Sale.query.all()

    )

@app.route("/monthly_sales")
def monthly_sales():

    return render_template(

        "reports/monthly_sales.html",

        sales=Sale.query.all()

    )

@app.route("/customer_sales")
def customer_sales():

    return render_template(

        "reports/customer_sales.html",

        sales=Sale.query.all()

    )

@app.route("/purchase_register")
def purchase_register():

    return render_template(

        "reports/purchase_register.html",

        purchases=Purchase.query.all()

    )

@app.route("/supplier_summary")
def supplier_summary():

    return render_template(

        "reports/supplier_summary.html",

        suppliers=Supplier.query.all()

    )

@app.route("/calculator")
def calculator():
    return "<h2>Calculator Module</h2>"

@app.route("/payment_voucher")
def payment_voucher():
    return "<h2>Payment Voucher</h2>"

@app.route("/receipt_voucher")
def receipt_voucher():
    return "<h2>Receipt Voucher</h2>"

@app.route("/journal_voucher")
def journal_voucher():
    return "<h2>Journal Voucher</h2>"

@app.route("/billing")
def billing():
    return redirect(url_for("sales"))

if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)
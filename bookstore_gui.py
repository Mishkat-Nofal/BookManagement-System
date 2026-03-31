'''
    Program: Book Store GUI
    Author: Mishkat Binte Nofal
    Date: December 2025
    Description:
        This is the GUI for the Book Ordering System
'''

import tkinter as tk
from tkinter import ttk, messagebox
from bookstore_core import BookStore

def showFrame(frame):
    '''
    displays the page to be shown
    
    str :param frame: the page to be shown
    '''
    frame.tkraise()

def dropdown():
    '''
    refresh the dropdowns after new data is added
    '''
    customer_list = []
    for customer in store.customers:
        customer_list.append(str(customer.customer_id))

    book_list = []
    for book in store.books:
        book_list.append(str(book.ISBN))

    customer_dropdown['values'] = customer_list
    book_dropdown['values'] = book_list


def add_customer():
    '''
    adds a customer
    '''
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    
    # validating field is not empty
    if not name or not phone or not email:
        # button does nothing
        return

    # validating email
    if '@' not in email:
        messagebox.showerror('Error', 'Invalid email. Must contain @')
        return
    
    # validating phone number
    if not phone.isdigit():
        messagebox.showerror('Error', 'Phone number must contain digits only')
        return
    if len(phone) != 11:
        messagebox.showerror('Error', 'Phone number must contain 11 digits')
        return
    
    customer = store.add_customer(name, phone, email)
    messagebox.showinfo('Success', f'Customer added successfully\nAssigned Customer ID: {customer.customer_id}')

    # clearing fields
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

    customer_tree()

def search_customer():
    '''
    searches for a customer
    '''
    if not search_customer_entry.get():
        # button does nothing
        return
    
    try:
        customerID = int(search_customer_entry.get())
        customer = store.find_customer(customerID)
        if customer:
            search_customer_result.config(text=(
                f'Customer Found:\n'
                f'Customer ID: {customer.customer_id}\n'
                f'Name: {customer.name}\n'
                f'Phone: {customer.phone}\n'
                f'Email: {customer.email}'
            ))
        else:
            search_customer_result.config(text='Customer not found')
    except ValueError:
        messagebox.showerror('Error', 'Customer ID must be a number')

    # clearing fields
    search_customer_entry.delete(0, tk.END)

def customer_tree():
    '''
    displays all the customers
    '''
    # clearing existing rows
    for row in search_customer_tree.get_children():
        search_customer_tree.delete(row)

    # inserting customers
    for customer in store.customers:
        search_customer_tree.insert("", tk.END, values=(customer.customer_id, customer.name, customer.phone, customer.email))

def add_book():
    '''
    adds a book
    '''
    isbn = isbn_entry.get()
    title = title_entry.get()
    price = price_entry.get()
    author = author_entry.get()

    # validating field is not empty
    if not isbn or not title or not price or not author:
        # button does nothing
        return
    
    # validating price
    try:
        price = float(price)
        store.add_book(isbn, title, price, author)
        messagebox.showinfo('Success', 'Book added successfully')
    except ValueError:
        messagebox.showerror('Error', 'Price must be a number')

    # clearing fields
    isbn_entry.delete(0, tk.END)
    title_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    author_entry.delete(0, tk.END)

    book_tree()

def search_book():
    '''
    searches for a book
    '''
    isbn = search_book_entry.get()

    if not isbn:
        # button does nothing
        return
    
    book = store.find_book(isbn)
    if book:
        search_book_result.config(
            text=(
                f'Book Found:\n'
                f'ISBN: {book.ISBN}\n'
                f'Title: {book.title}\n'
                f'Author: {book.author}\n'
                f'Price: £{book.price}'
            )
        )
    else:
        search_book_result.config(text='Book not found')

    # clearing fields
    search_book_entry.delete(0, tk.END)

def book_tree():
    '''
    displays all the books
    '''
    # clearing existing rows
    for row in search_book_tree.get_children():
        search_book_tree.delete(row)

    # inserting books
    for book in store.books:
        search_book_tree.insert("", tk.END, values=(book.ISBN, book.title, book.author, book.price))

def place_order():
    '''
    places an order
    '''
    customer_id = customer_dropdown.get()
    isbn = book_dropdown.get()
    urgent = urgent_check.get()

    if not customer_id:
        return
    if not isbn:
        return

    try:
        invoice = store.place_order(int(customer_id), isbn, urgent)
        messagebox.showinfo('Success', f'Order placed successfully\nInvoice Number: {invoice.number}')
    except ValueError as e:
        messagebox.showerror('Error', str(e))

    
    # clearing fields
    # reference: plus2net (2019). Subhendu Mohapatra. [online] Plus2net.com. Available at: https://www.plus2net.com/python/tkinter-checkbutton.php#google_vignette [Accessed 28 Dec. 2025].
    customer_dropdown.set('')
    book_dropdown.set('')
    urgent_check.set(False)

def update_invoice():
    '''
    updates the invoices automatically
    '''
    
    # clearing existing rows
    # reference: runebook.dev. (2025). Friendly Guide to Python’s Treeview: Fixing get_children() Headaches. [online] Available at: https://runebook.dev/en/docs/python/library/tkinter.ttk/tkinter.ttk.Treeview.get_children#google_vignette [Accessed 28 Dec. 2025].
    for row in invoice_tree.get_children():
        invoice_tree.delete(row)

    # inserting updated rows
    for invoice in store.list_invoices:
        invoice_tree.insert('', tk.END, values=(invoice.number, invoice.shipping_order._order._customer._customer_id, invoice.book.title, f'£{invoice.total_cost:.2f}'))

def search_invoice():
    '''
    searches for an invoice
    '''
    number = search_invoice_entry.get()
    for invoice in store.list_invoices:
        if invoice.number == number:
            invoice_details_label.config(text=
                                         f'Invoice Number: {invoice.number}\n'
                                         f'Customer ID: {invoice.shipping_order._order._customer._customer_id}\n'
                                         f'Customer Name: {invoice.shipping_order._order._customer.name}\n'
                                         f'Book Title: {invoice.book.title}\n'
                                         f'Book Price: £{invoice.book.price}\n'
                                         f'Shipping cost: £{invoice.shipping_order.cost}\n'
                                         f'Total cost: £{invoice.total_cost}')
            return
    invoice_details_label.config(text="Invoice not found.")

# create a BookStore object
store = BookStore()

# main window
window = tk.Tk()
window.rowconfigure(0, weight=1)
window.columnconfigure(1, weight=1)
window.title('Book Ordering System')
window.geometry('700x500')
window.configure(bg='white')

# navigation bar
navigation_frame = tk.Frame(window, bg='slate gray', width = 180)
navigation_frame.pack(side='left', fill='y')

# main
page = tk.Frame(window, bg='white')
page.pack(side='right', fill='both', expand=True)

page.rowconfigure(0, weight=1)
page.columnconfigure(0, weight=1)


# page frames

# home
home_page = tk.Frame(page, bg='white')
home_page.grid(row=0, column=0, sticky='nsew')
# customer
customer_page = tk.Frame(page, bg='white')
customer_page.grid(row=0, column=0, sticky='nsew')
# book
book_page = tk.Frame(page, bg='white')
book_page.grid(row=0, column=0, sticky='nsew')
# order
order_page = tk.Frame(page, bg='white')
order_page.grid(row=0, column=0, sticky='nsew')
# invoice
invoice_page = tk.Frame(page, bg='white')
invoice_page.grid(row=0, column=0, sticky='nsew')


# home page
tk.Label(home_page, text='Book Ordering System', font=('Arial', 22, 'bold'), bg='white', fg='slate grey').pack(pady=40)
tk.Label(home_page, text='Mishkat Binte Nofal').pack()
tk.Label(home_page, text='25814103').pack()

tk.Button(home_page, text='Customer', bg='light sea green', fg='white', width=25, pady=10, command=lambda: showFrame(customer_page)).pack(pady=10)
tk.Button(home_page, text='Book', bg='light sea green', fg='white', width=25, pady=10, command=lambda: showFrame(book_page)).pack(pady=10)
tk.Button(home_page, text='Order', bg='light sea green', fg='white', width=25, pady=10, command=lambda: showFrame(order_page)).pack(pady=10)
tk.Button(home_page, text='Invoices', bg='light sea green', fg='white', width=25, pady=10, command=lambda: (update_invoice(), showFrame(invoice_page))).pack(pady=10)

# customer page
customer_notebook = ttk.Notebook(customer_page)
customer_notebook.pack(fill='both', expand=True, padx=20, pady=20)
# add customer tab
add_customer_tab = tk.Frame(customer_notebook, bg='white')
customer_notebook.add(add_customer_tab, text='Add Customer')

tk.Label(add_customer_tab, text='Name:', bg='white').grid(row=0, column=0, pady=5, sticky='w')
name_entry = tk.Entry(add_customer_tab)
name_entry.grid(row=0, column=1, pady=5)

tk.Label(add_customer_tab, text='Phone:', bg='white').grid(row=1, column=0, pady=5, sticky='w')
phone_entry = tk.Entry(add_customer_tab)
phone_entry.grid(row=1, column=1, pady=5)

tk.Label(add_customer_tab, text='Email:', bg='white').grid(row=2, column=0, pady=5, sticky='w')
email_entry = tk.Entry(add_customer_tab)
email_entry.grid(row=2, column=1, pady=5)

tk.Button(add_customer_tab, text='Add Customer', bg='light sea green', fg='white', command=add_customer).grid(row=4, column=0, columnspan=2, pady=15)
# search customer tab
search_customer_tab = tk.Frame(customer_notebook, bg='white')
customer_notebook.add(search_customer_tab, text='Search Customer')

tk.Label(search_customer_tab, text='Customer ID:', bg='white').grid(row=0, column=0, pady=5)
search_customer_entry = tk.Entry(search_customer_tab)
search_customer_entry.grid(row=0, column=1, pady=5)

search_customer_result = tk.Label(search_customer_tab, text='', bg='white')
search_customer_result.grid(row=2, column=0, columnspan=2, pady=10)

tk.Button(
    search_customer_tab,
    text='Search',
    bg='light sea green',
    fg='white',
    command=search_customer).grid(row=1, column=0, columnspan=2, pady=10)

search_customer_tree = ttk.Treeview(search_customer_tab, columns=('ID', 'Name', 'Phone', 'Email'), show='headings')

search_customer_tree.heading('ID', text='Customer ID')
search_customer_tree.heading('Name', text='Name')
search_customer_tree.heading('Phone', text='Phone')
search_customer_tree.heading('Email', text='Email')

search_customer_tree.column('ID', width=80)
search_customer_tree.column('Name', width=120)
search_customer_tree.column('Phone', width=120)
search_customer_tree.column('Email', width=120)

search_customer_tree.grid(row=3, column=0, columnspan=2, sticky="nsew", pady=10)

search_customer_tab.rowconfigure(3, weight=1)
search_customer_tab.columnconfigure(0, weight=0)
search_customer_tab.columnconfigure(1, weight=0)

# book page
book_notebook = ttk.Notebook(book_page)
book_notebook.pack(fill='both', expand=True, padx=20, pady=20)
# add book tab
add_book_tab = tk.Frame(book_notebook, bg='white')
book_notebook.add(add_book_tab, text='Add Book')

tk.Label(add_book_tab, text='ISBN:', bg='white').grid(row=0, column=0, pady=5, sticky='w')
isbn_entry = tk.Entry(add_book_tab)
isbn_entry.grid(row=0, column=1, pady=5)

tk.Label(add_book_tab, text='Title:', bg='white').grid(row=1, column=0, pady=5, sticky="w")
title_entry = tk.Entry(add_book_tab)
title_entry.grid(row=1, column=1, pady=5)

tk.Label(add_book_tab, text='Price', bg='white').grid(row=2, column=0, pady=5, sticky="w")
price_entry = tk.Entry(add_book_tab)
price_entry.grid(row=2, column=1, pady=5)

tk.Label(add_book_tab, text='Author:', bg='white').grid(row=3, column=0, pady=5, sticky="w")
author_entry = tk.Entry(add_book_tab)
author_entry.grid(row=3, column=1, pady=5)

tk.Button(add_book_tab, text='Add Book', bg='light sea green', fg='white', command=add_book).grid(row=4, column=0, columnspan=2, pady=15)
# search book tab
search_book_tab = tk.Frame(book_notebook, bg='white')
book_notebook.add(search_book_tab, text='Search Book')

tk.Label(search_book_tab, text='ISBN:', bg='white').grid(row=0, column=0, pady=5)
search_book_entry = tk.Entry(search_book_tab)
search_book_entry.grid(row=0, column=1, pady=5)

search_book_result = tk.Label(search_book_tab, text='', bg='white')
search_book_result.grid(row=2, column=0, columnspan=2, pady=10)

tk.Button(
    search_book_tab,
    text='Search',
    bg='light sea green',
    fg='white',
    command=search_book).grid(row=1, column=0, columnspan=2, pady=10)

search_book_tree = ttk.Treeview(search_book_tab, columns=('ISBN', 'Title', 'Author', 'Price'), show='headings')

search_book_tree.heading('ISBN', text='ISBN')
search_book_tree.heading('Title', text='Title')
search_book_tree.heading('Author', text='Author')
search_book_tree.heading('Price', text='Price')

search_book_tree.column('ISBN', width=80)
search_book_tree.column('Title', width=120)
search_book_tree.column('Author', width=100)
search_book_tree.column('Price', width=150)

search_book_tree.grid(row=3, column=0, columnspan=2, sticky="nsew", pady=10)

search_book_tab.rowconfigure(3, weight=1)
search_book_tab.columnconfigure(0, weight=0)
search_book_tab.columnconfigure(1, weight=0)

# order page
tk.Label(order_page, text='Customer ID:', bg='white').grid(row=0, column=0, pady=5, sticky="w")
customer_dropdown = ttk.Combobox(order_page)
customer_dropdown.grid(row=0, column=1, pady=5)

tk.Label(order_page, text='Book ISBN:', bg='white').grid(row=1, column=0, pady=5, sticky="w")
book_dropdown = ttk.Combobox(order_page)
book_dropdown.grid(row=1, column=1, pady=5)

tk.Label(order_page, text='Urgent Shipping', bg='white').grid(row=2, column=0, pady=5, sticky='w')
urgent_check = tk.BooleanVar()
urgent_checkbox = tk.Checkbutton(order_page, variable=urgent_check, bg='white')
urgent_checkbox.grid(row=2, column=1, pady=5, sticky='w')

tk.Button(order_page, text='Place Order', bg='light sea green', fg='white', command=place_order).grid(row=3, column=0, columnspan=2, pady=20)

# invoice page
tk.Label(invoice_page, text='All Invoices', font=("Arial", 16, "bold"), bg='white').pack(pady=10)

invoice_tree = ttk.Treeview(invoice_page, columns=('number', 'customer', 'title', 'total'), show='headings')

invoice_tree.heading('number', text='Invoice Number')
invoice_tree.heading('customer', text='Customer ID')
invoice_tree.heading('title', text='Book Title')
invoice_tree.heading('total', text='Total (£)')

invoice_tree.column('number', width=100)
invoice_tree.column('customer', width=100)
invoice_tree.column('title', width=200)
invoice_tree.column('total', width=100)

invoice_tree.pack(pady=20)
# searching an invoice
search_invoice_frame = tk.Frame(invoice_page, bg='white')
search_invoice_frame.pack()

tk.Label(search_invoice_frame, text='Invoice Number:', bg='white').grid(row=0, column=0)
search_invoice_entry = tk.Entry(search_invoice_frame)
search_invoice_entry.grid(row=0, column=1)

tk.Button(search_invoice_frame, text='Search', bg="light sea green", fg="white", command=search_invoice).grid(row=0, column=2)

invoice_details_label = tk.Label(invoice_page, text='', bg='white', font=('Arial', 12))
invoice_details_label.pack(pady=10)

# navigation buttons
tk.Button(navigation_frame, text='Home', bg='light blue', fg='black', width=20, pady=10, command=lambda: showFrame(home_page)).pack(pady=5)

tk.Button(navigation_frame, text='Customer', bg='light blue', fg='black', width=20, pady=10, command=lambda: showFrame(customer_page)).pack(pady=5)

tk.Button(navigation_frame, text="Book", bg='light blue', fg='black', width=20, pady=10, command=lambda: showFrame(book_page)).pack(pady=5)

tk.Button(navigation_frame, text="Order", bg='light blue', fg='black', width=20, pady=10, command=lambda: (dropdown(), showFrame(order_page))).pack(pady=5)

tk.Button(navigation_frame, text='Invoices', bg='light blue', fg='black', width=20, pady=10, command=lambda: (update_invoice(), showFrame(invoice_page))).pack(pady=5)

showFrame(home_page)

window.mainloop()
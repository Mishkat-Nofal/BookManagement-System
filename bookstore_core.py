'''
    Program: Book Store Core Program
    Author: Mishkat Binte Nofal
    Date: December 2025
    Description: 
        This program uses a series of classes to manage a Book Ordering System 
'''
from bookstore_inher import Person
from bookstore_inher import Product
from bookstore_inher import PrintDetails
import pickle


class Customer(Person, PrintDetails):
    '''
        Inherits from the Person class
        Stores a customer's details for a Book Ordering System
    '''
    def __init__(self, name, phone, email, customer_id):
        super().__init__(name, phone, email)
        '''
            Initializing a new customer's details

            Parameters:
                customer_id (int): Unique identifier for the customer      
        '''
        self._customer_id = customer_id

    @property
    def customer_id(self):
        '''
            Returns Customer ID
        '''
        return self._customer_id
    
    def __str__(self):
        return f"Customer ID: {self.customer_id}, Name: {self.name}, Phone: {self.phone}, Email: {self.email}"



class Book(Product, PrintDetails):
    '''
        Inherits from the Product class
        Stores Book Details
    '''

    def __init__(self, ISBN, title, price, author):
        super().__init__(title, price)
        '''
            Initializing a new book's details
            
            Parameters:
                str :param ISBN: unique identifier of the book
                str :param author: name of author
        '''
        self.ISBN = ISBN
        self.author = author

    def __str__(self):
        return f"ISBN: {self.ISBN}, Title: {self.title}, Author: {self.author}, Price: £{self.price}"


class Order:
    '''
        Represents an Order with customer details and book details
    '''

    def __init__(self, customer, book):
        '''
        Initializing an order
        
        Customer :param customer: Customer details
        Book :param book: Book details
        '''
        self._customer = customer
        self._book = book

    @property
    def customer(self):
        '''
        Returns the customer
        '''
        return self._customer
    
    @property
    def book(self):
        '''
        Returns the book
        '''
        return self._book
    

class Shipping:
    '''
    This class represents shipping details
    '''

    def __init__(self, order):
        '''
        Initializing shipping details for an order
        
        Order :param order: An instance of the Order class representing the order to be shipped
        '''
        self._order = order
        self._cost = 0.0

    @property
    def cost(self):
        '''
        Returns the shipping cost
        '''
        return self._cost

    @cost.setter
    def cost(self, new):
        '''
        Sets a new cost value
        
        float :param new: New cost
        '''
        self._cost = new

    def calculate_shipping_cost(self, is_urgent):
        '''
        Calculates the shipping cost considering the urgency
        bool :param is_urgent: tells if the shipping is urgent

        Returns the calculated shipping cost
        For example:
        . Standard shipping: £2.50
        . Urgent shipping: £5.00
        '''

        if is_urgent:
            self._cost = 5.0
        else:
            self._cost = 2.5

        return self._cost
    

class Invoice:
    '''
    This class generates the invoice
    '''

    def __init__(self, number, book, shipping_order):
        '''
        Initializing details for the invoice

        str :param number: Invoice Number
        Book :param book: An instance of Book class representing the book in the order
        Shipping :param shipping_order: An instance of Shipping class representing the shipping details of the order
        '''
        self._number = number
        self._book = book
        self._shipping_order = shipping_order
        self._total_cost = 0.0

        self.calculate_total_cost()

    @property
    def number(self):
        '''
        Returns the invoice number
        '''
        return self._number
    
    @number.setter
    def number(self, new):
        '''
        Sets a new value to the invoice number
        '''
        self._number = new

    @property
    def book(self):
        '''
        Returns the book associated with the invoice
        '''
        return self._book

    @property
    def shipping_order(self):
        '''
        Returns the shipping details associated with the invoice
        '''
        return self._shipping_order

    @property
    def total_cost(self):
        '''
        Returns total cost of the order
        '''
        return self._total_cost

    def calculate_total_cost(self):
        '''
        Calculates and returns total cost of the order
        '''
        self._total_cost = self._book.price + self._shipping_order.cost
        return self._total_cost


class BookStore:
    '''
    This class stores all the invoices and helps in searching for them
    '''

    def __init__(self):
        '''
        Initiating a list of customers, books and invoices
        '''
        self.customers = []
        self.books = []
        self.list_invoices = []
        self._count_customer_id = 1 # auto increments customer id
    
    def add_customer(self, name, phone, email):
        '''
        Adds the customer to the list
    
        str :param name: Name of the customer
        str :param phone: Contact information of the customer
        str :param email: Email address of the customer

        Returns the customer information
        '''
        customer_id = self._count_customer_id
        self._count_customer_id += 1
        
        customer = Customer(name, phone, email, customer_id)
        self.customers.append(customer)
        return customer
    
    def find_customer(self, customer_id):
        '''
        Finds a customer
        
        int :param customer_id: ID of the customer

        Returns customer's information if found, otherwise returns nothing
        '''
        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer
        return None
    
    def add_book(self, ISBN, title, price, author):
        '''
        Adds a book to the list
        
        str :param ISBN: ISBN number of the book
        str :param title: Name of the book
        float :param price: Price of the book
        str :param author: Name of the author

        Returns the book information
        '''
        if self.find_book(ISBN):
            raise ValueError('Book already exists')
        book = Book(ISBN, title, price, author)
        self.books.append(book)
        return book
    
    def find_book(self, ISBN):
        '''
        Finds a particular book through its ISBN
        
        str :param ISBN: ISBN number of the book

        Returns the book information if found, otherwise returns nothing
        '''
        for book in self.books:
            if book.ISBN == ISBN:
                return book
        return None

    def place_order(self, customer_id, ISBN, urgent=False):
        '''
        Places an order
        
        int :param customer_id: ID of the customer
        str :param ISBN: ISBN number of the book
        bool :param urgent: Checks if the order is urgent or not

        Returns the invoice
        '''
        if not self.customers:
            raise ValueError('No customers found')
        if not self.books:
            raise ValueError('No books found')
        
        customer = self.find_customer(customer_id)
        if not customer:
            raise ValueError('Customer not found')
        
        book = self.find_book(ISBN)
        if not book:
            raise ValueError('Book not found')
        
        order = Order(customer, book)
        shipping = Shipping(order)
        shipping.calculate_shipping_cost(urgent)

        invoice_number = self.__generate_invoice_number()
        invoice = Invoice(invoice_number, book, shipping)

        self.list_invoices.append(invoice)
        return invoice
    
    def _format_invoice_number(self, number):
        '''
        Formats the invoice number
        
        int :param number: The number of the invoice

        Returns the formatted string
        '''
        return f"INV{number}"

    def __generate_invoice_number(self):
        '''
        generates the invoice number using the format by the method _format_invoice_number
        
        Returns the generated invoice number
        '''
        return self._format_invoice_number(len(self.list_invoices) + 1)

    
    def search_invoice(self, number):
        '''
        Searches for an invoice
        
        str :param number: the invoice number
        
        Returns the invoice if found, otherwise returns None
        '''
        for invoice in self.list_invoices:
            if invoice.number == number:
                return invoice
        return None

    # saving invoices to a file
    def save_data(self, filename='invoices.pkl'):
        with open(filename, 'wb') as file:
            pickle.dump(self.list_invoices, file)

    # loading invoices from file
    def load_data(self, filename='invoices.pkl'):
        try:
            with open(filename, 'rb') as file:
                self.list_invoices = pickle.load(file)
        except FileNotFoundError:
            print('No file found')

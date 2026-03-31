'''
    Program: Book Store Inheritance
    Author: Mishkat Binte Nofal
    Date: December 2025
    Description:
        This program has classes that would be used for Inheritance
'''


class Person:
    ''' 
        The Person class serves as a base class for Customer class
        and have common attributes of name, phone and email
    '''

    def __init__(self, name, phone, email):
        '''
        Stores information about a Person
        
        str :param name: Name of the Person
        str :param phone: Phone Number of the Person
        str :param email: Email address of the Person
        '''
        self.__name = name
        self.__phone = phone
        self.__email = email

    @property
    def name(self):
        '''
            Returns Person's Name
        '''
        return self.__name
    @name.setter
    def name(self, new):
        '''
            Sets a new value to name

            Parameters:
                new (str): New Name
        '''
        self.__name = new

    @property
    def email(self):
        '''
            Returns Person's Email
        '''
        return self.__email
    @email.setter
    def email(self, new):
        '''
            Sets a new value to the email

            Parameters:
                new (str): New Email
        '''

        # validating email address
        if '@' not in new:
            # reference: Stack Overflow. (n.d.). Manually raising (throwing) an exception in Python. [online] Available at: https://stackoverflow.com/questions/2052390/manually-raising-throwing-an-exception-in-python.
            raise ValueError('Invalid email') 
        self.__email = new

    @property
    def phone(self):
        '''
            Returns the contact information of the Person
        '''
        return self.__phone
    @phone.setter
    def phone(self, new):
        '''
            Sets a new value to the contact information

            Parameters:
                new (str): New Phone Number
        '''

        # validating phone number
        if not new.isdigit():
            raise ValueError('Invalid phone number')
        self.__phone = new


class Product:
    '''
    The Product class serves as a base class for Book class
    and have common attributes of ISBN, title, price, author
    '''

    def __init__(self, title, price):
        '''
            Initializing details for a Product
            
            str :param title: product name
            float :param price: price of the product
        '''
        
        self.title = title
        self.__price = price

    @property
    def price(self):
        '''
            Returns the price of the product
        '''
        return self.__price
    @price.setter
    def price(self, new):
        '''
            Adds a new price to the product
        
        float :param new: new price of the product
        '''
        self.__price = new


# reference: Glinteco.com. (2025). Small, Focused Behaviors with Mixins: Writing Cleaner, Smarter Python. [online] Available at: https://glinteco.com/en/post/small-focused-behaviors-with-mixins-writing-cleaner-smarter-python-code/ [Accessed 4 Jan. 2026].
class PrintDetails:
    '''
    This class serves as a base class for Customer class and Book class
    It displays the details of customers and books
    '''
    def details(self):
        '''
            Returns the details of the particular class
        '''
        return str(self)

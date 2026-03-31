'''
    Program: Book Store Testing
    Author: Mishkat Binte Nofal
    Date: December 2025
    Description:
        This program is for testing the book ordering system
'''

from bookstore_core import BookStore
import pickle

def test():
    system = BookStore()

    # load previous invoices if available
    try:
        with open('invoices.pkl', 'rb') as file:
            system.list_invoices = pickle.load(file)
    except FileNotFoundError:
        print('No previous invoices found')

    # keep on looping until the user chooses exit
    while True:
        print('1. Place Order')
        print('2. List All Invoices')
        print('3. Search Invoice by Number')
        print('4. Exit')

        # asking the user to select an option
        choice = input('Input a number: ')

        if choice == '1':
            print('Enter your details')
            name = input('Name: ')
            phone = input('Phone: ')
            email = input('Email: ')

            try:
                customer = system.add_customer(name, phone, email)
                print('Customer details:', customer.details())
            # reference: Coderivers (2025). Python `except as e` - Understanding Exception Handling. [online] Coderivers.org. Available at: https://coderivers.org/blog/python-except-as-e/ [Accessed 25 Dec. 2025].
            except ValueError as e:
                print(f'Error: {e}')
                continue
            
            print('Enter book details')
            ISBN = input('ISBN: ')
            title = input('Title: ')
            price = float(input('Price: '))
            author = input('Author: ')

            # check if book already exists
            book = system.find_book(ISBN)
            if not book:
                try:
                    book = system.add_book(ISBN, title, price, author)
                    print('Book details:', book.details())
                except ValueError as e:
                    print(f'Error: {e}')
                    continue

            urgent = input('Do you want to choose urgent shipping? (yes/no): ').lower()
            # validating urgent should be only yes or no
            while urgent != 'yes' and urgent != 'no':
                print('Invalid entry')
                urgent = input('Do you want to choose urgent shipping? (yes/no): ').lower()

            if urgent == 'yes':
                urgent = True
            elif urgent == 'no':
                urgent = False

            invoice = system.place_order(customer.customer_id, ISBN, urgent)

            print('Order placed successfully')

        elif choice == '2':
            if not system.list_invoices:
                print('No invoices found')
            else:
                for inv in system.list_invoices:
                    print(f'{inv.number}: £{inv.total_cost:.2f}')

        elif choice == '3':
            search = input('Enter invoice number: ')
            result = system.search_invoice(search)

            if result:
                print('Invoice found')
                print(f"Invoice Number: {result.number}")
                print(f"Book: {result.book.title}")
                print(f"Shipping Cost: £{result.shipping_order.cost}")
                print(f"Total Cost: £{result.total_cost}")
            else:
                print("Invoice not found.")

        elif choice == '4':
            # saving to file
            system.save_data()

            print('System Exited')
            break

        else:
            print('Invalid number')

    
if __name__ == "__main__":
    test()


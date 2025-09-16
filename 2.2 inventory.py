
from tabulate import tabulate

#========The beginning of the class==========
class Shoe:
    
    def __init__(self, country, code, product, cost, quantity):
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity
        
        '''
        In this function, you must initialise the following attributes:
            ● country,
            ● code,
            ● product,
            ● cost, and
            ● quantity.
        '''
    def get_cost(self):
        return self.cost
        
        '''
        Added the code to return the cost of the shoe in this method.
        '''

    def get_quantity(self):
        return self.quantity
        '''
        Added the code to return the quantity of the shoes.
        '''

    def __repr__(self):
        return f"{self.country}, {self.code}, {self.product}, {self.cost}, {self.quantity}"

        '''
        Added a code to returns a string representation of a class.
        '''


# =============Shoe list===========
'''
The list will be used to store a list of objects of shoes.
'''
shoe_list = []


# ==========Functions outside the class==============
def sort_shoe_list(list):
    sorted_stock = sorted(list, key=lambda shoe: int(shoe.quantity))
    return sorted_stock


def read_shoes_data():
    shoe_list.clear()
    '''
    This function reads the shoe data from the inventory.txt file and stores it
    in the list, "shoe_list"
    '''

    with open('inventory.txt', 'r') as file:
        next(file, None)
        for line in file:
            stripped_line = line.strip()
            try:
                data = stripped_line.split(',')
                Shoe_from_file = Shoe(data[0], data[1], data[2], data[3], data[4])
                shoe_list.append(Shoe_from_file)

            except IndexError:
                print(f"Skipping malformed line: {stripped_line}")


def capture_shoes():
    shoe_list.clear()
    read_shoes_data()
    '''
    This function allows the user to enter a shoe, and it appends the shoe to the 
    "Shoe_list." Then it also adds the shoe to the bottom of the text file.
    '''
    new_shoe_name = input("Please enter the name of the shoe:")
    new_shoe_price = input("Please enter the price of the shoe:")
    new_shoe_quantity = input("Please enter the quantity of the shoes in stock:")
    new_shoe_code = input("Please enter the product code:")
    new_shoe_country = input("Please enter the country of the shoe:")

    new_shoe = Shoe(new_shoe_country, new_shoe_code, new_shoe_name, new_shoe_price, new_shoe_quantity)

    shoe_list.append(new_shoe)

    with open('inventory.txt', 'w') as file:
        for line in shoe_list:
            file.write(str(line) + '\n')

    print(f"Succesfully added a new shoe: {new_shoe_name}")
    return new_shoe


def view_all():
    shoe_list.clear()
    read_shoes_data()
    '''
    This function iterates through the shoe list, and organizes the details of each
    shoe object into a table for the user to view in console.
    '''
    shoe_description_tabulated = []
    shoe_description = ''
    shoe_details = []
    headings_for_shoe_data = ['Country', 'Code', 'Product', 'Price', 'Quantity']

    for i in range(len(shoe_list)):
        shoe_description = shoe_list[i].__str__()
        shoe_details.append(shoe_description.split(','))

    shoe_description_tabulated = tabulate(shoe_details, headers=headings_for_shoe_data)
    print(shoe_description_tabulated)


def place_order(item):
    quantity_of_shoe = 0
    for i in range(len(shoe_list)):
        if item == shoe_list[i].product:
            quantity_of_shoe = shoe_list[i].quantity
        else:
            pass
    '''
    This function is intended to be called by the re_stock function.
    This function checks if the user would like to restock;
    - If yes, they are asked to input the amount of the shoe.
    - If no, it simply returns zero.
    '''
    user_response = input(f"{item} is getting low. ({quantity_of_shoe}) Would you like to restock?")
    if user_response[0].upper() == 'Y':
        quantity = int(input(f"How many {item} shoes would you like to order?"))
        return quantity
    else:
        return 0
    
def check_re_stock_quantity(item):
    quantity = int(input(f"How many {item} shoes would you like to order?"))
    return quantity

def re_stock():
    shoe_list.clear()
    with open('inventory.txt', 'r') as file:
        header = file.readline()

    read_shoes_data()
    sorted_stock = sort_shoe_list(shoe_list)
    shoe_order = str(sorted_stock[0].product)
    num_shoes = 0

    if (num_shoes := place_order(shoe_order)) > 0:
        print(f'you ordered {num_shoes} shoes.')
    else:
        print('you did not order any shoes.')


    new_shoe_quantity = int(sorted_stock[0].quantity) + num_shoes
    sorted_stock[0].quantity = str(new_shoe_quantity)

    if num_shoes > 0:
        print(f'When the new shoes arrive, you will have a quantity of: {sorted_stock[0].quantity}')
    else: 
        pass

    with open('inventory.txt', 'w') as file:
        file.write(header)

        for line in sorted_stock:
            file.write(str(line) + '\n')

    '''
    This function will find the shoe object with the lowest quantity,
    which is the shoes that need to be re-stocked. Ask the user if they
    want to add this quantity of shoes and then update it.
    This quantity should be updated on the file for this shoe.
    '''






def search_shoe():
    shoe_list.clear()
    read_shoes_data()
    shoes_to_search = sort_shoe_list(shoe_list)

    found = False
    while not found:
        print('Here is a list of product codes to search from:' + '\n')
        for i in range(len(shoes_to_search)):
            print(shoes_to_search[i].code)

        user_selected = str(input('Which shoe code would you like to use?'))

        for i in range(len(shoes_to_search)):
            if user_selected.strip() == str((shoes_to_search[i].code).strip()):
                found = True
                break
            else:
                found = False  

        if found is False:
            print(f"I'm sorry, {user_selected} was not found in the directory.")
            print("Please check your spelling and try again" + '\n')
        else:
            break

    print(f"The shoe code {user_selected} refers to shoe: {shoes_to_search[i].product}")

    '''
     This function will search for a shoe from the list
     using the shoe code and return this object so that it will be printed.
    '''

def value_per_item():
    shoe_list.clear()
    item_value = 0
    item_quantity = 0
    item_cost = 0

    values_list = []

    read_shoes_data()
    shoes = sort_shoe_list(shoe_list)
    
    for i in range(len(shoes)):
        item_cost = shoes[i].cost
        item_quantity = shoes[i].quantity
        item_value = int(item_cost) * int(item_quantity)
        to_append = (f"{shoes[i].product, item_value}")
        values_list.append(to_append)

    for i in range(len(values_list)):
        print(values_list[i])
    pass
    '''
    This function will calculate the total value for each item.
    Please keep the formula for value in mind: value = cost * quantity.
    Print this information on the console for all the shoes.
    '''


def highest_qty():
    shoe_list.clear()
    '''
    Determines the product with the highest quantity and
    print this shoe as being for sale.
    '''
    read_shoes_data()
    shoe_with_highest_qty = ()
    highest_list = sort_shoe_list(shoe_list)

    shoe_with_highest_qty = highest_list[len(highest_list) - 1]
    print(f'{shoe_with_highest_qty.product} is on sale!')


#==========Main Menu=============
'''
Create a menu that executes each function above.
This menu should be inside the while loop. Be creative!
'''

#==============================================

def Main_Menu():

    return_to_menu = True
    options_header = [
        '', 'Option', 'Description'
    ]
    options = [
        ['1', 'New Shoe', 'Add a new shoe to the system'],
        ['2', 'View Shoes', 'View a list of all the shoes'],
        ['3', 'Check Stock', 'Restock the lowest item in the stock list'],
        ['4', 'Find a shoe', 'Find a shoe using the product code'],
        ['5', 'Value Per Item', "View a list of each shoe and it's value"],
        ['ESC', 'Exit program', "This option simply exits."],
    ]

    Menu = tabulate(options, headers=options_header)
    while return_to_menu:
        shoe_list.clear()
        read_shoes_data()

        print(Menu)
        user_selected = input(
            "Above is a menu of options; "
            "please type the number for the option that you'd like to select. "
            "(Please note that if you type anything else- nothing will happen.")

        match user_selected:

            case '1':
            
                capture_shoes()
            
            case '2':

                view_all()

            case '3':

                re_stock()
                print('----------Restock Done---------------')

            case '4':

                search_shoe()

            case '5':

                value_per_item()

            case 'ESC':
                return_to_menu = False
                pass

            case _:
                pass
    
    else:
        pass
    
Main_Menu()

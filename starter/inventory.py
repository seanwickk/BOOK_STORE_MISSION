"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""
import json




class Book_item:
    """ Represent a book in the bookstore inventory """
    def __init__(self,item,quantity,category):

        self.item = item  
        self.quantity = quantity
        self.category = category # Each required field list on Bookstore/.txt_FILE



    def is_low_stock(self):
        """ Evaluating Notable Low Book Stock"""
        if self.quantity <= 5:
            return True
        return False





def read_batch_file(filepath):
    '''Creating list for txt.file'''
    with open(filepath) as f:
        books = [line for line in f.read().splitlines()] 
    return books
print(read_batch_file("bookstore_transactions.txt"))





def validate_line(line):
    """ Validating list for edge case errors to allow proper management of items"""

    parts = line.strip().split(",")

    if not parts or not parts[0]:
        return False, "Empty space"
    commands = parts[0]
######ADD######
    if commands == "ADD":
        if len(parts) != 4:
            return False, "False field amount"
        try: 
            amount = int(parts[2])
            
        except ValueError:
            return False, "String formatting is invalid retry"
            
            
        if amount <= 0 or amount >= 100:
            return  False, "value Error amount can not be negative"
        return True, parts
#####REMOVE#####
    if commands == "REMOVE":
        if len(parts) != 3:
            return False, "False field amount"
        try: 
            amount = int(parts[2])
            
        except ValueError:
            return False, "String formatting is invalid retry"
            
            
        if amount <= 0 or amount >= 100:
            return  False, "value Error amount can not be negative"
        return True, parts


#####SEARCH#####
    if commands == "SEARCH":
        if len(parts) != 2:
            return False, "False field amount"
        return True, parts
        
    return False, "invalid command"


print(validate_line("SEARCH,FOOD"))
print(validate_line("SEARCH,FIVE,5"))
print(validate_line("ADD,Dracula,14,Gothic"))
print(validate_line("REMOVE,Wuthering_Heights,200"))
print(validate_line("REMOVE,Great_Expectations,9"))




def process_transactions(lines):
    """Process validated transaction lines to 
    update the inventory list and skip invalid entries."""
    items = []
    for line in lines:
        valid, results = validate_line(line)
        if not valid:
            print (f' skipping {line.strip()}, {results}')
            continue

        command = results[0]
        title = results[1]
        book = find_item(items, title)

        if command == "ADD":
            item = results[1]
            quantity = int(results[2])
            category = results[3]
            if book is None:
                items.append(Book_item(item,quantity,category))

            else:
                book.quantity += quantity

        elif command == "REMOVE":
            item = results[1]
            quantity = int(results[2])
            if book is None:
                print("Currently not in ownership of product")
            else:
                if quantity > book.quantity:
                    print("Value higher than item in stock")
                else:
                    book.quantity -= quantity

        elif command == "SEARCH":
            title = results[1]
            if book is None:
                print (f'{title} is not located in data base')
            else:
                print(f'The books quanity is {book.quantity} located in {book.category} section')

    return items


        
            
    




def find_item(items, name):
    """ Searching through items to find a current item based off name and returns book"""
    for book in items:
        if book.item.lower() == name.lower(): 
            return book
    return None
    


def export_to_json(items, filepath="inventory.json"):
    """ Convert the list of book objects into dictionaries and 
    save them to a JSON file."""
    items_list = []

    for book in items:
        book_dict = {
            "item" : book.item,
            "quantity": book.quantity, 
            "category": book.category
            }
        items_list.append(book_dict)

    with open(filepath, "w") as f:
        json.dump(items_list, f, indent= 4)

def print_summary(items):
    """Display the final bookstore inventory and flag any books that are low on stock."""
    print("\n--- BOOKSTORE INVENTORY SUMMARY ---")

    if not items:
        print("Inventory is currently empty.")
        return

    for book in items:
        if book.is_low_stock():
            print(f"{book.item} ({book.category}): {book.quantity} in stock [LOW STOCK!]")
        else:
            print(f"{book.item} ({book.category}): {book.quantity} in stock")


lines = read_batch_file("bookstore_transactions.txt")
items = process_transactions(lines)
items = sorted(items, key=lambda book: book.category)
print_summary(items)
export_to_json(items)

"""
Command-line inventory tracker -- you choose the scenario.

See ../PROJECT_OVERVIEW.md to pick your stakeholder and data file. Design your own
class for one inventory item, based on what *your* stakeholder needs.
There's no single right set of attributes, and that's on purpose.

Run it from your repo's top folder (not from inside this folder):
    python3 starter/inventory.py
Before your final push you'll rename this folder to analysis/.
"""





class Book_Smart:
    """
    TODO: rename this class to something that fits your scenario, and
    write a real docstring. What does one of these represent? At minimum
    you'll need a name and a quantity. Add what your stakeholder asked
    for, not more and not less.
    """

    def __init__(self,commands,item,quantity,category):
        self.commands = commands
        self.item = item  
        self.quantity = quantity
        self.category = category # Each required field list on Bookstore/.txt_FILE



    def is_low_stock(self):
        if self.quantity <= 5:
            return True
        return False
        """ Evaluating Notable Low Book Stock"""




book_watch = Book_Smart("ADD", "RISE and fallen", 5, "Classic")

print( "Is this book low on stock?", (book_watch.is_low_stock()), "!")

def read_batch_file(filepath):
    '''Creating list for txt.file'''
    with open(filepath) as f:
        books = [line for line in f.read().splitlines()] 
    return books
print(read_batch_file("bookstore_transactions.txt"))





def validate_line(line):
    """ Validating list for edge cases errors"""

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
            
            
        if amount >=100:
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
            
            
        if amount >=100:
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
    """TODO: write your own docstring."""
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
            title = results[1]
            amount = int(results[2])
            category = results[3]
            if book is None:
                items.append(Book_Smart(title,amount,category))

            else:
                book.quantity += amount

        elif command == "REMOVE":
            title = results[1]
            amount = int(results[2])
            if book is None:
                print("Currently not in ownership of product")
            else:
                if amount > book.quantity:
                    print("Value higher than item in stock")
                else:
                    book.quantity -= amount

        elif command == "SEARCH":
            title = results[1]
            if book is None:
                print (f'{title} is not located in data base')
            else:
                print(f'The books quanity is {book.quantity} located in {book.category} section')

    return items


        
            
    

    # TODO: implement. Loop over the lines, apply each valid one to your
    # collection of items, and print a specific message for each line
    # you skip. Return the collection at the end. The full inventory
    # printout is print_summary's job, not this function's.
    


def find_item(items, name):
    """ Searching through items to find a current item based off name"""
    for book in items:
        if book.item.lower() == name.lower(): 
            return book
    return None
    

'''
def export_to_json(items, filepath="inventory.json"):
    """TODO: write your own docstring. json.dump can't write your objects
    directly, so turn each one into a dict first."""
    # TODO: implement
    pass


def print_summary(items):
    """TODO: write your own docstring."""
    # TODO: implement. This one only prints, so it doesn't need to return
    # anything.
    pass


# TODO: point this at the data file for the scenario you chose.
lines = read_batch_file("starter/bookstore_transactions.txt")
items = process_transactions(lines)
print_summary(items)
export_to_json(items)
'''
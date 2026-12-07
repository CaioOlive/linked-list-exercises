class LinkedListItem:
    def __init__(self, order_of_priority, ticket_number):
        self.order_of_priority = order_of_priority
        self.ticket_number = ticket_number
        self.next_item = None

    def print_item(self):
        if self.next_item is not None:
            print(f"{self.order_of_priority}{self.ticket_number} ->", end=" ")
        else:
            print(f"{self.order_of_priority}{self.ticket_number}")

    def print_call(self):
        print(f"{self.order_of_priority}{self.ticket_number}")

class LinkedList:
    def __init__(self, priority_index, no_priority_index):
        self.head = None
        self.priority_index = PRIORITY_INDEX_START_NUMBER
        self.no_priority_index = NO_PRIORITY_INDEX_START_NUMBER

    def add(self):

        order_of_priority = ""
        while order_of_priority != "P" and order_of_priority != "NP":
            order_of_priority = input("Insert P for Priority, NP for Non-Priority: ").upper()

        if order_of_priority == "P":
            item = LinkedListItem("P", self.priority_index)
            self.priority_index += 1
        else:
            item = LinkedListItem("NP", self.no_priority_index)
            self.no_priority_index += 1

        if  self.head is None:
            self.head = item
        else:
            if item.order_of_priority == "P":
                if self.head.order_of_priority == "NP":
                    item.next_item = self.head
                    self.head = item
                else:
                    start = self.head
                    while start.next_item is not None and start.next_item.order_of_priority == "P":
                        start = start.next_item
                    item.next_item = start.next_item
                    start.next_item = item

            else:
                start = self.head
                while start.next_item is not None:
                    start = start.next_item
                start.next_item = item

    def call_patient(self):
        if self.head is not None:
            print("Ticket number called: ", end="")
            self.head.print_call()
            self.head = self.head.next_item

        else:
            print("Empty queue")

    def print_queue(self):
        index = self.head
        print()
        if index is None:
            print("Empty queue")
        else:
            while index is not None:
                index.print_item()
                index = index.next_item
        print()

PRIORITY_INDEX_START_NUMBER = 201
NO_PRIORITY_INDEX_START_NUMBER = 1
queue = LinkedList(PRIORITY_INDEX_START_NUMBER, NO_PRIORITY_INDEX_START_NUMBER)

def menu():
    print("1 - Add patient to queue")
    print("2 - Show patient queue")
    print("3 - Call patient")
    print("4 - Exit")
    choice = ""
    while choice != "1" and choice != "2" and choice != "3" and choice != "4":
        choice = input("Choose your option: ")
    if choice == "1":
        queue.add()
    elif choice == "2":
        queue.print_queue()
    elif choice == "3":
        queue.call_patient()
    else:
        return 1

repeat = None
while repeat is None:
    repeat = menu()

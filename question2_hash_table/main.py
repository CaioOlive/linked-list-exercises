class LinkedListItem:
    def __init__(self, abbreviation, state_name):
        self.abbreviation = abbreviation
        self.state_name = state_name
        self.next_item = None

    def print_item(self):
        if self.next_item is not None:
            print(f"{self.abbreviation} ->", end=" ")
        else:
            print(f"{self.abbreviation} -> None")

class LinkedList:
    def __init__(self):
        self.head = None

    def add(self, item):
        if self.head is None:
            self.head = item
        else:
            item.next_item = self.head
            self.head = item

    def print_list(self):
        index = self.head
        while index is not None:
            index.print_item()
            index = index.next_item

def hash_function (k):
    if k == "DF":
        return 7
    else:
        k = list(k)
        return (ord(k[0]) + ord(k[1])) % 10

def print_table():
    for i in range(10):
        print(f"{i}: ", end="")
        if hash_table[i] is None:
            print(None)
        else:
            hash_table[i].print_list()

def insert(node):
    position = hash_function(node.abbreviation)
    if hash_table[position] is None:
        hash_table[position] = LinkedList()
    hash_table[position].add(node)

hash_table = [None] * 10

insert(LinkedListItem("AC", "Acre"))
insert(LinkedListItem("AL", "Alagoas"))
insert(LinkedListItem("AP", "Amapá"))
insert(LinkedListItem("AM", "Amazonas"))
insert(LinkedListItem("BA", "Bahia"))
insert(LinkedListItem("CO", "Caio Oliveira"))
insert(LinkedListItem("CE", "Ceará"))
insert(LinkedListItem("DF", "Distrito Federal"))
insert(LinkedListItem("ES", "Espírito Santo"))
insert(LinkedListItem("GO", "Goiás"))
insert(LinkedListItem("MA", "Maranhão"))
insert(LinkedListItem("MT", "Mato Grosso"))
insert(LinkedListItem("MS", "Mato Grosso do Sul"))
insert(LinkedListItem("MG", "Minas Gerais"))
insert(LinkedListItem("PA", "Pará"))
insert(LinkedListItem("PB", "Paraíba"))
insert(LinkedListItem("PR", "Paraná"))
insert(LinkedListItem("PE", "Pernambuco"))
insert(LinkedListItem("PI", "Piauí"))
insert(LinkedListItem("RJ", "Rio de Janeiro"))
insert(LinkedListItem("RN", "Rio Grande do Norte"))
insert(LinkedListItem("RS", "Rio Grande do Sul"))
insert(LinkedListItem("RO", "Rondônia"))
insert(LinkedListItem("RR", "Roraima"))
insert(LinkedListItem("SC", "Santa Catarina"))
insert(LinkedListItem("SP", "São Paulo"))
insert(LinkedListItem("SE", "Sergipe"))
insert(LinkedListItem("TO", "Tocantins"))

print_table()

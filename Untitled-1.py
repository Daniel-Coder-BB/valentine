class Node:
    def __init__(self,value:int, next):
        self.value = value
        self.next = next

    def __str__(self):
        f"{self.value}"

    

class Linked_List:
    def __init__(self):
        self.head = None

    def voeg_toe_aan_begin(self,waarde: int):
        nieuwe_node = Node(waarde,self.head)
        self.head = nieuwe_node

    def toon_lijst(self):
        huidige : self.head
        onderdelen = []
        while huidige:
            onderdelen.append(str(huidige.value))
            huidige = huidige.next

        for node in onderdelen:
            print(f" -> {node}",end=" ")

        print("-> None")    




mijn_lijst = Linked_List()
mijn_lijst.voeg_toe_aan_begin(30)
mijn_lijst.voeg_toe_aan_begin(20)
mijn_lijst.voeg_toe_aan_begin(10)
mijn_lijst.toon_lijst



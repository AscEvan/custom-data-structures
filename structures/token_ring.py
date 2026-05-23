# 23-05-2026
# 3.12.3


# token ring : each node / computer had a data and token status for them ;
# if true then send data else doesnt have data
class Computer:
    def __init__(self, id, hold_status):
        self.id = id
        self.hold_status = hold_status 
        self.next = None

class TokenRing:
    def __init__(self):
        self.head = None
        self.tail = None
        
    def add_computer(self, id, hold_status):
        new_node = Computer(id, hold_status)
        if not self.head:
            self.head = new_node
            self.tail = new_node
            new_node.next = self.head # merujuk diri sendiri
        else:
            self.tail.next = new_node
            self.tail = new_node
            self.tail.next = self.head
    
    def simulation(self, round=3):
        current = self.head
        for i in range(round * 4):
            print(f'Token is now on: computer {current.id}')
            if current.hold_status:
                print(f'computer : {current.id} sending a data..')
                current.hold_status = False
            else: print(f'computer {current.id} doesnt had a data')
            time.sleep(1.2)
            current = current.next 
            print('-'*30)
            
def TokenRingMain():
    node = TokenRing()
    node.add_computer(1, False)
    node.add_computer(2, True)
    node.add_computer(3, False)
    node.add_computer(4, True)
    
    node.simulation()

if __name__ == '__main__':
    TokenRingMain()
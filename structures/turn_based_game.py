# 23-05-2026
# 3.12.3

# turn based game ( circular linked list ) : interactive game 
# where each player take turn to attack other player until one player left standing 
class TurnBasedPlayer:
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack
        self.next = None
    
class TurnBasedGame:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def add_player(self, name):
        health = random.randint(80, 150)
        attack = random.randint(100, 200)
        new_player = TurnBasedPlayer(name, health, attack)
        if not self.head:
            self.head = new_player
            self.tail = new_player
            new_player.next = self.head
        else:
            self.tail.next = new_player
            self.tail = new_player
            self.tail.next = self.head
    
    def display_players(self):
        current = self.head
        if not current: print('No player!'); return
        else:
            i = 1
            while True:
                print(f'Player {i} : {current.name} | Health : {current.health} | Attack : {current.attack}')
                current = current.next; i+=1
                if current == self.head: break
    
    def simulate_game(self, rounds=5):
        self.display_players(); print('')
        if not self.head : return
        current = self.head
        
        for i in range(rounds):
            if current == current.next:print(f'{current.name} is the last player standing!'); break
            
            target = current.next
            print(f'{current.name} attacks {target.name} for {current.attack} damage!')
            target.health -= current.attack
            if target.health <= 0:
                print(f'{target.name} has been defeated!')
                if target == self.head:
                    self.head = target.next
                if target == self.tail:
                    self.tail = current
                current.next = target.next
            if current == current.next:print(f'{current.name} is the last player standing!'); break
            else: current = current.next
            time.sleep(1.5)
            print('-'*30)
        self.display_players()

def TurnBasedGameMain():
    game = TurnBasedGame()
    game.add_player('Alice')
    game.add_player('Bob')
    game.add_player('Charlie')
    
    game.simulate_game()

if __name__ == '__main__':
    TurnBasedGameMain()
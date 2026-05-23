import json, random, time
import hashlib as hl


# blockchain
class Block:
    def __init__(self, index, data, prev_hash):
        self.index = index
        self.data = data
        self.prev_hash = prev_hash
        self.hash = self.calculate_hash()
        
    def calculate_hash(self):
        block = {
            'Index' : self.index,
            'Data' : self.data,
            'prev_hash' : self.prev_hash
        }
        block = json.dumps(block, sort_keys=True)
        return hl.sha256(block.encode()).hexdigest()
    
    def __str__(self):
        return f'Index : {self.index}. | Data : {self.data} | prev_hash : {self.prev_hash} | hash : {self.calculate_hash()}'

class Blockchain:
    def __init__(self):
        self.chain = [self.genesis_block()]
        
    def genesis_block(self):
        return Block(0, 'Genesis', "0")
    
    def latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        latest = self.latest_block()
        new_block = Block(latest.index +1, data, latest.hash )
        self.chain.append(new_block)
        
    def peek(self):
        for block in self.chain:
            print(block)

def blockchain_main():
    nb = Blockchain()
    data = {
        'sender' : 'alice',
        'receiver' : 'bob',
        'amount' : 122
    }
    nb.add_block(data)
    
    def randomize_tx(chain):
        name = ['john', 'alice', 'bob', 'musk', 'stefanie','walles', 'big guy', 'alora']

        for i in range(5):
            sender = random.choice(name)
            receiver = random.choice(name)
            if sender == receiver:i-=1
            
            data = {
                'sender' : sender,
                'receiver' : receiver,
                'amount' : random.randint(1,999)
            }
            
            chain.add_block(data)
            
    randomize_tx(nb)
    
    nb.peek()
    print('\n')
    
    target_block_index = random.randint(1, len(nb.chain)-1)
    target_block = nb.chain[target_block_index]
    print(target_block)
    print(target_block.data['sender'])



# playlist 
class Song:
    def __init__(self, title, artist, next_song=None):
        self.title = title
        self.artist = artist
        self.next_song = next_song

class Playlist:
    def __init__(self, name, next_song=None):
        self.name = name
        self.next_song = next_song

    def __str__(self):
        current = self.next_song
        next = current.next_song
        return (f'Playlist : {self.name}\
            \n\tCurrent play \t: {current.title} - {current.artist}\
            \n\tNext \t\t: {next.title} - {next.artist}')

    def add_song(self, song):
        if self.next_song is None:
            self.next_song = song
        else:
            current = self.next_song
            while current.next_song is not None:
                current = current.next_song
            current.next_song = song

def playlist_main():
    # song and artist
    songs = {
        'kita' : 'dewa 19',
        'sephia' : 'sheila on 7',
        'hujan' : 'padi',
        'takkan pernah ada' : 'gigi',
        'dewi' : 'dewa 19',
        'pupus' : 'dewa 19',
        'cinta' : 'sheila on 7',
        'anak jalanan' : 'padi',
        
    }
    
    goat = Playlist('2011 i thin')
    # randomize songs
    for title, artist in random.sample(list(songs.items()), k=5):
        song = Song(title, artist)
        goat.add_song(song)
        
    print(goat)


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


# undo-redo text editor : circular linked list with pointer to current state of text
class ActionNode:
    def __init__(self, state_text):
        self.state_text = state_text
        self.next = None
        self.prev = None
        
class ActionChain:
    def __init__(self):
        self.current = None
        
    def write(self, state_text):
        new_action = ActionNode(state_text)
        if self.current is None:
            self.current = new_action
        else:
            self.current.next = new_action
            new_action.prev = self.current
            self.current = new_action
        print(f'Action performed: {state_text}')
    
    def undo(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
            print(f'Undo action: {self.current.state_text}')
        else:
            print('No more actions to undo!')
    
    def redo(self):
        if self.current and self.current.next:
            self.current = self.current.next
            print(f'Redo action: {self.current.state_text}')
        else:
            print('No more actions to redo!')

def ActionChainMain():
    editor = ActionChain()
    editor.write('Type "Hello"')
    editor.write('Type joko')
    editor.write('Delete "o"')
    editor.undo()
    editor.undo()
    editor.redo()
    editor.redo()





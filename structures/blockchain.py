# 23-05-2026
# 3.12.3

import json, random, time
import hashlib as hl


# blockchain
class Block:
    def __init__(self, index, data, timestamp, prev_hash):
        self.index = index
        self.data = data
        self.prev_hash = prev_hash
        self.timestamp = timestamp
        self.hash = self.calculate_hash()
        
    def calculate_hash(self):
        block = {
            'Index' : self.index,
            'Data' : self.data,
            'Timestamp' : self.timestamp,
            'prev_hash' : self.prev_hash
        }
        block = json.dumps(block, sort_keys=True)
        return hl.sha256(block.encode()).hexdigest()
    
    def __str__(self):
        return (f'Index : {self.index}. | Data : {self.data}\
                | Timestamp : {self.timestamp} | prev_hash : {self.prev_hash}\
                | hash : {self.calculate_hash()}')

class Blockchain:
    def __init__(self):
        self.chain = [self.genesis_block()]
        
    def genesis_block(self):
        return Block(0, 'Genesis', time.time(), "0")
    
    def latest_block(self):
        return self.chain[-1]

    def add_block(self, data):
        latest = self.latest_block()
        new_block = Block(latest.index +1, data, time.time(), latest.hash )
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
    
    # randomize transactions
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
    
    # randomly select a block and print its data
    target_block_index = random.randint(1, len(nb.chain)-1)
    target_block = nb.chain[target_block_index]
    print(target_block)
    # access the sender of the transaction in the target block
    print(target_block.data['sender'])
    

if __name__ == '__main__':
    blockchain_main()
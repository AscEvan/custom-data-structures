# 23-05-2026
# 3.12.3

# main.py
import time
import random

# Import class langsung dari package yang kita buat
from structures.blockchain import Blockchain
from structures.playlist import Playlist, Song
from structures.token_ring import TokenRing
from structures.turn_based_game import TurnBasedGame
from structures.action_chain import ActionChain

def run_blockchain_demo():
    print("\n=== 1. DEMO BLOCKCHAIN ===")
    nb = Blockchain()
    nb.add_block({'sender': 'alice', 'receiver': 'bob', 'amount': 122})
    nb.peek()

def run_action_chain_demo():
    print("\n=== 2. DEMO UNDO-REDO TEXT EDITOR ===")
    editor = ActionChain()
    editor.write('Type "Hello"')
    editor.write('Type Joko')
    editor.undo()
    editor.redo()

if __name__ == "__main__":
    # run each demo function
    run_blockchain_demo()
    
    

# 23-05-2026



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

if __name__ == '__main__':
    ActionChainMain()
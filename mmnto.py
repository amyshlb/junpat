class Editor:
    def __init__(self):
        self.text = ""

    def save(self):
        return self.text  

    def restore(self, state):
        self.text = state  

editor = Editor()
editor.text = "Hello"
backup = editor.save()   

editor.text = "Hi"    
print("Қазір:", editor.text)

editor.restore(backup)   
print("Қайта:", editor.text)

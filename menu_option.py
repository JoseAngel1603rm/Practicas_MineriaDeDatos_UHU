

class menu_option:


    def __init__(self, title, action=None):
        self.title = title
        self.highlighted_title = "->"+title
        self.current_title = self.title
        self.action = action
    
    def highlight(self):
        self.current_title = self.highlighted_title

    def unHighlight(self):
        self.current_title = self.title

    def execute(self):
        if self.action is not None: self.action()
        


class menu_option:


    def __init__(self, title):
        self.title = title
        self.highlighted_title = "->"+title
        self.current_title = self.title

    
    def highlight(self):
        self.current_title = self.highlighted_title

    def unHighlight(self):
        self.current_title = self.title
import curses


class menu:

    def __init__(self, title, options):
        self.title = title
        self.options = options
        self.highlighted_option = 0 #First option, options[0]
        self.options[self.highlighted_option].highlight()
        self.numOptions = len(options)


    def nextOption(self):
        self.options[self.highlighted_option].unHighlight()  
        if(self.highlighted_option + 1 >= self.numOptions): self.highlighted_option = 0
        else: self.highlighted_option += 1
        self.options[self.highlighted_option].highlight()

    def prevOption(self):
        self.options[self.highlighted_option].unHighlight()
        if(self.highlighted_option - 1 < 0): self.highlighted_option = self.numOptions - 1
        else: self.highlighted_option -= 1
        self.options[self.highlighted_option].highlight() 

    #El argumento stdscr es necesario para emplear la librería curses.
    #Esta usa su propia interfaz de estilo terminal.
    #stdscr representa la propia pantalla de curses.
    def printMenu(self, stdscr):
        stdscr.clear()
        y = 0
        for line in self.title.split("\n"): #Se deben dividir las lineas aquí porque curses no interpreta \n por sí mismo.
            stdscr.addstr(y, 0, line)
            y += 1
        for option in self.options:
            stdscr.addstr(y, 0, option.current_title)
            y += 1
        stdscr.refresh() #Refresh hace que los cambios realizados en la pantalla de curses sean visibles. Actualiza el estado de la pantalla.

    def _loop(self, stdscr):
        curses.curs_set(0)  
        while True:
            self.printMenu(stdscr)
            key = stdscr.getch() #Se queda esperando a que se pulse una tecla.

            if key in (curses.KEY_BACKSPACE, 127, 8): #Se especifica los valores posibles de la tecla por si se ejecuta desde otras terminales. 
                return None
            elif key == curses.KEY_UP:
                self.prevOption()
                self.cursesCooldown(50)
            elif key == curses.KEY_DOWN:
                self.nextOption()
                self.cursesCooldown(50)
            elif key in (curses.KEY_ENTER, 10, 13):
                return self.highlighted_option  

    def runMenu(self):
        option = curses.wrapper(self._loop) #Inicializa curses y lo utiliza mientras se esté ejecutando la función especificada.
        self.options[self.highlighted_option].execute()  

    def cursesCooldown(self, time):
        curses.napms(time)  
        curses.flushinp()

    #def selectHighlightedOption(self):

    
    

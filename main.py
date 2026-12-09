import menu_class
import menu_option
import Practica2.main_p2 as p2
import Practica3.main_p3 as p3

options = [menu_option.menu_option("Práctica 2", p2.run), menu_option.menu_option("Práctica 3", p3.run), menu_option.menu_option("Práctica 4")]

title = "============================================================================\n" \
        "Bienvenid@ a las prácticas de la asignatura de Minería de Datos (2024, UHU).\n" \
        "============================================================================"

main_menu = menu_class.menu(title, options)

main_menu.runMenu()
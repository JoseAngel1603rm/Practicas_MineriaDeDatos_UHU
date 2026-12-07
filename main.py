import menu_class
import menu_option


options = [menu_option.menu_option("Práctica 2"), menu_option.menu_option("Práctica 3"), menu_option.menu_option("Práctica 4")]

title = "============================================================================\n" \
        "Bienvenid@ a las prácticas de la asignatura de Minería de Datos (2024, UHU).\n" \
        "============================================================================"

main_menu = menu_class.menu(title, options)

main_menu.runMenu()


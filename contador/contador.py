# Este archivo es: contador/contador.py

import reflex as rx
from rxconfig import config

# --- 1. Código del Backend --- 
# Esta es la clase State que maneja la lógica y las variables
class State(rx.State):
    """El estado de la aplicación."""
    count: int = 0  # Estado (variable)

    # Controlador de eventos
    def increment(self):
        self.count += 1 

    # Controlador de eventos 
    def decrement(self):
        self.count -= 1 


# --- 2. Código del Frontend ---
# Esta es la función 'index' que define la interfaz de usuario (UI)
def index() -> rx.Component:
    """La página principal (index) de la aplicación."""
    
    # Usamos la versión final (centrada) del ejemplo 
    return rx.container(
        # Botón para cambiar modo claro/oscuro 
        rx.color_mode.button(position="top-right"),
        
        rx.center(
            rx.hstack(
                # Botón de restar 
                rx.button(
                    "Decrement",  
                    color_scheme="ruby",  
                    on_click=State.decrement,  
                ),
                
                # Encabezado que muestra el contador
                rx.heading(State.count, font_size="2em"),
                
                # Botón de sumar
                rx.button(
                    "Increment",
                    color_scheme="grass", 
                    on_click=State.increment, 
                ),
                spacing="4",
            ),
            height="100vh"  
        )
    )


# --- 3. Código de la Página ---
# Esto inicializa la aplicación y añade la página
app = rx.App() 
app.add_page(index) 
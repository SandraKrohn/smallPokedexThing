import tkinter as tk
import ttkbootstrap as ttk
from requests import get
import random

# API calls / function
def search_pokemon():
    pokemon_name = enter_text.get().strip().lower()
    if not pokemon_name:
        output_label.config(text='Not a Pokemon. Maybe a typo?')
        return
    
    try:
        # all data
        pokemon_data = get(f'https://pokeapi.co/api/v2/pokemon/{pokemon_name}').json()

        # name and types
        name = pokemon_data['name'].capitalize()
        types = [t['type']['name'].capitalize() for t in pokemon_data['types']]
        type_text = ', '.join(types)

        # actual mon entry
        pokedex_entries = get(f'https://pokeapi.co/api/v2/pokemon-species/{pokemon_name}').json()
        pokedex_entry = [
            entry for entry in pokedex_entries['flavor_text_entries']
            if entry['language']['name'] == 'en'][0]['flavor_text'].replace('\n', ' ')
        
        # fetched output
        output_label.config(text=f'{pokemon_name.capitalize()}:\n\nType(s): {type_text}\n\n{pokedex_entry}', font='Courier 13')
    
    except Exception as e:
        output_label.config(text=f'Pokemon "{pokemon_name}" not found. Did you make that up?', font='Courier 13')

def random_pokemon():
    pick_random_pokemon = random.randint(1, 1025)

    # all data
    pokemon_data = get(f'https://pokeapi.co/api/v2/pokemon/{pick_random_pokemon}').json()

    # name and types
    name = pokemon_data['name'].capitalize()
    types = [t['type']['name'].capitalize() for t in pokemon_data['types']]
    type_text = ', '.join(types)

    # actual mon entry
    pokedex_entries = get(f'https://pokeapi.co/api/v2/pokemon-species/{pick_random_pokemon}').json()
    pokedex_entry = [
        entry for entry in pokedex_entries['flavor_text_entries']
        if entry['language']['name'] == 'en'][0]['flavor_text'].replace('\n', ' ')
        
    # fetched output
    output_label.config(text=f'{name}:\n\nType(s): {type_text}\n\n{pokedex_entry}', font='Courier 13')

# GUI setup
window = ttk.Window(themename='solar')
window.title('Pokedex on a budget')
window.geometry('500x500')

title_label = ttk.Label(master=window, text='Pokedex', font='Courier 16 bold')
title_label.pack(pady=10)

input_frame = ttk.Frame(master=window)
input_frame.pack(pady=10)

enter_text = tk.StringVar()
entry = ttk.Entry(master=input_frame, textvariable=enter_text)
entry.focus_set()
entry.delete(0, 'end')
entry.pack(side='left', padx=10)
entry.bind('<Return>', lambda event: search_pokemon())

button_search_pokemon = ttk.Button(master=input_frame, text='Search Pokemon...', command=search_pokemon)
button_search_pokemon.pack(side='left')

button_random = ttk.Button(master=window, text='Surprise me!', command=random_pokemon)
button_random.pack(pady=10)

output_label = ttk.Label(master=window, text='', wraplength=450, justify='left', font='Courier 13')
output_label.pack(pady=20)

window.mainloop()
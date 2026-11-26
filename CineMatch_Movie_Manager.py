import tkinter as tk
from tkinter import messagebox

import json

FILE_NAME = "CineMatch_Movie_Manager.json"

def save_movies():
    with open(FILE_NAME,"w") as file:
        json.dump(total,file,indent=4,ensure_ascii=False)


def load_movies():
    global total
    try:
        with open(FILE_NAME,"r") as file:
            total = json.load(file)
    except FileNotFoundError:
        total = []




# Main Window
root = tk.Tk()
root.title("CineMatch - Movie Manager")
root.geometry("1000x720")
root.configure(bg="#0B0815")
root.resizable(False, False)

# Colors
BG = "#0B0815"
CARD = "#171326"
CARD_LIGHT = "#211A38"
INPUT_BG = "#100D1B"
PURPLE = "#9147FF"
PURPLE_ACTIVE = "#702EDB"
WHITE = "#FFFFFF"
MUTED = "#AAA2C2"
GREY = "#293D9B"
GREY_ACTIVE = "#1E307D"
RED = "#B52D43"
RED_ACTIVE = "#8F2033"
GREEN = "#168C55"
GREEN_ACTIVE = "#116B41"

# Header
header = tk.Frame(root, bg="#130D24", padx=25, pady=15)
header.pack(fill="x", padx=15, pady=(15, 12))

header_left = tk.Frame(header, bg="#130D24")
header_left.pack(side="left")

label = tk.Label(
    header_left,
    text="🎬  CineMatch",
    font=("Arial", 25, "bold"),
    bg="#130D24",
    fg=PURPLE
)
label.pack(anchor="w")

subtitle = tk.Label(
    header_left,
    text="MOVIE RATING MANAGER",
    font=("Arial", 9, "bold"),
    bg="#130D24",
    fg=MUTED
)
subtitle.pack(anchor="w", pady=(3, 0))

header_right = tk.Label(
    header,
    text="TRACK   •   MANAGE   •   ENJOY",
    font=("Arial", 10, "bold"),
    bg="#130D24",
    fg="#C6A7FF"
)
header_right.pack(side="right", padx=10)

# Main Content
main_frame = tk.Frame(root, bg=BG)
main_frame.pack(fill="both", expand=True, padx=15, pady=(0, 15))

# Left Panel
left_frame = tk.Frame(
    main_frame,
    bg=CARD,
    padx=22,
    pady=25,
    width=285
)
left_frame.pack(side="left", fill="y", padx=(0, 12))
left_frame.pack_propagate(False)

add_title = tk.Label(
    left_frame,
    text="🎬  Add New Movie",
    font=("Arial", 16, "bold"),
    bg=CARD,
    fg=WHITE
)
add_title.pack(anchor="w", pady=(5, 30))

movie_label = tk.Label(
    left_frame,
    text="Movie Name",
    font=("Arial", 11, "bold"),
    bg=CARD,
    fg="#D5C9F5"
)
movie_label.pack(anchor="w")

movie_name = tk.Entry(
    left_frame,
    font=("Arial", 12),
    bg=INPUT_BG,
    fg=WHITE,
    insertbackground=PURPLE,
    relief="flat",
    width=27
)
movie_name.pack(fill="x", pady=(10, 25), ipady=11)

label_rating = tk.Label(
    left_frame,
    text="Rating (1 - 10)",
    font=("Arial", 11, "bold"),
    bg=CARD,
    fg="#D5C9F5"
)
label_rating.pack(anchor="w")

rating_movie = tk.Entry(
    left_frame,
    font=("Arial", 12),
    bg=INPUT_BG,
    fg=WHITE,
    insertbackground=PURPLE,
    relief="flat",
    width=27
)
rating_movie.pack(fill="x", pady=(10, 25), ipady=11)

total = []
visible_movie = []
load_movies()



def addmovie():
    movie = movie_name.get().strip()

    if not movie:
        message_addmovie.config(text="Please enter a movie name ...")
        return

    for m in total:
        if m["Movie"].lower() == movie.lower():
            message_addmovie.config(text="This movie already exists!")
            return

    try:
        rating = float(rating_movie.get())
    except ValueError:
        message_addmovie.config(
            text="Please enter a valid rating ...",
            fg="#ffff00"
        )
        return

    if rating > 10 or rating < 1:
        message_addmovie.config(
            text="Please enter a valid rating ...",
            fg="#ffff00"
        )
        return

    message_addmovie.config(text="")

    information = {
        "Movie": movie,
        "Rating": rating
    }

    total.append(information)
    save_movies()

    # Refresh the Listbox using the current search text
    filter_movies()

    movie_name.delete(0, tk.END)
    rating_movie.delete(0, tk.END)

    message_update.config(text="")
    message_delete.config(text="")
    message_addmovie.config(text="")

    print(information)


button = tk.Button(
    left_frame,
    text="＋   Add Movie",
    command=addmovie,
    font=("Arial", 12, "bold"),
    bg=PURPLE,
    fg=WHITE,
    activebackground=PURPLE_ACTIVE,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    pady=14
)
button.pack(fill="x", pady=(5, 10))

message_addmovie = tk.Label(
    left_frame,
    text="",
    font=("Arial", 9, "bold"),
    bg=CARD,
    fg="#FF7777"
)
message_addmovie.pack(pady=8)

# Decorative Left Panel
decoration = tk.Frame(left_frame, bg=CARD)
decoration.pack(side="bottom", pady=25)

tk.Label(
    decoration,
    text="✦",
    font=("Arial", 28),
    bg=CARD,
    fg="#6735B8"
).pack()

tk.Label(
    decoration,
    text="BUILD YOUR\nMOVIE COLLECTION",
    font=("Arial", 11, "bold"),
    bg=CARD,
    fg="#A77AFF",
    justify="center"
).pack(pady=8)

# Right Panel
right_frame = tk.Frame(
    main_frame,
    bg=CARD,
    padx=20,
    pady=20
)
right_frame.pack(side="right", fill="both", expand=True)


def df_search_button():
    value = search_entry.get().strip().lower()

    if not value:
        search_label.config(text="Please enter a movie name!")
        return

    # The Listbox is already filtered by filter_movies()
    if not visible_movie:
        search_label.config(text=f'"{value}" not found !!!')
        return

    # Select the first matching movie
    movie_list.selection_clear(0, tk.END)
    movie_list.selection_set(0)
    movie_list.see(0)

    selected_movie = visible_movie[0]

    search_label.config(
        text=f'{selected_movie["Movie"]} - Rating : {selected_movie["Rating"]}'
    )


# Search
search_frame = tk.Frame(right_frame, bg=CARD)
search_frame.pack(fill="x", pady=(0, 15))

input_frame = tk.Frame(search_frame, bg=CARD)
input_frame.pack(fill="x")

search_entry = tk.Entry(
    input_frame,
    font=("Arial", 11),
    bg=INPUT_BG,
    fg=WHITE,
    insertbackground=PURPLE,
    relief="flat"
)
search_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=9,
    padx=(0, 8)
)

search_button = tk.Button(
    input_frame,
    text="Search",
    command=df_search_button,
    font=("Arial", 10, "bold"),
    bg="#14B8A6",
    fg=WHITE,
    activebackground=PURPLE_ACTIVE,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2"
)
search_button.pack(side="right", ipadx=15, ipady=5)

search_label = tk.Label(
    search_frame,
    text="Result",
    font=("Arial", 13, "bold"),
    bg=CARD_LIGHT,
    fg="#C49AFF",
    anchor="w"
)
search_label.pack(fill="x", anchor="w", pady=(8, 0))


# Library Header
label_movie_list = tk.Label(
    right_frame,
    text="📚  Your Movie Library",
    font=("Arial", 17, "bold"),
    bg=CARD,
    fg=WHITE
)
label_movie_list.pack(anchor="w", pady=(0, 15))

movie_list = tk.Listbox(
    right_frame,
    font=("Arial", 12),
    bg=INPUT_BG,
    fg=WHITE,
    selectbackground=PURPLE,
    selectforeground=WHITE,
    relief="flat",
    borderwidth=0,
    highlightthickness=1,
    highlightbackground="#393149",
    highlightcolor=PURPLE,
    activestyle="none",
    height=5
)
movie_list.pack(fill="x", pady=(0, 13), ipady=5)


def filter_movies(event=None):
    search_text = search_entry.get().strip().lower()

    # Clear the current Listbox and filtered results
    movie_list.delete(0, tk.END)
    visible_movie.clear()

    # Add only matching movies to the Listbox
    for movie in total:
        if search_text in movie["Movie"].lower():
            visible_movie.append(movie)

            movie_list.insert(
                tk.END,
                f'{movie["Movie"]} - Rating : {movie["Rating"]}'
            )

    # Update the search result message
    if search_text:
        if visible_movie:
            search_label.config(
                text=f"{len(visible_movie)} movie(s) found"
            )
        else:
            search_label.config(text="No matching movies found")
    else:
        search_label.config(text="Showing all movies")


# Run the filter whenever the user types or deletes a character
search_entry.bind("<KeyRelease>", filter_movies)


def select_movie():
    selected = movie_list.curselection()

    if selected:
        # Use the filtered list, not the original total list
        selected_movie = visible_movie[selected[0]]

        selected_label.config(
            text=f'{selected_movie["Movie"]} - Rating : {selected_movie["Rating"]}'
        )
    else:
        pass


# Action Buttons
action_frame = tk.Frame(right_frame, bg=CARD)
action_frame.pack(fill="x", pady=(0, 5))

show_selected_button = tk.Button(
    action_frame,
    text="▶  Show Selected Movie",
    command=select_movie,
    font=("Arial", 10, "bold"),
    bg=GREY,
    fg=WHITE,
    activebackground=GREY_ACTIVE,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    pady=11
)
show_selected_button.pack(
    side="left",
    fill="x",
    expand=True,
    padx=(0, 5)
)


def ask_delete_confirmation(movie):

    dialog = tk.Toplevel(root)
    dialog.title("CineMatch")
    dialog.geometry("400x190")
    dialog.configure(bg="#171326")
    dialog.resizable(False, False)
    dialog.transient(root)
    dialog.grab_set()

    result = [False]

    tk.Label(
        dialog,
        text="Delete Movie?",
        font=("Arial", 16, "bold"),
        bg="#171326",
        fg="#A77AFF"
    ).pack(pady=(20, 10))

    tk.Label(
        dialog,
        text=f"Are you sure you want to delete {movie}?",
        font=("Arial", 10),
        bg="#171326",
        fg="white"
    ).pack(pady=5)

    button_frame = tk.Frame(dialog, bg="#171326")
    button_frame.pack(pady=20)

    def confirm():
        result[0] = True
        dialog.destroy()

    tk.Button(
        button_frame,
        text="Cancel",
        command=dialog.destroy,
        bg="#393548",
        fg="white",
        activebackground="#504A63",
        relief="flat",
        cursor="hand2",
        width=12,
        pady=8
    ).pack(side="left", padx=8)

    tk.Button(
        button_frame,
        text="Yes, Delete",
        command=confirm,
        bg="#B52D43",
        fg="white",
        activebackground="#8F2033",
        relief="flat",
        cursor="hand2",
        width=12,
        pady=8
    ).pack(side="left", padx=8)

    dialog.protocol("WM_DELETE_WINDOW", dialog.destroy)
    dialog.wait_window()

    return result[0]


def delete_movie():

    selected = movie_list.curselection()

    if not selected:
        message_delete.config(
            text="Please select a movie",
            fg="#ffff00"
        )
        return

    # Get the selected movie from the filtered list
    selected_movie = visible_movie[selected[0]]

    confirm = ask_delete_confirmation(selected_movie["Movie"])

    if confirm:
        # Remove the actual movie object from the original list
        total.remove(selected_movie)
        save_movies()

        filter_movies()

        selected_label.config(text="No movie selected")
        message_delete.config(text="Movie Deleted")


delete_selected_button = tk.Button(
    action_frame,
    text="✖  Delete Selected Movie",
    command=delete_movie,
    font=("Arial", 10, "bold"),
    bg=RED,
    fg=WHITE,
    activebackground=RED_ACTIVE,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    pady=11
)
delete_selected_button.pack(
    side="right",
    fill="x",
    expand=True,
    padx=(5, 0)
)

message_delete = tk.Label(
    right_frame,
    text="",
    font=("Arial", 9, "bold"),
    bg=CARD,
    fg="#FF7777"
)
message_delete.pack(anchor="w", pady=(0, 7))


# Selected Movie Card
selected_card = tk.Frame(
    right_frame,
    bg=CARD_LIGHT,
    padx=15,
    pady=17
)
selected_card.pack(fill="x", pady=(5, 15))

selected_title = tk.Label(
    selected_card,
    text="SELECTED MOVIE",
    font=("Arial", 9, "bold"),
    bg=CARD_LIGHT,
    fg=MUTED
)
selected_title.pack(anchor="w")

selected_label = tk.Label(
    selected_card,
    text="No movie selected",
    font=("Arial", 13, "bold"),
    bg=CARD_LIGHT,
    fg="#C49AFF",
    anchor="w"
)
selected_label.pack(anchor="w", pady=(8, 0))


# Update Rating Section
label_new_rating = tk.Label(
    right_frame,
    text="New Rating",
    font=("Arial", 11, "bold"),
    bg=CARD,
    fg="#D5C9F5"
)
label_new_rating.pack(anchor="w", pady=(3, 5))

update_frame = tk.Frame(right_frame, bg=CARD)
update_frame.pack(fill="x")

new_rating = tk.Entry(
    update_frame,
    font=("Arial", 12),
    bg=INPUT_BG,
    fg=WHITE,
    insertbackground=PURPLE,
    relief="flat"
)
new_rating.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=10,
    padx=(0, 8)
)


def update_rating():
    selected = movie_list.curselection()

    if not selected:
        message_update.config(
            text="Please select a movie!",
            fg="#ffff00"
        )
        return

    new_value = new_rating.get().strip()

    if not new_value:
        message_update.config(text="Please enter a rating!")
        return

    try:
        new_value = float(new_value)

    except ValueError:
        message_update.config(
            text="Please enter a valid number!",
            fg="#cc0000"
        )
        return

    if new_value < 1 or new_value > 10:
        message_update.config(
            text="Rating must be between 1 and 10!",
            fg="#cc0000"
        )
        return

    # Get the selected movie from the filtered list
    selected_movie = visible_movie[selected[0]]

    selected_movie["Rating"] = new_value
    save_movies()

    # Refresh the Listbox without losing the current search filter
    filter_movies()

    selected_label.config(
        text=f'{selected_movie["Movie"]} - Rating : {selected_movie["Rating"]}'
    )

    message_update.config(
        text="Rating updated successfully!",
        fg="#009900"
    )
    new_rating.delete(0, tk.END)


update_button = tk.Button(
    update_frame,
    text="⟳  Update Rating",
    command=update_rating,
    font=("Arial", 11, "bold"),
    bg=GREEN,
    fg=WHITE,
    activebackground=GREEN_ACTIVE,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    padx=15,
    pady=10
)
update_button.pack(side="right")

message_update = tk.Label(
    right_frame,
    text="",
    font=("Arial", 9, "bold"),
    bg=CARD,
    fg="#65D99A"
)
message_update.pack(anchor="w", pady=(2, 0))


filter_movies()
root.mainloop()

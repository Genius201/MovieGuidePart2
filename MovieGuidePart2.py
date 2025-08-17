#Carl Shaffer CIS261 Movie List
def display_menu():
    print("---------------------------------")
    print("--- Movie Guide Commands ---")
    print("---------------------------------")
    print("view - Display all movie titles")
    print("add - Add a new movie")
    print("del - Delete a movie")
    print("exit - Exit the program")
    print("---------------------------------")

def get_movie_list_from_file(filename='movies.txt'):
    movie_list = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                movie_list.append(line.strip())
    except FileNotFoundError:
       print(f'File "{filename}" not found')
    return movie_list

def write_movie_list_to_file(movie_list, filename='movie.txt'):
    try:
        with open(filename, 'w') as file:
            for title in movie_list:
                file.write(title + '\n')
    except IOError:
        print(f'Error: Could not write to file "{filename}".')

def display_titles(movie_list):
    if not movie_list:
        print("\nThe list is currently empty.")
    else:
        print('\n--- Current Movie Titles ---')
        for i, title in enumerate(movie_list, 1):
            print(f'{i}.{title}')
        print('--------------------------------')

def add_title(movie_list):
    new_title = input('Enter the title you want to add: ')


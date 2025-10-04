TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]
#users and passwords and the separator
mezera = "----------------------------------------"
users = {'bob':'123','ann':'pass123','mike':'password123','liz':'pass123'}
#
username = input('Enter your username: ')
password = input('Enter your password: ')

if username in users and users[username] == password:
        print('Welcome back,',username)
        print("username:",username)
        print("password:",password)
        print(mezera)
        print("Welcome to the app, ",username)
        print("We have 3 texts to be analyzed.")
        print(mezera)
else:
    print("username:",username)
    print("password:",password)
    print('unregistered user, terminating the program..')
    exit()

text_number = int(input("Enter a number btw. 1 and 3 to select: "))
print(mezera)

if 1 <= text_number <= 3:
    selected_text = TEXTS[text_number - 1]
    words = len(selected_text.split())
    print('There are', words, 'words in the selected text.')

    # Count titlecase words
    titlecase_count = sum(1 for word in selected_text.split() if word.istitle())
    print('There are', titlecase_count, 'titlecase words.')

    # Count uppercase words
    uppercase_count = sum(1 for word in selected_text.split() if word.isupper())
    print('There are', uppercase_count, 'uppercase words.')

    # Count lowercase words
    lowercase_count = sum(1 for word in selected_text.split() if word.islower())
    print('There are', lowercase_count, 'lowercase words.')

    # Count numeric strings
    numeric_count = sum(1 for word in selected_text.split() if word.isnumeric())
    print('There are', numeric_count, 'numeric strings.')

    # Sum of all numeric strings
    sum_of_numbers = sum(int(word) for word in selected_text.split() if word.isnumeric())
    print('The sum of all the numbers is', sum_of_numbers)

    print(mezera)
    print("LEN|  OCCURRENCES  |NR.")
    print(mezera)

    # Calculate word lengths
    word_lengths = [len(word.strip(",.")) for word in selected_text.split()]
    unique_lengths = sorted(set(word_lengths))
    for length in unique_lengths:
        count = word_lengths.count(length)
        stars = '*' * count
        print(f"{length:2}|{stars:<13}|{count}")
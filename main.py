import json

def intial():
    with open("cards.json", "r") as f:
        data = json.load(f)
    return data

def main_menu(data):
    print('Welcome to Flashcard App!\n1. Add a deck\n2. Quiz me\n3. Add a card\n4. Quit')
    while(True):
        user_input = input('Enter you choice: ')
        if user_input == '1':
            print('Adding a deck...')
            add_deck(data)
        elif user_input == '2':
            print('Quiz mode...')
            quiz(data)
        elif user_input == '3':
            print('Adding cards to a deck')
            add_card(data)
        elif user_input == '4':
            print('Goodbye')
            break
        else:
            print('Invalid choice, try again')

def add_deck(data):
    deck_name = input('Name your Deck: ')
    if deck_name in data["decks"]:
        print('Deck already exists!')
    else:   
        data["decks"][deck_name] = []
        with open("cards.json", "w") as f:
            json.dump(data, f)
        print('Deck created!')

def add_card(data):
    print(list(data["decks"].keys()))
    deck_name = input('Which deck do you want to add to? ')
    if deck_name in data["decks"]:
        question = input('Question: ')
        answer = input('Answer: ')
        data["decks"][deck_name].append({"question" : question, "answer" : answer, "score" : 0})
        with open("cards.json", "w") as f:
            json.dump(data, f)
    else:
        print('Deck not found!')

def quiz(data):
    print(list(data["decks"].keys()))
    deck_name = input('Choose the Deck: ')
    data["decks"][deck_name].sort(key = lambda x : x["score"])
    for card in data["decks"][deck_name]: 
        user_answer = input(card["question"] + ' ')
        if user_answer == card["answer"]:  
            print('That is right!')
            card["score"] += 1
        else:
            print('That is wrong')
            card["score"] = 0
    with open("cards.json", "w") as f:
                json.dump(data, f)

data = intial()
main_menu(data)
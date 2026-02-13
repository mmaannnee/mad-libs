from random import choice

template_1 = {
    "number1": '', "measure of time1": '', "mode of transportation1": '', "adjective1": '', "adjective2": '', "noun1": '',
    "color1": '', "part of body1": '', "verb1": '', "number2": '', "noun2": '', "noun3": '', "part of body2": '',
    "verb2": '', "noun4": '', "adjective3": '', "silly word1": '', "noun5": ''
}
template_2 = {
    "proper noun1": '', "noun1": '', "adjective1": '', "verb1": '', "adjective2": '', "animal1": '', "verb2": '',
    "color1": '', "verb (-ing)3": '', "adverb1": '', "number1": '',"measure of time1": '', "color2": '', "animal2": '', "number2": '', "silly word1": '',
    "noun2": ''
}
template_3 = {
    "proper noun1": '', "adjective1": '', "color1": '', "animal1": '', "place1": '', "adjective2": '', "magical creature (plural)1": '',
    "adjective3": '',  "magical creature (plural)2": '', "room1": '', "noun1": '', "noun2": '', "noun (plural)3": '', "adjective4": '',
    "noun (plural)4": '', "number1": '', "measure of time1": '', "verb (-ing)1": '', "adjective5": '', "noun5": ''
}

def a_or_an(word):
    return "an" if word[0] in ("aeiouAEIOU") else "a"

def print_result(template_number):
    if template_number == "1":
        print(f"""
 It was about {template_1["number1"]} {template_1["measure of time1"]} ago when I arrived at the hospital in a {template_1["mode of transportation1"]}. 
The hospital is {a_or_an(template_1["adjective1"])} {template_1["adjective1"]} place, there are a lot of {template_1["adjective2"]} {template_1["noun1"]} here. 
There are nurses here who have {template_1["color1"]} {template_1["part of body1"]}. If someone wants to come into my room I told 
them that they have to {template_1["verb1"]} first. I’ve decorated my room with {template_1["number2"]} {template_1["noun2"]}. 
Today I talked to a doctor and they were wearing a {template_1["noun3"]} on their {template_1["part of body2"]}. 
I heard that all doctors {template_1["verb2"]} {template_1["noun4"]} every day for breakfast. The most {template_1["adjective3"]} 
thing about being in the hospital is the {template_1["silly word1"]} {template_1["noun5"]}!
        """)
    elif template_number == "2":
        print(f"""
 This weekend I am going camping with {template_2["proper noun1"]}. I packed my lantern, sleeping bag, and {template_2["noun1"]}. 
I am so {template_2["adjective1"]} to {template_2["verb1"]} in a tent. I am {template_2["adjective2"]} we might see {a_or_an(template_2["animal1"])} {template_2["animal1"]}, I hear they’re kind of dangerous. 
While we’re camping, we are going to hike, fish, and {template_2["verb2"]}. I have heard that the {template_2["color1"]} lake is great for {template_2["verb (-ing)3"]}. 
Then we will {template_2["adverb1"]} hike through the forest for {template_2["number1"]} {template_2["measure of time1"]}. 
If I see a {template_2["color2"]} {template_2["animal2"]} while hiking, I am going to bring it home as a pet! 
At night we will tell {template_2["number2"]} {template_2["silly word1"]} stories and roast {template_2["noun2"]} around the campfire!!
        """)
    elif template_number == "3":
        print(f"""
Dear {template_3["proper noun1"]},

    I am writing to you from a {template_3["adjective1"]} castle in an enchanted forest. 
    I found myself here one day after going for a ride on a {template_3["color1"]} {template_3["animal1"]} in {template_3["place1"]}. 

    There are {template_3["adjective2"]} {template_3["magical creature (plural)1"]} and {template_3["adjective3"]} {template_3["magical creature (plural)2"]} here! 
    In the {template_3["room1"]} there is a pool full of {template_3["noun1"]}. 
    I fall asleep each night on a {template_3["noun2"]} of {template_3["noun (plural)3"]} and dream of {template_3["adjective4"]} {template_3["noun (plural)4"]}. 

    It feels as though I have lived here for {template_3["number1"]} {template_3["measure of time1"]}. 
    I hope one day you can visit, although the only way to get here now is {template_3["verb (-ing)1"]} on a {template_3["adjective5"]} {template_3["noun5"]}!!
        """)

def greet():
    print("Hey! Welcome to Mad Libs!")

def get_template_number():
    template_number = input('Pick a template (1, 2, 3, or "?" for a random one): ')
    while template_number not in ('1','2','3','?'):
        template_number = input('Please type 1, 2, 3, or "?": ')
    if template_number == '?':
        template_number = choice(('1','2','3'))
    return template_number

def gameplay(template_number):
    if template_number == "1":
        template = template_1
    elif template_number == "2":
        template = template_2
    else:
        template = template_3
    for part_of_speech in template:
            template[part_of_speech] = input(f"Input {a_or_an(part_of_speech)} {part_of_speech[:-1]}: ")
            while template[part_of_speech] == "":
                template[part_of_speech] = input("You didn't type anything! Please enter a word: ")


def ask_player():
    wants_to_play = input("Do you want to play again? Type y(yes) or n(no): ")
    while wants_to_play not in ('y','n'):
        wants_to_play = input("Please type y(yes) or n(no): ")
    if wants_to_play == 'y': return True
    else:
        print("Bye, bye Player!")
        return False


def main():
    greet()
    is_playing = True
    while is_playing:
        template_number = get_template_number()
        gameplay(template_number)
        print_result(template_number)
        is_playing = ask_player()

if __name__ == '__main__':
    main()

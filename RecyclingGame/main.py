import pgzrun
import random

#variables
WIDTH = 1000
HEIGHT = 800
WIDTH_2=WIDTH/2
HEIGHT_2=HEIGHT/2
CENTRE=(WIDTH_2,HEIGHT_2)
START_SPEED=10
final_level=6
current_level=1
items=[]
ITEMS=["battery", "bottle", "plastic"]
animations=[]
game_over=False
game_complete=False
falling = []
score = 0

#calling  the game over and game complete texts and putting the actor on the screen
def draw():
    global items,game_over,game_complete
    screen.blit("background", (0, 0))
    if game_over:
        screen.draw.text("Game Over!", center=CENTRE,fontsize=60,color="white")
        screen.draw.text("Try again.", center=(WIDTH_2,HEIGHT_2-15),fontsize=40,color="white")
    elif game_complete:
        screen.draw.text("Game Completed!", center=CENTRE,fontsize=60,color="white")
        screen.draw.text("Well Done", center=(WIDTH_2,HEIGHT_2-15),fontsize=40,color="white")
    else:
        for item in items:
            item.draw()

#only runs when its the first level
def update():
    global items
    if len(items)==0:
        items = make_items(current_level)

#calls all the functions needed for every part of the game
def make_items(number_of_extra_items):
    items_to_create=get_option_to_create(number_of_extra_items)
    new_items=create_items(items_to_create)
    layout_items(new_items)
    animate_items(new_items)
    return new_items
    
#make a list to make the actors but making sure that theres always one paper every level
def get_option_to_create(number_of_extra_items):
    items_to_create=["paper"]
    for i in range (0,number_of_extra_items):
        random_option=random.choice(ITEMS)
        items_to_create.append(random_option)
    return items_to_create

#maes them actors and put in a list to put on the screen in the .draw function
def create_items(items_to_create):
    new_items=[]
    for option in items_to_create:
        items = Actor(option)
        new_items.append(items)
    return new_items

#makes the gaps depending on the amount of items on the screen
def layout_items(items_to_layout):
    number_of_gaps=len(items_to_layout) + 1
    gap_size= WIDTH / number_of_gaps
    random.shuffle(items_to_layout)
    for index,item in enumerate(items_to_layout):
        new_x_pos = (index+1) * gap_size
        item.x=new_x_pos



"""def draw():
    global score
    screen.blit("background", (0, 0))
    for item in falling:
        item.draw()
    screen.draw.text("Score: {}".format(score),topleft=(10, 10),fontsize=40,color="white")"""


#when paper is clicked it will move to the next level or game complete and vice vera if the wrong thing is press it will be game over
def on_mouse_down(pos):
    global game_over, game_complete, items, current_level
    for item in items:
        if item.collidepoint(pos):
            if "paper" in item.image:
                current_level=current_level + 1
                items=[]
                if current_level == 7:
                    game_complete = True
            else:
                game_over = True
            break

#using .anchor and animate it makes all the acotrs on the screen move down the nackgorund decreasing in speed every level
def animate_items(items_to_animate):
    global animations, START_SPEED
    for item in items_to_animate:
        duration = START_SPEED - current_level
        item.anchor=("center","bottom")
        animation = animate(item, duration=duration, on_finished=handle_game_over, y=HEIGHT)
        animations.append(animation)

#if the items fall to the end of the backgroung it will be game over
def handle_game_over():
    global game_over
    game_over=True









pgzrun.go()




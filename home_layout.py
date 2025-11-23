import random

def generate_house_layout(file_name='home.txt'):
    """
    Generates a grid layout for the house and saves it to a file.
    """
    
    # This is the map design (W=Wall, .=Floor, r=Robot, T=Table, H=Chair, 1=Person)
    # We use a list of strings to represent the rows.
    layout_design = [
        "WWWWWWWWWWWWWW",
        "W............W",
        "W.r..........W",   # The Robot is here at (2, 2)
        "W............W",
        "W....DDDD....W",   # Dining Area
        "W....DTHD....W",   # T=Table, H=Chair
        "W....DDDD....W",
        "W............W",
        "W.........1..W",   # Guest #1 is here
        "W............W",
        "WWWWWWWWWWWWWW"
    ]
    
    # Step 1: Write this design to the text file
    with open(file_name, 'w') as f:
        for line in layout_design:
            f.write(line + '\n')
            
    # Step 2: Convert the design into a Grid (List of Lists)
    # This turns ["W..", "W.."] into [['W','.','.'], ['W','.','.']]
    grid = []
    for line in layout_design:
        grid.append(list(line))
        
    # Step 3: Define the room coordinates (Mock data required by assignment)
    # We just say the Dining room is roughly in the middle to satisfy the return type.
    rooms = {
        'living_room': [(1,1), (1,2)],
        'dining_room': [(5,5), (5,6)] 
    }

    return grid, rooms
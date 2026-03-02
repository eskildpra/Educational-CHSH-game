import numpy as np
import os
import time


# CHCS game black box test
def U_theta(angle):
    '''
    Rotation matrix for angle theta. U_theta = np.array([[np.cos(theta), np.sin(theta)],
                                                        [-np.sin(theta), np.cos(theta)]])
    Parameters:
    angle: rotation angle in radians
    '''
    return np.array([[np.cos(angle), np.sin(angle)],
                     [-np.sin(angle), np.cos(angle)]])

def list_assertion(input_str, list_of_valid_inputs, string=False):
    #Assert that the input is either 0 or 1 without crashing the program
    while True:
        try:
            if string:
                bit = input_str
            else:
                bit = int(input_str)
        except ValueError:
            print(f"Input must be in {list_of_valid_inputs}. Please try again.")
            input_str = input(f"Enter a value from {list_of_valid_inputs}: ")
        if bit in list_of_valid_inputs:
            return bit
        else:
            print(f"Input must be in {list_of_valid_inputs}. Please try again.")
            input_str = input(f"Enter a value from {list_of_valid_inputs}: ")

def blackbox(theta, phi, classic=False):
    if classic==True:
        phi, theta = 0,0
    #Takes angles theta and phi and applies U_theta to A part of bell state phi^+ and U_phi to B part of bell state phi^+
    phi_plus = (1/np.sqrt(2)) * (np.array([1, 0, 0, 1])) # Bell state phi^+
    U_theta_matrix = U_theta(angle=theta)
    U_phi_matrix = U_theta(angle=phi)
    # print("U matricies:", U_theta_matrix, U_phi_matrix)
    # Apply U_theta to A part and U_phi to B part of the bell state
    kron = np.kron(U_theta_matrix, U_phi_matrix)
    state = kron @ phi_plus
    # Probability measurements
    probs = np.abs(state)**2
    outcome = np.random.choice([0,1,2,3], p=probs/probs.sum())
    measurement1 = outcome // 2 # First qubit measurement
    measurement2 = outcome % 2 # Second qubit measurement
    return measurement1, measurement2

def win_check(x,y,a,b):
    if np.mod(a+b,2) == np.mod(x*y,2):
        return 1
    else:
        return 0

def play_single_game():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("The magic black box takes two rotation angles theta and phi and prints the probability of winning the game with chosen rotations")
    print("Give the laptop to Alice and press enter to continue...")
    input()
    x = np.random.choice([0,1])
    print(f"Alice receives x={x}")
    theta_deg = float(input("Alice, enter your rotation angle theta (in degrees): "))
    print("Press enter and give the laptop to Bob.")
    input()
    theta_rad = np.deg2rad(theta_deg)
    os.system('cls' if os.name == 'nt' else 'clear')
    print("The magic black box takes two rotation angles theta and phi and prints the probability of winning the game with chosen rotations")
    y = np.random.choice([0,1])
    print(f"Bob receives y={y}")
    phi_deg = float(input("Bob, enter your rotation angle phi (in degrees): "))
    print("Press enter and share the laptop.")
    input()
    phi_rad = np.deg2rad(phi_deg)
    os.system('cls' if os.name == 'nt' else 'clear')
    a, b = blackbox(theta_rad, phi_rad, classic=False) # Get outputs from the black box
    if win_check(x,y,a,b) == 1:
        print("Congratulations! You win!")
        print(f"Your outputs were a={a} and b={b}. The winning condition was a+b mod 2 = x*y mod 2, where x={x} and y={y}.")
    else:
        print("Sorry, you lose. Better luck next time!")
        print(f"Your outputs were a={a} and b={b}. The winning condition was a+b mod 2 = x*y mod 2, where x={x} and y={y}.")

def blackbox2(theta1, phi1, theta2=None, phi2=None, x=None, y=None, classic=False):
    if classic==True:
        phi1, theta1, phi2, theta2 = 0,0,0,0
    if theta2 == None:
        #Takes angles theta and phi and applies U_theta to A part of bell state phi^+ and U_phi to B part of bell state phi^+
        phi_plus = (1/np.sqrt(2)) * (np.array([1, 0, 0, 1])) # Bell state phi^+
        U_theta_matrix = U_theta(angle=theta1)
        U_phi_matrix = U_theta(angle=phi1)
        # print("U matricies:", U_theta_matrix, U_phi_matrix)
        # Apply U_theta to A part and U_phi to B part of the bell state
        kron = np.kron(U_theta_matrix, U_phi_matrix)
        state = kron @ phi_plus
        # Probability measurements
        probs = np.abs(state)**2
        outcome = np.random.choice([0,1,2,3], p=probs/probs.sum())
        measurement1 = outcome // 2 # First qubit measurement
        measurement2 = outcome % 2 # Second qubit measurement
        return measurement1, measurement2
    else:
        if x == 0:
            theta = theta1
        else:
            theta = theta2
        if y == 0:
            phi = phi1
        else:
            phi = phi2#Takes angles theta and phi and applies U_theta to A part of bell state phi^+ and U_phi to B part of bell state phi^+
        phi_plus = (1/np.sqrt(2)) * (np.array([1, 0, 0, 1])) # Bell state phi^+
        U_theta_matrix = U_theta(angle=theta)
        U_phi_matrix = U_theta(angle=phi)
        # print("U matricies:", U_theta_matrix, U_phi_matrix)
        # Apply U_theta to A part and U_phi to B part of the bell state
        kron = np.kron(U_theta_matrix, U_phi_matrix)
        state = kron @ phi_plus
        # Probability measurements
        probs = np.abs(state)**2
        outcome = np.random.choice([0,1,2,3], p=probs/probs.sum())
        measurement1 = outcome // 2 # First qubit measurement
        measurement2 = outcome % 2 # Second qubit measurement
        return measurement1, measurement2
        
def play_multiple_games(hint=False):
    n = [] # List to store number of wins
    m = [] # List to store total number of games played
    N = 1000 # Number of games to play
    if hint==True:
        print(f"The magic black box takes two rotation angles theta and phi and prints the probability of winning the game with chosen rotations. Runs {N} games and prints the winning probability.")
        theta_deg = float(input("Alice, enter your rotation angle theta (in degrees) for when x=0: "))
        theta_rad1 = np.deg2rad(theta_deg)
        theta_deg2 = float(input("Alice, enter your rotation angle theta (in degrees) for when x=1: "))
        theta_rad2 = np.deg2rad(theta_deg2)
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Give the laptop to Bob and press enter to continue...")
        input()
        phi_deg = float(input("Bob, enter your rotation angle phi (in degrees) for when y=0: "))
        phi_rad1 = np.deg2rad(phi_deg)
        phi_deg2 = float(input("Bob, enter your rotation angle phi (in degrees) for when y=1: "))
        phi_rad2 = np.deg2rad(phi_deg2)
        print("Dgrees entered: theta1 =", theta_deg, "phi1 =", phi_deg, "theta2 =", theta_deg2, "phi2 =", phi_deg2)
        print(f"Running {N} games...")
        for i in range(N):
            x = np.random.choice([0,1])  # Randomly choose x
            y = np.random.choice([0,1])  # Randomly choose y
            a, b = blackbox2(theta1=theta_rad1, theta2=theta_rad2, phi1=phi_rad1, phi2=phi_rad2, x=x, y=y, classic=False) # Get outputs from the black box
            n.append(win_check(x,y,a,b)) # Check if players win and store result
            m.append(1) # Store total number of games played
        print(f"Winning probability after {N} games: {sum(n)/sum(m)}")
    else:
        print(f"The magic black box takes two rotation angles theta and phi and prints the probability of winning the game with chosen rotations. Runs {N} games and prints the winning probability.")
        theta_deg = float(input("Alice, enter your rotation angle theta (in degrees): "))
        theta_rad1 = np.deg2rad(theta_deg)
        phi_deg = float(input("Bob, enter your rotation angle phi (in degrees): "))
        phi_rad1 = np.deg2rad(phi_deg)
        print("Dgrees entered: theta =", theta_deg, "phi =", phi_deg,)
        print(f"Running {N} games...")
        for i in range(N):
            x = np.random.choice([0,1])  # Randomly choose x
            y = np.random.choice([0,1])  # Randomly choose y
            a, b = blackbox2(theta1=theta_rad1, phi1=phi_rad1, x=x, y=y, classic=False) # Get outputs from the black box
            n.append(win_check(x,y,a,b)) # Check if players win and store result
            m.append(1) # Store total number of games played
        print(f"Winning probability after {N} games: {sum(n)/sum(m)}")

def play_classical_games():

    print("Alice and Bob are given a secret bit each by the dealer. They win if a+b = x*y, where a and b are their outputs and x and y are the secret bits they received. They can agree on a strategy beforehand but cannot communicate once they receive their bits. What is the best winning probability they can achieve?")
    print("Give the laptop to Alice.")
    print("Press enter to continue...")
    input()
    x = np.random.choice([0,1])
    print("Alice is given the secret bit x =", x)
    print("Input the answer bit a:")
    a = list_assertion(input(), [0,1])
    print("Press enter and give the laptop to Bob.")
    input()
    os.system('cls' if os.name == 'nt' else 'clear')
    y = np.random.choice([0,1])
    print("Bob is given the secret bit y =", y)
    print("Input the answer bit b:")
    b = list_assertion(input(), [0,1])
    print("Press enter and share the laptop.")
    input()
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Alice outputs a =", a)
    print("Bob outputs b =", b)
    if (a+b)%2 == (x*y)%2:
        print("Alice and Bob win!")
    else:
        print("Alice and Bob lose!")



time.sleep(1)


def play_game():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("Welcome to the CHSH quantum game!")
    print("Give the laptop to the referee Charlie and press enter to continue...")
    input()
    print("Press 1 to play a single classical game.")
    print("Press 2 to play a single quantum game.")
    print("Press 3 to play multiple quantum games without the hint.")
    print("Press 4 to play multiple quantum games with the hint.")
    choice = list_assertion(input("Enter your choice:"), ['1','2','3','4'], string=True)
    if choice == '1':
        os.system('cls' if os.name == 'nt' else 'clear')
        play_classical_games()
    elif choice == '2':
        os.system('cls' if os.name == 'nt' else 'clear')
        play_single_game()
    elif choice == '3':
        os.system('cls' if os.name == 'nt' else 'clear')
        play_multiple_games(hint=False)
    elif choice == '4':
        os.system('cls' if os.name == 'nt' else 'clear')
        play_multiple_games(hint=True)
    print("Thanks for playing the CHSH quantum game!")
    print("Would you like to play again? (y/n)")
    play_again = list_assertion(input(), ['y','n'], string=True)
    if play_again.lower() == 'y':
        play_game()
    else:
        print("Goodbye!")
play_game()


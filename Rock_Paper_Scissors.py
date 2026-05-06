import random

    #victory function 
def is_win(player, opponent):
    #return true if player wins
    #Victory/defeat parameters: r>s, s>p, p>r
    if ((player == 'r' and opponent == 's') or (player == 's' and opponent == 'p')
        or (player == 'p' and opponent =='r')):
        return True
    
    #Game's rules
def play():
    user = input("What's your choice? 'r' for rock, 'p' for paper, 's' for scissors\n")
    computer = random.choice(['r', 'p', 's'])

    #tie parameters
    if user == computer:
        return "It's a tie"
        
    
    if is_win(user,computer):
        return "You won!"
    return "You lost!"

    #to run the programm      
print(play())



import random # this brings python random choice tools so tje computer can pick any option 
choices = ['rock', 'paper', 'scissors']
player = input('choose rock, paper, or scissors:').lower()
computer = random.choice(choices)

print('computer chose:', computer)

if player  == computer:
    print('its a tie!')
elif (player =='rock'and computer == 'scissors') or (player == 'scissors' and computer == 'paper') or (player == 'paper' and computer == 'rock'):
   print('you win!')
elif player in choices:
   print('you lose!')
else:
   print('Invalid choice.')


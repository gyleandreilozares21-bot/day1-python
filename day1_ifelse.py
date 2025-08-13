while True: 
    play = input("Do you play Volleyball? (yes/no) ") .lower()

    if play == 'yes':
        print('Thats nice!.')
        break
    elif play == 'no':
        print('Oh sad!.')
        break
    else:
        print('Please answer yes/no!')
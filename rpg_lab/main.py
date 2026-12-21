from player_character import PlayerCharacter

# TODO: import the game module

# TODO: Create a game instance



while(True):
   pc = PlayerCharacter()
   print(pc.state)

   #TODO: Display Menu
   selection = input("What do you do?:")

   match selection:
      case 1:
      #TODO: attack
            pass
        
         case 2:
            #TODO : Save Game
            pass

         case 3:
            exit()
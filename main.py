from registration import Player


player_list = []

while True:
    
    print("Hello! Welcome To The Player Statistics Tracker!")
    print("1. Add a Player")
    print("2. Update a Player's Record")
    print("3. View A Player Statistics")
    print("4. View All Registered Players")
    print("5. Exit Program")
    
    try:
        choice = int(input("Select Choice: "))
        
        if choice == 1:
            
            while True:
                try:
                    
                    player_name = (input("Enter Player Name: ").strip())
                    while not player_name:                                                #Keeps Looping if Name is Empty
                        print("Name Cannot Be Empty! Pleast Try Again.")
                        player_name = (input("Enter Player Name: ").strip())
                    

                    player_age = int(input("Enter Player Age: "))
                    while player_age < 0:
                        print("Age Cannot Be Negative!")
                        player_age = int(input("Enter Player Age: "))

                    player_game = input("Enter Player Game: ").strip()
                    while not player_game:                                               #Keeps Looping if Game is Empty
                        print("Game Cannot Be Empty! Please Try Again.")
                        player_game = input("Enter Player Game: ").strip()
                    
                    player_win = int(input("Enter Player Wins: "))
                    while player_win < 0:
                        print("Wins Cannot Be Negative!")
                        player_win = int(input("Enter Player Wins: "))

                    player_lose = int(input("Enter Player Loss: "))
                    while player_lose < 0:
                        print("Losses Cannot Be Negative!")
                        player_lose = int(input("Enter Player Loss: "))
                    
                    player = Player(player_name, player_age, player_game, player_win, player_lose)
                    player_list.append(player)
                    print(f"You Have Succesfully Added {player_name} To the List!")
                    
                    break
                
                except ValueError:
                    print("Please Enter a Valid input! Try Again.")
            
        elif choice == 2:
            while True:
                update = False  #When True stops the loop
                
                try:
                    
                    if player_list:
                        print("Here's a list of Players:")
                        for display_player in player_list:
                            print(display_player.name)
                        search_player = input("Enter Player Name: ").lower()
                        
                        for player in player_list:
                            if player.name.lower() == search_player:
                                
                                new_age = int(input("Update Player Age: "))
                                while new_age < 0:
                                    print("Age Cannot Be Negative!")
                                    new_age = int(input("Enter Player Age: "))
                                    
                                new_game = input("New Game: ").strip()
                                while not new_game:                                       #Keeps Looping if Game is Empty
                                    print("Game Cannot Be Empty! Please Try Again.")
                                    new_game = input("Enter Player Game: ").strip()
                                
                                new_win = int(input("Update Player Wins: "))
                                while new_win < 0:
                                    print("Wins Cannot Be Negative!")
                                    new_win = int(input("Update Player Wins: "))
                                
                                new_lose = int(input("Update Player Loss: "))
                                while new_lose < 0:
                                    print("Losses Cannot Be Negative!")
                                    new_lose = int(input("Update Player Loss: "))
                                                            
                                player.age = new_age
                                player.game = new_game
                                player.win = new_win
                                player.lose = new_lose
                                print(f"Updated Player {player.name} Succesfully!")
                                update = True
                                break
                            
                        else:
                            print("Player Does Not Exist!")
                    else:
                        print("No Data Yet!")
                        break
                        
                    if update == True: #Stops The loop
                        break
                    
                except ValueError:
                    print("Please Enter a Valid input! Try Again.")
                
            
        elif choice == 3:
            
            if player_list:
                print("Here's a list of Players:")
                for display_player in player_list:
                    print(display_player.name)
                
                search_player = input("Enter Player Name: ").lower()
                for player in player_list:
                    if player.name.lower() == search_player:
                        print(f"Name: {player.name}\nWins: {player.win}\nLosses:{player.lose}")
                        break
                
                else:
                 print("Player Does not Exist!")
                 
            else:
                print("No Data Yet!")
                
                
        elif choice == 4:
            if player_list:
                for total in player_list:
                    total.display_players()
            else:
                print("No Data Yet!")
            
        elif choice == 5:
            print("Thank you for using the Player Statistics Tracker!")
            break

        else:
            print("Not Available Option!")
    except ValueError:
     print("Letters not Accepted! Please Enter only Numbers 1-5")
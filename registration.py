class Player:
    def __init__(self, name, age, game, wins, loss):
        self.name = name
        self.age = age
        self.game = game
        self.win = wins
        self.lose = loss
    
    def display_players(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Game: {self.game}")
        print(f"Wins: {self.win}")
        print(f"Loss: {self.lose}")
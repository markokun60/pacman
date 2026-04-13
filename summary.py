
class GameSummary:
    def __init__(self):
        self.highest_level = 0
        self.total_games   = 0
        self.highest_score = 0
        self.avg_level     = 0.0
        self.avg_score     = 0.0

    def update(self,score,level):
        aLevel = self.avg_level * self.total_games
        aLevel += level

        aScore = self.avg_score * self.total_games
        aScore += score
        
        self.total_games += 1
        
        if self.highest_level < level:
            self.highest_level =level
        
        if self.highest_score < score:
            self.highest_score = score

        self.avg_level = aLevel / self.total_games
        self.avg_score = aScore / self.total_games

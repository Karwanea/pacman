





class Collision:
    def __init__(self,
            screen,
            # player_pos, super_pacgum_pos
    ):
        self.screen = screen
        # self.player_pos = player_pos
        # self.super_pacgum_pos = super_pacgum_pos


    def normal_collision(self):
        

    def cheat_mode_collision(self):


    def super_pacgum_collision(self):




    def control_collision(self, super_pacgum_pos, player_pos, state_cheat_mode):
        if player_pos == super_pacgum_pos:
            self.super_pacgum_collision()
        elif state_cheat_mode == True:
            self.cheat_mode_collision()
        elif player_pos != super_pacgum_pos and state_cheat_mode == False:
            self.normal_collision()
        

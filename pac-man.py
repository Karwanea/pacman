import pygame
from pygame import Surface
from pac_ghost_mouv import FirstMaze, CheatMode
import json
import random
from maze import Maze, WriteDuringTheMaze, LevelManager
from pac_gum import Pacgum
from player import Player
from ghost import GhostMouvement
import settings
from game_mode import GameMode


class Button:
    def __init__(
            self, text, center, size = 60, big_size = 100
            ):

        font = pygame.font.Font("fonts/police_pacman.ttf", size)
        big_font = pygame.font.Font("fonts/police_pacman.ttf", big_size)
        self.little_text = font.render(text, True, "white")
        self.big_text = big_font.render(text, True, "white")
        self.little_text_pos= self.little_text.get_rect(center=(center))
        self.big_text_pos = self.big_text.get_rect(center=(center))


    def is_hovered(self, pos):
        mouse_x, mouse_y = pos
        if self.little_text_pos.left <= mouse_x <= self.little_text_pos.right and self.little_text_pos.top <= mouse_y <= self.little_text_pos.bottom:
            return True
        else:
            return False


    def is_clicked(self, event: pygame.event.Event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                if self.is_hovered(event.pos):
                    return True
        return False


    def draw(self, screen: pygame.Surface):
        pos_mouse = pygame.mouse.get_pos()
        if self.is_hovered(pos_mouse):
            screen.blit(self.big_text, self.big_text_pos)
        else:
            screen.blit(self.little_text, self.little_text_pos)


class InputUser:
    def __init__(self,
                width, height
    ):
        pygame.init()
        self.lenght_user = 10
        self.text_write = ""
        self.username = ""
        self.keyboard_actif = True
        self.too_many_caractere = False
        self.width = width
        self.height = height
        self.middle_y = self.height // 2
        self.middle_x = self.width // 2
        self.rect_middle_x = self.middle_x - 250
        self.rect_middle_y = self.middle_y - 40
        font_enter_text = pygame.font.Font("fonts/police_pacman.ttf", 50)
        self.enter_text = font_enter_text.render("enter your username:", True, "grey")
        self.enter_text_pos= self.enter_text.get_rect(center=(self.middle_x, self.middle_y - 125))
        self.rect_enter_user = pygame.Rect(self.rect_middle_x, self.rect_middle_y, 500, 80)
        self.start_line = ()
        self.end_line = ()
        self.finished = False
        self.score = 0


    def handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            print(event.key, repr(event.unicode))
            if event.key == pygame.K_BACKSPACE:
                self.text_write = self.text_write[:-1]
                if self.too_many_caractere == True:
                    self.too_many_caractere = False
            # elif event.unicode.isalpha() and self.keyboard_actif and not self.too_many_caractere:
            #     self.text_write += event.unicode
            elif event.unicode.isalnum() and self.keyboard_actif and not self.too_many_caractere:
                self.text_write += event.unicode
            elif event.key == pygame.K_SPACE and self.keyboard_actif and not self.too_many_caractere:
                self.text_write += " "
            if len(self.text_write) == self.lenght_user:
                self.too_many_caractere = True
            if len(self.text_write) >= 1 and event.key == pygame.K_RETURN:
                self.finished = True


    def draw_play_game(self, screen):
        pygame.draw.rect(screen, "grey", self.rect_enter_user, 1)
        screen.blit(self.enter_text, self.enter_text_pos)
        if self.keyboard_actif == True:
            font = pygame.font.Font("fonts/police_pacman.ttf", 40)
            self.text_write_font = font.render(self.text_write, True, "grey")
            self.text_write_pos = self.text_write_font.get_rect(center=(self.middle_x, self.middle_y))
            screen.blit(self.text_write_font, self.text_write_pos)
            self.start_line = self.text_write_pos.topright
            self.end_line = self.text_write_pos.bottomright
            self.score = (pygame.time.get_ticks() // 1000) % 2
            if self.score == 0:
                pygame.draw.line(screen, "grey",  self.start_line, self.end_line, 1)


class PauseScreen:
    def __init__(self,
            screen, WINDOW_WIDTH, WINDOW_HEIGHT
    ):
        self.screen = screen
        self.width = WINDOW_WIDTH
        self.height = WINDOW_HEIGHT
        self.middle_y = self.height // 2
        self.middle_x = self.width // 2
        font = pygame.font.Font("fonts/police_pacman.ttf", 100)
        self.title_quit = font.render("QUIT? Y/N", True, "white")
        self.title_quit_pos = self.title_quit.get_rect(center=(self.middle_x, self.middle_y))
        self.confirmation = None


    def handle_events(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_y:
                self.confirmation = True
            elif event.key == pygame.K_n:
                self.confirmation = False


    def draw_pause(self):
        self.screen.blit(self.title_quit, self.title_quit_pos)
        return self.confirmation


class HighScores:
    def __init__(self,
            screen, WINDOW_WIDTH, WINDOW_HEIGHT
    ):
        self.screen = screen
        big_font = pygame.font.Font("fonts/police_pacman.ttf", 75)
        self.title_score = big_font.render("HIGH SCORES", True, "yellow")
        self.middle_y = WINDOW_HEIGHT // 2
        self.middle_x = WINDOW_WIDTH // 2
        self.title_score_pos = self.title_score.get_rect(center=(self.middle_x, self.middle_y - 300))
        self.font = pygame.font.Font("fonts/police_pacman.ttf", 25)
        with open("players.json", "r") as file:
            self.players_dict = {}
            self.players_dict = json.load(file)
            self.players = self.players_dict["players"]


    def draw_scores(self):
        self.screen.fill("black")
        self.screen.blit(self.title_score, self.title_score_pos)
        position_text_x = 300
        position_text_y = 600
        sorted_players = sorted(self.players ,key=lambda player: player["score"], reverse=True)
        for player in sorted_players:
            text = f"{player["pseudo"]} : {player["score"]}"
            self.player = self.font.render(text, True, "white")
            self.player_pos = pygame.Vector2(position_text_x, position_text_y)
            self.screen.blit(self.player, self.player_pos)
            position_text_y += 50


    def save_in_json(self, save_player):
        min_score = min(self.players, key=lambda player: player["score"])
        if save_player["score"] > min_score["score"]:
            index = 0
            for index in range(len(self.players)):
                if self.players[index]["score"] == min_score["score"]:
                    self.players[index] = save_player
                    break
            self.players_dict = {"players": self.players}
            with open("players.json", "w") as file:
                json.dump(self.players_dict, file, indent=4)
        else :
            with open("players.json", "w") as file:
                json.dump(self.players_dict, file)


class EndGame:
    def __init__(
            self, screen
    ):
        self.screen = screen
        self.middle_y = settings.WINDOW_HEIGHT // 2
        self.middle_x = settings.WINDOW_WIDTH // 2
        self.font = pygame.font.Font("fonts/police_pacman.ttf", 100)
        self.little_font = pygame.font.Font("fonts/police_pacman.ttf", 50)
        self.game_over = self.font.render("GAME OVER", True, "red")
        self.game_over_pos = self.game_over.get_rect(center=(self.middle_x, self.middle_y - 300))

    
    def no_more_time(self):
        self.screen.fill("black")
        self.screen.blit(self.game_over, self.game_over_pos)
        self.no_time = self.little_font.render("no time's left", True, "grey")
        self.no_time_pos = self.no_time.get_rect(center=(self.middle_x, self.middle_y ))
        self.screen.blit(self.no_time, self.no_time_pos)


    def no_more_lifes(self):
        self.screen.fill("black")
        self.screen.blit(self.game_over, self.game_over_pos)
        self.no_lifes = self.little_font.render("no life's left", True, "grey")
        self.no_lifes_pos = self.no_lifes.get_rect(center=(self.middle_x, self.middle_y ))
        self.screen.blit(self.no_lifes, self.no_lifes_pos)


    def you_did_it(self):
        self.screen.fill("black")
        self.finished = self.little_font.render("GG MATE", True, "yellow")
        self.finished_pos = self.finished.get_rect(center=(self.middle_x, self.middle_y ))
        self.screen.blit(self.finished, self.finished_pos)



class Game:
    def __init__(self,
    ):
        pygame.init()
        pygame.key.set_repeat(500, 50)
        self.width = settings.WINDOW_WIDTH
        self.height = settings.WINDOW_HEIGHT
        self.screen = pygame.display.set_mode((settings.WINDOW_WIDTH, settings.WINDOW_HEIGHT))
        self.playgame = None
        self.input_user = None
        self.high_score = HighScores(self.screen, self.width, self.height)
        self.pause_screen = None
        self.confirmation = None
        self.final_score = 0
        self.clock = pygame.time.Clock()
        self.running = True
        self.state = "menu_screen"
        font = pygame.font.Font("fonts/police_pacman.ttf", 150)
        self.title_pacman = font.render("PAC-MAN", True, "yellow")
        self.middle_y = settings.WINDOW_HEIGHT // 2
        self.middle_x = settings.WINDOW_WIDTH // 2
        self.title_pacman_pos = self.title_pacman.get_rect(center=(self.middle_x, self.middle_y - 300))
        self.play_button = Button("PLAY GAME", (self.middle_x, 600))
        self.score_button = Button("HIGH SCORES", (self.middle_x, 800))
        self.pacman_mode = False
        self.ghost_mode = False
        self.time_start = 300
        self.write_during_the_maze = WriteDuringTheMaze(self.screen)
        self.lifes = 3
        self.cheat_mode = CheatMode()
        self.cheatmode_statu = None
        self.input_user = InputUser(self.width, self.height)
        self.player_pos = None
        self.maze_obj = Maze()
        self.maze = self.maze_obj.maze
        self.end_game = EndGame(self.screen)
        self.pacgum_obj = Pacgum(self.maze)
        self.pacgum_pos, self.super_pacgum_pos = self.pacgum_obj.pacgum_positions()
        self.game_over_timer = 3.0
        self.player = Player(self.player_pos, self.pacman_mode)
        self.ghost = GhostMouvement(self.screen)
        self.level_manager = LevelManager()
        self.loaded_level = settings.ACTUAL_LEVEL
        self.game_mode = GameMode()

        self.dt = self.clock.tick(settings.FPS) / 1000

        self.score = 0

        self.time = None

    def load_level(self):
        self.maze_obj = Maze()
        self.maze = self.maze_obj.maze
        self.pacgum_obj = Pacgum(self.maze)
        self.player = Player(self.player_pos, self.pacman_mode)
        self.ghost = GhostMouvement(self.screen)
        self.pacgum_pos, self.super_pacgum_pos = self.pacgum_obj.pacgum_positions()


    def draw_menu(self):
        self.screen.fill("black")
        self.screen.blit(self.title_pacman, self.title_pacman_pos)
        self.score_button.draw(self.screen)
        self.play_button.draw(self.screen)


    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                if self.state == "menu_screen" and event.key == pygame.K_ESCAPE:
                    self.running = False
                if self.state == "high_score_screen" and event.key == pygame.K_ESCAPE:
                    self.state = "menu_screen"
                # if self.state == "user_input" and event.key == pygame.K_ESCAPE:
                #     self.state = "menu_screen"
                if self.state == "play_game_screen" and event.key == pygame.K_ESCAPE:
                    self.state = "pause_screen"
                    self.pause_screen = PauseScreen(self.screen, self.width, self.height)

            if self.state == "menu_screen":
                if self.play_button.is_clicked(event):
                    self.state = "play_game_screen"
                    # self.playgame = FirstMaze(self.screen)
                elif self.score_button.is_clicked(event):
                    self.state = "high_score_screen"

            if self.state == "user_input":
                self.input_user.handle_events(event)
                if self.input_user.finished:
                    self.username = self.input_user.text_write
                    player = {"pseudo" : f"{self.username}", "score" : self.final_score}
                    self.high_score.save_in_json(player)
                    self.state = "menu_screen"
                    self.confirmation = None


            if self.state == "pause_screen" and self.confirmation == None:
                self.pause_screen.handle_events(event)

            if self.state == "play_game_screen":
                self.player.handle_events(event)
                # self.cheat_mode = CheatMode()
                self.cheat_mode.handle_events(event)


    def play_game(self):
        self.player.move(self.maze_obj, self.dt)
        self.player.update_animation(self.dt)
        self.player_pos = (self.player.maze_x, self.player.maze_y)

        self.ghost.update_ghost(
            self.ghost.ghosts["red"],
            self.player_pos,
            self.maze_obj,
            self.dt
        )
        self.game_mode.update_ghost_respawn(
            self.ghost.ghosts["red"],
            self.dt
        )

        self.ghost.update_ghost(
            self.ghost.ghosts["blue"],
            self.player_pos,
            self.maze_obj,
            self.dt
        )
        self.game_mode.update_ghost_respawn(
            self.ghost.ghosts["blue"],
            self.dt
        )

        self.ghost.update_ghost(
            self.ghost.ghosts["orange"],
            self.player_pos,
            self.maze_obj,
            self.dt
        )
        self.game_mode.update_ghost_respawn(
            self.ghost.ghosts["orange"],
            self.dt
        )

        self.ghost.update_ghost(
            self.ghost.ghosts["pink"],
            self.player_pos,
            self.maze_obj,
            self.dt
        )
        self.game_mode.update_ghost_respawn(
            self.ghost.ghosts["pink"],
            self.dt
        )

        self.game_mode.update_super_mode(
            self.dt,
            self.ghost.ghosts
        )

        if self.player_pos in self.super_pacgum_pos:
            self.game_mode.activate_super_mode(
                self.ghost.ghosts
            )

        if self.cheatmode_statu == True:
            self.game_mode.activate_cheat_mode()

        elif self.cheatmode_statu == False:
            self.game_mode.deactivate_cheat_mode()


        self.pacgum_pos, self.super_pacgum_pos, self.score = self.pacgum_obj.eat_pacgum(
                    self.player_pos,
                    self.pacgum_pos,
                    self.super_pacgum_pos,
                    self.score
                )

        ghost, collided = self.game_mode.check_collision(
            self.player,
            self.ghost.ghosts
        )

        if collided:
            event, ghost = self.game_mode.handle_collision(ghost)

            if event == "ghost_eaten":
                if self.game_mode.eat_ghost(ghost):
                    self.score += settings.GHOST_SCORE
            elif event == "player_hit":
                self.lifes -= 1
                self.player.respawn_pac()
                self.game_mode.all_ghosts_respawn(self.ghost.ghosts)

        self.maze_obj.draw_maze(self.screen)
        self.player.draw(self.screen)
        self.ghost.draw_ghost(
            self.ghost.ghosts["red"]["direction"],
            self.ghost.ghosts["blue"]["direction"],
            self.ghost.ghosts["orange"]["direction"],
            self.ghost.ghosts["pink"]["direction"],
            False,
            self.dt,
            self.game_mode.flashing,
            self.game_mode.flash_white
        )
        self.pacgum_obj.draw_pacgum(
            self.screen,
            self.pacgum_pos,
            self.super_pacgum_pos
        )
        self.write_during_the_maze.draw_score(self.score)
        # settings.ACTUAL_TIMES = 
        self.write_during_the_maze.draw_time(self.dt, settings.ACTUAL_TIMES, pause_state=False)
        self.write_during_the_maze.draw_lifes(self.lifes)
        self.write_during_the_maze.draw_level()
        # self.level_mode, self.ghost_mode, self.pacman_mode = self.cheat_mode.cheat_activate()
        self.cheatmode_statu = self.cheat_mode.cheat_activate()

        if settings.ACTUAL_TIMES<= 0:
            print("time's done")
            self.state = "no_more_time_screen"

        if self.lifes == 0:
            self.state = "no_more_life_screen"

        if not self.pacgum_pos and not self.super_pacgum_pos:
            self.state = "level_finished"
        


    def run(self) -> None:
        while self.running:
            self.dt = self.clock.tick(settings.FPS) / 1000
            self.handle_events()
            self.screen.fill("black")
            if self.state == "menu_screen":
                self.draw_menu()
            elif self.state == "high_score_screen":
                self.high_score.draw_scores()
            elif self.state == "user_input":
                self.input_user.draw_play_game(self.screen)
            elif self.state == "play_game_screen":
                self.play_game()
                # self.player.move(self.maze_obj, self.dt)
                # self.player.update_animation(self.dt)
                # self.player_pos = (self.player.maze_x, self.player.maze_y)

                # self.ghost.update_ghost(
                #     self.ghost.ghosts["red"],
                #     self.player_pos,
                #     self.maze_obj,
                #     self.dt
                # )
                # self.game_mode.update_ghost_respawn(
                #     self.ghost.ghosts["red"],
                #     self.dt
                # )

                # self.ghost.update_ghost(
                #     self.ghost.ghosts["blue"],
                #     self.player_pos,
                #     self.maze_obj,
                #     self.dt
                # )
                # self.game_mode.update_ghost_respawn(
                #     self.ghost.ghosts["blue"],
                #     self.dt
                # )

                # self.ghost.update_ghost(
                #     self.ghost.ghosts["orange"],
                #     self.player_pos,
                #     self.maze_obj,
                #     self.dt
                # )
                # self.game_mode.update_ghost_respawn(
                #     self.ghost.ghosts["orange"],
                #     self.dt
                # )

                # self.ghost.update_ghost(
                #     self.ghost.ghosts["pink"],
                #     self.player_pos,
                #     self.maze_obj,
                #     self.dt
                # )
                # self.game_mode.update_ghost_respawn(
                #     self.ghost.ghosts["pink"],
                #     self.dt
                # )

                # self.game_mode.update_super_mode(
                #     self.dt,
                #     self.ghost.ghosts
                # )

                # if self.player_pos in self.super_pacgum_pos:
                #     self.game_mode.activate_super_mode(
                #         self.ghost.ghosts
                #     )

                # if self.cheatmode_statu == True:
                #     self.game_mode.activate_cheat_mode()

                # elif self.cheatmode_statu == False:
                #     self.game_mode.deactivate_cheat_mode()


                # self.pacgum_pos, self.super_pacgum_pos, self.score = self.pacgum_obj.eat_pacgum(
                #             self.player_pos,
                #             self.pacgum_pos,
                #             self.super_pacgum_pos,
                #             self.score
                #         )

                # ghost, collided = self.game_mode.check_collision(
                #     self.player,
                #     self.ghost.ghosts
                # )

                # if collided:
                #     event, ghost = self.game_mode.handle_collision(ghost)

                #     if event == "ghost_eaten":
                #         if self.game_mode.eat_ghost(ghost):
                #             self.score += settings.GHOST_SCORE
                #     elif event == "player_hit":
                #         self.lifes -= 1
                #         self.player.respawn_pac()
                #         self.game_mode.all_ghosts_respawn(self.ghost.ghosts)

                # self.maze_obj.draw_maze(self.screen)
                # self.player.draw(self.screen)
                # self.ghost.draw_ghost(
                #     self.ghost.ghosts["red"]["direction"],
                #     self.ghost.ghosts["blue"]["direction"],
                #     self.ghost.ghosts["orange"]["direction"],
                #     self.ghost.ghosts["pink"]["direction"],
                #     False,
                #     self.dt,
                #     self.game_mode.flashing,
                #     self.game_mode.flash_white
                # )
                # self.pacgum_obj.draw_pacgum(
                #     self.screen,
                #     self.pacgum_pos,
                #     self.super_pacgum_pos
                # )
                # self.write_during_the_maze.draw_score(self.score)
                # self.time = self.write_during_the_maze.draw_time(self.dt, self.time_start, pause_state=False)
                # self.write_during_the_maze.draw_lifes(self.lifes)
                # self.write_during_the_maze.draw_level()
                # # self.level_mode, self.ghost_mode, self.pacman_mode = self.cheat_mode.cheat_activate()
                # self.cheatmode_statu = self.cheat_mode.cheat_activate()

                # if self.time <= 0:
                #     print("time's done")
                #     self.state = "no_more_time_screen"

                # if self.lifes == 0:
                #     self.state = "no_more_life_screen"

                # if not self.pacgum_pos and not self.super_pacgum_pos:
                #     self.state = "level_finished"


            elif self.state == "pause_screen":
                # self.playgame.maze_limite(pause_state=True)
                self.maze_obj.draw_maze(self.screen)
                self.player.draw(self.screen)
                self.write_during_the_maze.draw_score(self.score)
                self.time = self.write_during_the_maze.draw_time(self.dt, self.time_start, pause_state=True)
                self.write_during_the_maze.draw_lifes(self.lifes)
                self.write_during_the_maze.draw_level()

                self.ghost.draw_ghost(
                    self.ghost.ghosts["red"]["direction"],
                    self.ghost.ghosts["blue"]["direction"],
                    self.ghost.ghosts["orange"]["direction"],
                    self.ghost.ghosts["pink"]["direction"],
                    False,
                    self.dt
                )
        
                self.pacgum_obj.draw_pacgum(
                    self.screen,
                    self.pacgum_pos,
                    self.super_pacgum_pos
                )
                overlay = pygame.Surface((self.width, self.height))
                overlay.fill((0, 0, 0))
                overlay.set_alpha(150)
                self.screen.blit(overlay, (0, 0))
                self.confirmation = self.pause_screen.draw_pause()
                if self.confirmation == True:
                    self.final_score = self.score
                    self.state = "user_input"
                    self.pause_state = False
                elif self.confirmation == False:
                    self.state = "play_game_screen"
                    self.pause_state = False

            elif self.state == "no_more_life_screen":
                self.end_game.no_more_lifes()
                self.game_over_timer -= self.dt
                self.final_score = self.score
                if self.game_over_timer <= 0:
                    self.state = "user_input"

            elif self.state == "no_more_time_screen":
                self.end_game.no_more_time()
                self.game_over_timer -= self.dt
                self.final_score = self.score
                if self.game_over_timer <= 0:
                    self.state = "user_input"

            elif self.state == "level_finished":
                if settings.ACTUAL_LEVEL <= 9:
                    self.level_manager.level_manager()
                    self.load_level()
                    self.state = "play_game_screen"
                elif settings.ACTUAL_LEVEL == 10:
                    self.state = "game_finished"
            

            elif self.state == "game_finished":
                self.end_game.you_did_it()
                self.game_over_timer -= self.dt
                self.final_score = self.score
                if self.game_over_timer <= 0:
                    self.state = "user_input"

            if settings.ACTUAL_LEVEL != self.loaded_level:
                
                if settings.ACTUAL_LEVEL <= 10:
                    if settings.ACTUAL_LEVEL == 1:
                        settings.MAZE_SEED = 44
                    elif settings.ACTUAL_LEVEL >= 2 and settings.ACTUAL_LEVEL <= 10:
                        settings.MAZE_SEED = random.randint(1, 1000)
                    self.load_level()
                    self.loaded_level = settings.ACTUAL_LEVEL
                    self.state = "play_game_screen"
                elif settings.ACTUAL_LEVEL > 10:
                    self.state = "game_finished"
            pygame.display.flip()
        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()

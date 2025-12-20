import game_engine
import pygame
images_path = "sprite/"
block_size = (50, 50)

blck = pygame.Surface(block_size, pygame.SRCALPHA)
blck.fill((10, 10, 10, 128))
pictures = {"computer1": pygame.image.load(images_path + "computer/computer.png"),
            "computer2": pygame.image.load(images_path + "computer/computer1.png"),
            "computer3": pygame.image.load(images_path + "computer/computer2.png"),
            "computer4": pygame.image.load(images_path + "computer/angry_computer.png"),
            "pixel": pygame.image.load(images_path + "pixel.png"),
            "diamond": pygame.image.load(images_path + "items/diamond.png"),
            "block": blck}
animations = {
    "computer_walking_animation": [1, 0, 2, 0]
}
def get_first_free(name: str, in_dict: game_engine.Dict[str, game_engine.Game_object]):
    new_name = name
    a = 0
    while new_name in in_dict:
        new_name = name + str(a)
        a += 1
    return new_name

def computer_func(c: game_engine.Game_object, pressed: game_engine.pygame.key.ScancodeWrapper,
                  mouse: game_engine.Tuple[int, int]):
    w, a, s, d = pressed[game_engine.K_w], pressed[game_engine.K_a], pressed[game_engine.K_s], pressed[game_engine.K_d]
    if w:
        c.velocity[1] = -c.data["speed"]
    if a:
        c.velocity[0] = -c.data["speed"]
    if s:
        c.velocity[1] = c.data["speed"]
    if d:
        c.velocity[0] = c.data["speed"]
    if ((d or s or a or w)
            and c.curr_animating == -1):
        c.play_animation(True, 0)
    if not (a or s or d or w):
        c.stop_animation()
    if not (a or d):
        c.velocity[0] = 0
    if not (w or s):
        c.velocity[1] = 0
    if c.related_game.triggered_with("computer", "collectables"):
        c.related_game.delete_game_object("collectables")

def on_click_button(c: game_engine.Game_object):
    game.end()

def on_hover(c: game_engine.Game_object):
    cen = c.rect.center
    c.related_game.scale_button("test_b", (95, 45), True)
    c.rect.center = cen

def on_unhover(c: game_engine.Game_object):
    cen = c.rect.center
    c.related_game.scale_button("test_b", (100, 50), True)
    c.rect.center = cen

def mouse_system(c: game_engine.Game_object, pressed: game_engine.pygame.key.ScancodeWrapper,
                  mouse: game_engine.Tuple[int, int]):
    converted = ((mouse[0]//block_size[0])*block_size[0], (mouse[1]//block_size[1])*block_size[1])
    game.buttons["block_hover"].rect.topleft = converted

def place(c: game_engine.Game_object):
    name = "block" + str(c.rect.x) + "/" + str(c.rect.y)
    if not(name in game.game_objects):
        game.add_object(name, c.rect.x, c.rect.y, ["pixel"])
        game.scale_object(name, block_size)

game = game_engine.Game(800, 800, 60, "Test", textures=pictures, animations=animations,
                        background_color="white")
game.debug_mode = True
game.add_object("mouse_system", 0, 0, ["pixel"], can_collide=False)
game.add_button("block_hover", 0, 0, ["block", "block"], place)
game.bind_script("mouse_system", mouse_system)
game.add_object("collectables", 400, 400, ["diamond"], can_trigger=True,
                trigger_rect_haborits=(395, 395, 110, 110))
game.add_object("computer", 1, 1, ["computer1", "computer2", "computer3", "computer4"],
                using_animations=["computer_walking_animation"])
game.add_button("test_b", 100, 0, ["pixel"], on_click_button,
                on_hover, on_unhover)
game.scale_button("test_b", (100, 50))
game.game_objects["computer"].data["speed"] = 5
game.scale_object("collectables", (100, 100))
game.scale_object("computer", (50, 50))
game.bind_script("computer", computer_func)
game.start()

game2 = game_engine.Game(800, 800, 60, "Test", textures=pictures, animations=animations,
                        background_color="white")
game2.debug_mode = True
game2.add_object("computer", 50, 50, ["computer1", "computer2", "computer3", "computer4"],
                using_animations=["computer_walking_animation"])
game2.add_button("test_b", 100, 0, ["pixel"], on_click_button,
                on_hover, on_unhover)
game2.scale_button("test_b", (100, 50))
game2.game_objects["computer"].data["speed"] = 5
game2.scale_object("computer", (50, 50))
game2.bind_script("computer", computer_func)
game2.start()

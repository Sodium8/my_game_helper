import game_engine
import pygame
images_path = "sprite/"
pictures = {"computer1": pygame.image.load(images_path + "computer/computer.png"),
            "computer2": pygame.image.load(images_path + "computer/computer1.png"),
            "computer3": pygame.image.load(images_path + "computer/computer2.png"),
            "computer4": pygame.image.load(images_path + "computer/angry_computer.png"),
            "pixel": pygame.image.load(images_path + "pixel.png"),
            "diamond": pygame.image.load(images_path + "items/diamond.png")}
animations = {
    "computer_walking_animation": [1, 0, 2, 0]
}
def computer_func(c: game_engine.Game_object, pressed: game_engine.pygame.key.ScancodeWrapper):
    if pressed[game_engine.K_w]:
        c.rect.y -= c.data["speed"]
        if c.related_game.collided_with("computer"):
            c.rect.y += c.data["speed"]
    if pressed[game_engine.K_a]:
        c.rect.x -= c.data["speed"]
        if c.related_game.collided_with("computer"):
            c.rect.x += c.data["speed"]
    if pressed[game_engine.K_s]:
        c.rect.y += c.data["speed"]
        if c.related_game.collided_with("computer"):
            c.rect.y -= c.data["speed"]
    if pressed[game_engine.K_d]:
        c.rect.x += c.data["speed"]
        if c.related_game.collided_with("computer"):
            c.rect.x -= c.data["speed"]
    if ((pressed[game_engine.K_d] or pressed[game_engine.K_s] or pressed[game_engine.K_a] or pressed[game_engine.K_w])
            and c.curr_animating == -1):
        c.play_animation(True, 0)
    if not (pressed[game_engine.K_d] or pressed[game_engine.K_s] or pressed[game_engine.K_a] or pressed[game_engine.K_w]):
        c.stop_animation()
    if c.related_game.triggered_with("computer", "collectables"):
        c.related_game.delete_game_object("collectables")

def on_click_button(c: game_engine.Game_object):
    game.delete_button("test_b")

def on_hover(c: game_engine.Game_object):
    cen = c.rect.center
    c.related_game.scale_button("test_b", (95, 45), True)
    c.rect.center = cen

def on_unhover(c: game_engine.Game_object):
    cen = c.rect.center
    c.related_game.scale_button("test_b", (100, 50), True)
    c.rect.center = cen

game = game_engine.Game(800, 800, 60, "Test", textures=pictures, animations=animations,
                        background_color="white")
game.add_object("collectables", 400, 400, ["diamond"], can_trigger=True,
                trigger_rect_haborits=(395, 395, 110, 110))
game.add_object("computer", 1, 1, ["computer1", "computer2", "computer3", "computer4"],
                using_animations=["computer_walking_animation"])
game.add_button("test_b", 100, 0, ["pixel", "pixel"], on_click_button,
                on_hover, on_unhover)
game.scale_button("test_b", (100, 50))
game.game_objects["computer"].data["speed"] = 5
game.scale_object("collectables", (100, 100))
game.scale_object("computer", (50, 50))
game.bind_script("computer", computer_func)
game.start()

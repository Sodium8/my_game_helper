import game_engine
from source import block_size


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
    return None or mouse


def on_click_button(c: game_engine.Game_object, button: int):
    if button == 1:
        c.related_game.end()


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
    converted = ((mouse[0] // block_size[0]) * block_size[0], (mouse[1] // block_size[1]) * block_size[1])
    c.related_game.buttons["block_hover"].rect.topleft = converted
    return None or pressed


def place(c: game_engine.Game_object, button: int):
    if button == 1:
        name = "block" + str(c.rect.x) + "/" + str(c.rect.y)
        if not (name in c.related_game.game_objects):
            c.related_game.add_object(name, c.rect.x, c.rect.y, ["pixel"])
            c.related_game.scale_object(name, block_size)
    elif button == 3:
        name = "block" + str(c.rect.x) + "/" + str(c.rect.y)
        if name in c.related_game.game_objects:
            c.related_game.delete_game_object(name)

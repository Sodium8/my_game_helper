import game_engine
from GameObject_scripts import computer_func, on_hover, on_unhover, on_click_button, mouse_system, place
from source import pictures, animations

w, h = 800, 600
game = game_engine.Game(w, h, 60, "Test", textures=pictures, animations=animations,
                        background_color="white")
game.debug_mode = True
game.add_object("wall1", 0, -20, ["pixel"])
game.scale_object("wall1", (w, 20))
game.add_object("wall2", -20, 0, ["pixel"])
game.scale_object("wall2", (20, h))
game.add_object("wall3", w, 0, ["pixel"])
game.scale_object("wall3", (20, h))
game.add_object("wall4", 0, h, ["pixel"])
game.scale_object("wall4", (w, 20))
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
game2 = game_engine.Game(w, h, 60, "Test", textures=pictures, animations=animations,
                         background_color="white")
game2.add_object("wall1", 0, -20, ["pixel"])
game2.scale_object("wall1", (w, 20))
game2.add_object("wall2", -20, 0, ["pixel"])
game2.scale_object("wall2", (20, h))
game2.add_object("wall3", w, 0, ["pixel"])
game2.scale_object("wall3", (20, h))
game2.add_object("wall4", 0, h, ["pixel"])
game2.scale_object("wall4", (w, 20))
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

import pygame
from useless import keyboradPlus
from pygame.locals import *
import sys
from typing import Dict, Optional, List, Tuple, Callable
KK = {K_w: keyboradPlus.TextSpace}
Sod_icon = pygame.image.load("sprite/items/diamond.png")


def def_click_hover(c):
    c.image = c.sprites[1]


def def_click_unhover(c):
    c.image = c.sprites[0]


class Game_object(pygame.sprite.Sprite):
    def __init__(self, game, name: str, sprites: List[pygame.Surface],
                 x: int, y: int, can_collide=True, GO_animations=None, can_trigger=False, trigger_rect_hab=None):
        pygame.sprite.Sprite.__init__(self)
        if trigger_rect_hab is None:
            trigger_rect_hab = [0, 0, 0, 0]
        self.related_game: Game = game
        self.sprites = sprites
        self.name = name
        self.image = sprites[0]
        self.rect: pygame.rect.Rect = self.image.get_rect()
        self.can_trigger = can_trigger
        self.Trigger_rect = pygame.Rect(trigger_rect_hab[0], trigger_rect_hab[1], trigger_rect_hab[2],
                                        trigger_rect_hab[3])
        self.rect.x = x
        self.rect.y = y
        self.velocity = [0, 0]
        self.curr_animating = -1
        self.animation_data = {
            "last_ticks": 0,
            "sprite_index": 0,
            "animation_div": 10
        }
        self.animations = GO_animations
        self.repeating_animation = False
        self.can_collide = can_collide
        self.tick_function = None
        self.data = {}

    def play_animation(self, repeat, index):
        self.curr_animating = index
        self.repeating_animation = repeat
        self.animation_data["last_ticks"] = 0
        self.animation_data["sprite_index"] = 0

    def stop_animation(self):
        self.curr_animating = -1

    def velocity_calculating(self):
        if self.velocity[0] > 0:
            for i in range(self.velocity[0]):
                self.rect.x += 1
                if self.related_game.collided_with(self.name):
                    self.rect.x -= 1
                    break
        elif self.velocity[0] < 0:
            for i in range(-self.velocity[0]):
                self.rect.x -= 1
                if self.related_game.collided_with(self.name):
                    self.rect.x += 1
                    break
        if self.velocity[1] > 0:
            for i in range(self.velocity[1]):
                self.rect.y += 1
                if self.related_game.collided_with(self.name):
                    self.rect.y -= 1
                    break
        elif self.velocity[1] < 0:
            for i in range(-self.velocity[1]):
                self.rect.y -= 1
                if self.related_game.collided_with(self.name):
                    self.rect.y += 1
                    break

    def every_tick(self):
        self.velocity_calculating()
        if self.curr_animating != -1:
            playing_anim = self.animations[self.curr_animating]
            self.animation_data["last_ticks"] += 1
            if self.animation_data["last_ticks"] >= self.animation_data["animation_div"]:
                self.animation_data["sprite_index"] += 1
                if self.animation_data["sprite_index"] >= len(self.animations[self.curr_animating]):
                    self.animation_data["sprite_index"] = 0
                self.animation_data["last_ticks"] = 0
            current_sprite = self.animation_data["sprite_index"]
            self.image = self.sprites[playing_anim[current_sprite]]
        else:
            self.image = self.sprites[0]
        if self.tick_function is not None:
            self.tick_function(self, pygame.key.get_pressed(), pygame.mouse.get_pos())

    def set_function(self, func):
        self.tick_function = func


class Buttons(Game_object):
    def __init__(self, game, name, sprites: Tuple[pygame.Surface, pygame.Surface] | List[pygame.Surface],
                 x: int, y: int, on_click: Callable[[Game_object, int], None],
                 on_hover: Callable[[Game_object], None] = def_click_hover,
                 on_unhover: Callable[[Game_object], None] = def_click_unhover):
        self.focus = False
        self.on_hover = on_hover
        self.on_unhover = on_unhover
        self.on_click = on_click
        super().__init__(game, name, sprites, x, y, False, None, False)


class Game:
    def __init__(self, W: int, H: int, fps: int = 60, caption: str = "Sodium engine", icon: pygame.Surface = Sod_icon,
                 textures: Optional[Dict[str, pygame.Surface]] = None,
                 animations: Optional[Dict[str, List[int]]] = None,
                 background_color: str | Tuple[int, int, int] = "black"):
        pygame.init()
        self.W = W
        self.H = H
        self.to_delete_on_frame = []
        self.to_delete_on_frame_b = []
        self.background_color = background_color
        self.debug_mode: bool = False
        self.screen = pygame.display.set_mode((W, H))
        pygame.display.set_caption(caption)
        pygame.display.set_icon(icon)
        self.textures = textures
        self.animations = animations
        self.fps = fps
        self.running = True
        self.clock = pygame.time.Clock()
        self.buttons: Dict[str, Buttons] = {}
        self.game_objects: Dict[str, Game_object] = {}

    def add_button(self, name: str, x: int, y: int, using_images: List[str],
                   on_click: Callable[[Game_object, int], None],
                   on_hover: Callable[[Game_object], None] = def_click_hover,
                   on_unhover: Callable[[Game_object], None] = def_click_unhover):
        sprites = []
        for i in using_images:
            if i in self.textures:
                sprites.append(self.textures[i].copy())
            else:
                print(f"Texture {i} does not exist")
                sys.exit()

        obj = Buttons(self, name, sprites, x, y, on_click, on_hover, on_unhover)
        dictt = {name: obj}
        self.buttons.update(dictt)
        if self.debug_mode:
            print(f"Added {name} button.")

    def add_object(self, name: str, x: int, y: int, using_images: List[str],
                   using_animations=None, can_collide: bool = True, can_trigger: bool = False,
                   trigger_rect_haborits: Tuple[int, int, int, int] = None):
        if using_animations is None:
            using_animations = []
        sprites = []
        for i in using_images:
            if i in self.textures:
                sprites.append(self.textures[i].copy())
            else:
                print(f"Texture {i} does not exist")
                sys.exit()
        anims = []
        for i in using_animations:
            if i in self.animations:
                anims.append(self.animations[i])
            else:
                print(f"Animation {i} does not exist")
                sys.exit()

        obj = Game_object(self, name, sprites, x, y, can_collide, anims, can_trigger, trigger_rect_haborits)
        dictt = {name: obj}
        self.game_objects.update(dictt)
        if self.debug_mode:
            print(f"Added {name} object.")

    def delete_game_object(self, name: str):
        if name in self.game_objects:
            self.to_delete_on_frame.append(name)
        else:
            print(f"Game object {name} does not exist for deleting")
            sys.exit()
        if self.debug_mode:
            print(f"Deleted {name} object.")

    def delete_button(self, name: str):
        if name in self.buttons:
            self.to_delete_on_frame_b.append(name)
        else:
            print(f"Button {name} does not exist for deleting")
            sys.exit()
        if self.debug_mode:
            print(f"Deleted {name} button.")

    def scale_object(self, name: str, size: Tuple[int, int]):
        if name in self.game_objects:
            obj = self.game_objects[name]
        else:
            print(f"Game object {name} does not exist for scaling")
            sys.exit()
        for i in range(len(obj.sprites)):
            obj.sprites[i] = pygame.transform.scale(obj.sprites[i], size)
        obj.rect.size = size

    def scale_button(self, name: str, size: Tuple[int, int], scale_rect=True):
        if name in self.buttons:
            obj = self.buttons[name]
        else:
            print(f"Button {name} does not exist for scaling")
            sys.exit()
        for i in range(len(obj.sprites)):
            obj.sprites[i] = pygame.transform.scale(obj.sprites[i], size)
        obj.image = obj.sprites[0]
        if scale_rect:
            obj.rect.size = size

    def collided_with(self, obj1: str, obj2: str = None):
        if obj2 is None:
            for o in self.game_objects:
                if (self.game_objects[obj1].rect.colliderect(self.game_objects[o].rect)
                        and self.game_objects[o].can_collide and self.game_objects[o] != self.game_objects[obj1]):
                    return True
            return False
        elif obj2 in self.game_objects:
            return self.game_objects[obj1].rect.colliderect(self.game_objects[obj2].rect) and self.game_objects[
                obj2].can_collide

    def triggered_with(self, obj: str, obj2: str):
        if obj2 in self.game_objects:
            return self.game_objects[obj].rect.colliderect(self.game_objects[obj2].Trigger_rect) and self.game_objects[
                obj2].can_trigger

    def bind_script(self, name: str,
                    script: Callable[[Game_object, pygame.key.ScancodeWrapper, Tuple[int, int]], None]):
        if name in self.game_objects:
            self.game_objects[name].set_function(script)
        else:
            print(f"Game object {name} does not exist for binding")
            sys.exit()
        if self.debug_mode:
            print(f"Bound script on {name}")

    def update(self):
        for i in self.game_objects:
            self.game_objects[i].every_tick()
        for i in self.buttons:
            if self.buttons[i].rect.collidepoint(pygame.mouse.get_pos()):
                self.buttons[i].focus = True
                self.buttons[i].on_hover(self.buttons[i])
            else:
                self.buttons[i].focus = False
                self.buttons[i].on_unhover(self.buttons[i])
        for i in self.to_delete_on_frame:
            self.game_objects.pop(i)
        for i in self.to_delete_on_frame_b:
            self.buttons.pop(i)
        self.to_delete_on_frame = []
        self.to_delete_on_frame_b = []

    def render(self):
        self.screen.fill(self.background_color)
        for i in self.game_objects:
            self.screen.blit(self.game_objects[i].image, self.game_objects[i].rect)
        for i in self.buttons:
            self.screen.blit(self.buttons[i].image, self.buttons[i].rect)

    def start(self):
        while self.running:
            self.clock.tick(self.fps)
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                if e.type == pygame.MOUSEBUTTONDOWN:
                    for i in self.buttons:
                        if self.buttons[i].focus:
                            self.buttons[i].on_click(self.buttons[i], e.button)
            self.update()
            self.render()
            pygame.display.update()

    def end(self):
        self.running = False

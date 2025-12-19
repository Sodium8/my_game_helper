import pygame
from MainGame import keyboradPlus
import time

WIDTH, HEIGHT = 800, 800

BG_COLOR = "black"

pygame.init()
pygame.display.set_caption('Keyboard')
images_path = "../sprite/"
pictures = {"computer": [pygame.image.load(images_path + "computer/computer.png"),
                         pygame.image.load(images_path + "computer/computer1.png"),
                         pygame.image.load(images_path + "computer/computer2.png"),
                         pygame.image.load(images_path + "computer/angry_computer.png")],
            "pixel": [pygame.image.load(images_path + "pixel.png")],
            "diamond": [pygame.image.load(images_path + "items/diamond.png")]}
animations = {
    "computer_walking_animation": [1, 0, 2, 0]
}


def size_picture(name, size):
    global pictures
    pictures[name] = [pygame.transform.scale(pic, size) for pic in pictures[name]]


def sized_picture(name, size):
    global pictures
    return [pygame.transform.scale(pic, size) for pic in pictures[name]]


size_picture("computer", (WIDTH / 5, HEIGHT / 2.5))
pictures["wallHor"] = sized_picture("pixel", (WIDTH, 20))
pictures["wallVer"] = sized_picture("pixel", (20, HEIGHT))
size_picture("diamond", (WIDTH / 8, HEIGHT / 8))
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
fps = 60


class Game_object(pygame.sprite.Sprite):
    def __init__(self, sprites, x, y, can_collide=True, GO_animations=None, can_trigger=False, trigger_rect_hab=None):
        pygame.sprite.Sprite.__init__(self)
        if trigger_rect_hab is None:
            trigger_rect_hab = [0, 0, 0, 0]
        self.sprites = sprites
        self.DeleteOnNextFrame = False
        self.image = sprites[0]
        self.rect = self.image.get_rect()
        self.can_trigger = can_trigger
        self.Trigger_rect = pygame.Rect(trigger_rect_hab[0], trigger_rect_hab[1], trigger_rect_hab[2],
                                        trigger_rect_hab[3])
        self.rect.x = x
        self.rect.y = y
        self.curr_animating = -1
        self.animation_data = {
            "last_ticks": 0,
            "sprite_index": 0,
            "animation_div": 10
        }
        self.animations = GO_animations
        self.repeating_animation = False
        self.can_collide = can_collide
        self.arguments = []
        self.tick_function = lambda arg: None
        self.data = {}

    def play_animation(self, repeat, index):
        self.curr_animating = index
        self.repeating_animation = repeat
        self.animation_data["last_ticks"] = 0
        self.animation_data["sprite_index"] = 0

    def stop_animation(self):
        self.curr_animating = -1

    def every_tick(self):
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
        self.tick_function(self.arguments)

    def set_function(self, func):
        self.tick_function = func


game_objects = {}


def del_game_object(name):
    global game_objects, objects
    objects.remove(game_objects[name])
    game_objects[name].DeleteOnNextFrame = True


def create_game_object(name, sprites, x, y, GO_animations=None, can_collide=True, can_trigger=False,
                       trigger_rect_hab=None):
    global game_objects
    GO = Game_object(sprites, x, y, can_collide=can_collide, GO_animations=GO_animations, can_trigger=can_trigger,
                     trigger_rect_hab=trigger_rect_hab)
    game_objects[name] = GO
    objects.add(game_objects[name])


def collided_with(obj: str, obj2: str = None):
    if obj2 is None:
        for o in game_objects:
            if (game_objects[obj].rect.colliderect(game_objects[o].rect)
                    and game_objects[o].can_collide and game_objects[o] != game_objects[obj]):
                return True
        return False
    elif obj2 in game_objects:
        return game_objects[obj].rect.colliderect(game_objects[obj2].rect) and game_objects[obj2].can_collide


def triggered_with(obj: str, obj2: str):
    if obj2 in game_objects:
        return game_objects[obj].rect.colliderect(game_objects[obj2].Trigger_rect) and game_objects[obj2].can_trigger


def draw(surface):
    surface.fill("grey")
    objects.update()
    objects.draw(surface)
    font = pygame.font.Font(None, WIDTH//16)
    nickname_space.draw(surface, font, "black", "white")
    for o in game_objects:
        game_objects[o].every_tick()
    objs_copy = game_objects.copy()
    for o in objs_copy:
        if game_objects[o].DeleteOnNextFrame:
            game_objects.pop(o)


objects = pygame.sprite.Group()
nickname_space = keyboradPlus.TextSpace([20, 20, WIDTH / 3, HEIGHT / 20], 10)
nickname_space.do_draw = False
nickname_space.KeyChecker.IsEntering = False
nickname_space.works = False
create_game_object("computer", pictures["computer"], 10, 10, GO_animations=[animations["computer_walking_animation"]])
collectables_offset = (WIDTH + HEIGHT) / 200 + (WIDTH + HEIGHT) / 200
create_game_object("collectables", pictures["diamond"], WIDTH / 2, HEIGHT / 2, can_trigger=True,
                   trigger_rect_hab=[WIDTH / 2 - collectables_offset, HEIGHT / 2 - collectables_offset,
                                     WIDTH / 5 + collectables_offset * 2, HEIGHT / 2.5 + collectables_offset * 2])
create_game_object("wallHor1", pictures["wallHor"], 0, -20)
create_game_object("wallHor2", pictures["wallHor"], 0, HEIGHT)
create_game_object("wallVer1", pictures["wallVer"], -20, 0)
create_game_object("wallVer2", pictures["wallVer"], WIDTH, 0)


def computer_func(args):
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        game_objects["computer"].rect.y -= game_objects["computer"].data["speed"]
        if collided_with("computer"):
            game_objects["computer"].rect.y += game_objects["computer"].data["speed"]
    if keys[pygame.K_a]:
        game_objects["computer"].rect.x -= game_objects["computer"].data["speed"]
        if collided_with("computer"):
            game_objects["computer"].rect.x += game_objects["computer"].data["speed"]
    if keys[pygame.K_s]:
        game_objects["computer"].rect.y += game_objects["computer"].data["speed"]
        if collided_with("computer"):
            game_objects["computer"].rect.y -= game_objects["computer"].data["speed"]
    if keys[pygame.K_d]:
        game_objects["computer"].rect.x += game_objects["computer"].data["speed"]
        if collided_with("computer"):
            game_objects["computer"].rect.x -= game_objects["computer"].data["speed"]
    if ((keys[pygame.K_d] or keys[pygame.K_s] or keys[pygame.K_a] or keys[pygame.K_w])
            and game_objects["computer"].curr_animating == -1):
        game_objects["computer"].play_animation(True, 0)
    if not (keys[pygame.K_d] or keys[pygame.K_s] or keys[pygame.K_a] or keys[pygame.K_w]):
        game_objects["computer"].stop_animation()
    if triggered_with("computer", "collectables"):
        del_game_object("collectables")
        nickname_space.works = True
        nickname_space.do_draw = True


game_objects["computer"].set_function(computer_func)
game_objects["computer"].data["speed"] = (WIDTH + HEIGHT) / 2 / 100
running = True
while running:
    dt = clock.tick(fps)
    nickname_space.tick()
    for event in pygame.event.get():
        nickname_space.event_tick(event)
        if event.type == pygame.QUIT:
            game_objects["computer"].image = pictures["computer"][3]
            draw(screen)
            pygame.display.update()
            time.sleep(1)
            running = False
    if running:
        draw(screen)
        pygame.display.update()

pygame.quit()

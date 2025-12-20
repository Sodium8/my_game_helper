import pygame
block_size = (25, 25)
images_path = "sprite/"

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

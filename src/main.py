import pygame

from core.config import construct_config
from engines.window import Window

configuration = construct_config()

if configuration == None:
    raise ValueError("An error occured.")

pygame.init()

window = Window(configuration.window)
import pygame
import time
import  random 

pygame.init()
WIDTH, HEIGHT = 720, 480
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("britishtown")
read_file = open('britishtown.txt', 'r')
#! /usr/bin/env python3
"""A bouncing text label"""
import pygame

size = width, height = 1024, 768
speed = [3, 2]
bg_color = (0, 0, 0)
fps = 60

running = True
screen = None
font = None
text_surface = None
text_width, text_height = 0, 0
text_x, text_y = 0, 0
fps_clock = None


def init():
    global screen, font, text_surface, text_width, text_height, fps_clock

    pygame.init()
    screen = pygame.display.set_mode(size)
    font = pygame.font.Font(None, 36)
    text_surface = font.render("I'm text (._.)", True, (255, 255, 255))
    text_width = text_surface.get_width()
    text_height = text_surface.get_height()
    fps_clock = pygame.time.Clock()


def process_input():
    global running

    event_list = pygame.event.get()
    for event in event_list:
        match event.type:
            case pygame.QUIT:
                running = False
            case pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
        pass
    pass


def logo_slide_and_bounce():
    global text_x, text_y, text_width, text_height, speed

    text_x += speed[0]
    text_y += speed[1]

    if text_x < 0 or text_x + text_width > width:
        speed[0] *= -1
    if text_y < 0 or text_y + text_height > height:
        speed[1] *= -1


def render():
    screen.fill(bg_color)
    screen.blit(text_surface, (text_x, text_y))
    pygame.display.flip()


def main():
    init()
    while running:
        process_input()
        logo_slide_and_bounce()
        render()
        fps_clock.tick(fps)


if __name__ == "__main__":
    main()

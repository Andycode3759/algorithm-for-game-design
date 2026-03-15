#! /usr/bin/env python3
'''A bouncing logo'''
import pygame

size = width, height = 1024, 768
speed = [3, 2]
bg_color = (0, 0, 0)
fps = 60

running = True
screen = None
logo = None
logo_width, logo_height = 0, 0
logo_x, logo_y = 0, 0
fps_clock = None


def init():
    global screen, logo, logo_width, logo_height, fps_clock

    pygame.init()
    screen = pygame.display.set_mode(size)
    logo = pygame.image.load("pygame_tiny.png")
    logo_width, logo_height = logo.get_size()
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
    global logo_x, logo_y, speed

    logo_x += speed[0]
    logo_y += speed[1]

    if logo_x < 0 or logo_x + logo_width > width:
        speed[0] *= -1
    if logo_y < 0 or logo_y + logo_height > height:
        speed[1] *= -1


def render():
    screen.fill(bg_color)
    screen.blit(logo, (logo_x, logo_y))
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

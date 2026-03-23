#! /usr/bin/env python3
"""Play a simple drop game"""
import random
import pygame
import pygame.locals
import pygame.time

WINDOW_WIDTH = 400
WINDOW_HEIGHT = 600

running = True
clock = None
screen = None
platforms = []
player = None
move_vel = 0
left_pressed = False
right_pressed = False
sprint_pressed = False
timer = None


class Platform:
    """Platforms start from the bottom of the screen and move up.  Each
    has a gap through which the Avatar can fall.
    """

    # const
    THICKNESS = 10
    GAP_WIDTH = 40

    # static
    delay = 1500  # New platform starts up every 1500 microseconds
    fastest_delay = 400  # and decreases until they are coming every 400 mseconds
    time_of_last_platform = 0
    speed = 3
    first_platform = False
    last_gap_x = 0

    # instance
    y = 0
    gap_x = 0

    def __init__(self):
        self.y = WINDOW_HEIGHT
        delta_range = (WINDOW_WIDTH - Platform.GAP_WIDTH) // 2
        self.gap_x = Platform.last_gap_x + random.randint(-delta_range, delta_range)
        if self.gap_x < 0:
            self.gap_x = -self.gap_x
        if self.gap_x > WINDOW_WIDTH - Platform.GAP_WIDTH:
            self.gap_x = (
                WINDOW_WIDTH
                - (self.gap_x + Platform.GAP_WIDTH - WINDOW_WIDTH)
                - Platform.GAP_WIDTH
            )
        Platform.last_gap_x = self.gap_x
        Platform.time_of_last_platform = pygame.time.get_ticks()
        Platform.delay = max(Platform.fastest_delay, Platform.delay - 35)

    def update(self):
        """Platform just needs to move up with each update.

        Returns: False when the platform's bottom is no longer viewable.
        """
        self.y -= Platform.speed
        return self.y > -Platform.THICKNESS

    def collision(self, player_x, player_y, player_width):
        """Return True if the avatar would be drawn within the solid portion
        of this platform.
        """
        # assert player_x >= 0
        # assert player_x < WINDOW_WIDTH
        # assert player_y >= 0
        # assert player_y < WINDOW_HEIGHT
        if player_y < self.y or player_y > self.y + Platform.THICKNESS:
            return False
        # If avatar is over the gap, then no collision
        if player_x < self.gap_x:
            return True
        if player_x + player_width > self.gap_x + Platform.GAP_WIDTH:
            return True
        return False

    def draw(self, surface):
        """Draw the platform."""
        pygame.draw.rect(
            surface,  # draw the platform in white
            (255, 255, 255),
            (0, self.y, WINDOW_WIDTH, Platform.THICKNESS),
        )
        pygame.draw.rect(
            surface,  # draw the gap in black
            (0, 0, 0),
            (self.gap_x, self.y, Platform.GAP_WIDTH, Platform.THICKNESS),
        )


class Player:
    # const
    SPEED = 3
    GRAVITY = 0.1
    MAX_VY = 10

    # instance
    x = 0
    y = 0
    width = 10
    height = 25
    vx = 0
    vy = 0

    def update(self):
        self.vx = move_vel * Player.SPEED
        self.vy = min(self.vy + Player.GRAVITY, Player.MAX_VY)
        self.x += self.vx
        self.y += self.vy
        if self.x < 0:
            self.x = 0
        if self.x > WINDOW_WIDTH - self.width:
            self.x = WINDOW_WIDTH - self.width
        for platform in platforms:
            if platform.collision(self.x, self.y + self.height - 1, self.width):
                self.y = platform.y - self.height
                self.vy = 0

    def draw(self, surface):
        pygame.draw.rect(
            surface, (255, 0, 0), (self.x, self.y, self.width, self.height)
        )
        pass


class Timer:
    # static
    font = None

    # instance
    start_tick = 0

    def __init__(self):
        Timer.font = pygame.font.Font(None, 36)
        self.start_tick = pygame.time.get_ticks()

    def get_now_sec(self):
        return (pygame.time.get_ticks() - self.start_tick) / 1000

    def draw(self, surface):
        text = Timer.font.render(f"{self.get_now_sec():.2f}", True, (255, 255, 255))
        surface.blit(text, (WINDOW_WIDTH // 2 - text.get_width() // 2, 16))
        pass


def process_input():
    global move_vel, running, left_pressed, right_pressed, sprint_pressed
    for event in pygame.event.get():
        match event.type:
            case pygame.locals.QUIT:
                running = False
            case pygame.locals.KEYDOWN:
                match event.key:
                    case pygame.locals.K_LEFT:
                        left_pressed = True
                    case pygame.locals.K_RIGHT:
                        right_pressed = True
                    case pygame.locals.K_SPACE:
                        sprint_pressed = True
                    case pygame.locals.K_ESCAPE:
                        running = False
            case pygame.locals.KEYUP:
                match event.key:
                    case pygame.locals.K_LEFT:
                        left_pressed = False
                    case pygame.locals.K_RIGHT:
                        right_pressed = False
                    case pygame.locals.K_SPACE:
                        sprint_pressed = False
    move_vel = 0
    if left_pressed:
        move_vel -= 1
    if right_pressed:
        move_vel += 1
    if sprint_pressed:
        move_vel *= 2


def main():
    global screen, platforms, player, running, timer, clock

    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Drop!")
    Platform.last_gap_x = WINDOW_WIDTH // 2 - Platform.GAP_WIDTH // 2

    player = Player()
    player.x = WINDOW_WIDTH // 2 - player.width // 2

    timer = Timer()
    clock = pygame.time.Clock()

    while running:
        clock.tick(60)
        screen.fill((0, 0, 0))

        process_input()

        done_platform = False
        for platform in platforms:
            if not platform.update():
                done_platform = platform
            platform.draw(screen)
        if done_platform:
            platforms.remove(done_platform)

        if not Platform.first_platform:
            Platform.first_platform = True
            new_platform = Platform()
            platforms.append(new_platform)
        if pygame.time.get_ticks() - Platform.time_of_last_platform > Platform.delay:
            new_platform = Platform()
            platforms.append(new_platform)

        player.update()
        player.draw(screen)
        timer.draw(screen)

        # die
        if player.y < 0:
            break
        if player.y + player.height > WINDOW_HEIGHT:
            break

        pygame.display.update()
    score = timer.get_now_sec()
    print(f"You survived for {score:.2f} seconds")


if __name__ == "__main__":
    main()

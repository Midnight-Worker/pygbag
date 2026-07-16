import asyncio
import pygame


pygame.init()

screen = pygame.display.set_mode((320, 240))
clock = pygame.time.Clock()

x = 150
running = True


async def main():
    global x, running

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            x -= 2

        if keys[pygame.K_RIGHT]:
            x += 2

        screen.fill((10, 20, 50))
        pygame.draw.rect(screen, (255, 140, 20), (x, 110, 20, 20))

        pygame.display.flip()
        clock.tick(60)

        await asyncio.sleep(0)

    pygame.quit()


asyncio.run(main())

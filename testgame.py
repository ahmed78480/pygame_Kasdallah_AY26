import pygame
import pytmx
from sys import exit
import os

pygame.init()

# Window setup
WIDTH, HEIGHT = 470, 270
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Platformer")
clock = pygame.time.Clock()

# --- Load TMX Map ---
# Make sure this path points to your map file
tmx_path = os.path.join(os.path.dirname(__file__), "map1.tmx")
tmx_data = pytmx.load_pygame(tmx_path)

# Create a surface for the map
map_surface = pygame.Surface((tmx_data.width * tmx_data.tilewidth,
                              tmx_data.height * tmx_data.tileheight))

# Draw all visible layers to the map surface
for layer in tmx_data.visible_layers:
    if isinstance(layer, pytmx.TiledTileLayer):
        for x, y, gid in layer:
            tile = tmx_data.get_tile_image_by_gid(gid)
            if tile:
                map_surface.blit(tile, (x * tmx_data.tilewidth, y * tmx_data.tileheight))

# --- Game loop ---
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

    # Draw the map
    screen.fill("black")
    screen.blit(map_surface, (0, 0))

    pygame.display.update()
    clock.tick(60)
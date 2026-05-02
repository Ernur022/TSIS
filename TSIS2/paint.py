import pygame
import sys
import os
from datetime import datetime

pygame.init()

WIDTH, HEIGHT = 1000, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("TSIS 2 Paint")

clock = pygame.time.Clock()

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

canvas = pygame.Surface((WIDTH, HEIGHT))
canvas.fill(WHITE)

color = BLACK
tool = "pencil"
brush_size = 2

start_pos = None
prev_pos = None

text_input = ""
text_pos = None
font = pygame.font.SysFont("Arial", 24)



def flood_fill(surface, x, y, target_color, replacement_color):
    if target_color == replacement_color:
        return

    stack = [(x, y)]

    while stack:
        px, py = stack.pop()

        if 0 <= px < WIDTH and 0 <= py < HEIGHT:
            if surface.get_at((px, py)) == target_color:
                surface.set_at((px, py), replacement_color)
                stack.append((px + 1, py))
                stack.append((px - 1, py))
                stack.append((px, py + 1))
                stack.append((px, py - 1))



running = True

while running:
    screen.fill((200, 200, 200))
    screen.blit(canvas, (0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        
        if event.type == pygame.KEYDOWN:
            # brush sizes
            if event.key == pygame.K_1:
                brush_size = 2
            if event.key == pygame.K_2:
                brush_size = 5
            if event.key == pygame.K_3:
                brush_size = 10

            
            if event.key == pygame.K_b:
                tool = "rect"
            if event.key == pygame.K_c:
                tool = "circle"
            if event.key == pygame.K_l:
                tool = "line"
            if event.key == pygame.K_e:
                tool = "eraser"
            if event.key == pygame.K_p:
                tool = "pencil"
            if event.key == pygame.K_f:
                tool = "fill"
            if event.key == pygame.K_t:
                tool = "text"

            
            if event.key == pygame.K_s and pygame.key.get_mods() & pygame.KMOD_CTRL:
                folder = os.path.dirname(__file__)
                name = datetime.now().strftime("save_%Y%m%d_%H%M%S.png")
                path = os.path.join(folder, name)

                pygame.image.save(canvas, path)
                print("Saved:", path)

            
            if tool == "text":
                if event.key == pygame.K_RETURN:
                    if text_pos:
                        img = font.render(text_input, True, color)
                        canvas.blit(img, text_pos)
                    text_input = ""
                    text_pos = None

                elif event.key == pygame.K_ESCAPE:
                    text_input = ""
                    text_pos = None

                else:
                    text_input += event.unicode

        
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos

            start_pos = (x, y)
            prev_pos = (x, y)

            if tool == "fill":
                target = canvas.get_at((x, y))
                flood_fill(canvas, x, y, target, color)

            elif tool == "text":
                text_pos = (x, y)

        if event.type == pygame.MOUSEMOTION:
            x, y = event.pos

            if pygame.mouse.get_pressed()[0]:

                
                if tool == "pencil":
                    if prev_pos is not None:
                        pygame.draw.line(canvas, color, prev_pos, (x, y), brush_size)
                    prev_pos = (x, y)

                
                elif tool == "eraser":
                    pygame.draw.circle(canvas, WHITE, (x, y), brush_size)

        if event.type == pygame.MOUSEBUTTONUP:
            end_pos = event.pos

            
            if tool == "line":
                pygame.draw.line(canvas, color, start_pos, end_pos, brush_size)

            
            elif tool == "rect":
                x1, y1 = start_pos
                x2, y2 = end_pos
                rect = pygame.Rect(min(x1, x2), min(y1, y2),
                                   abs(x2 - x1), abs(y2 - y1))
                pygame.draw.rect(canvas, color, rect, brush_size)

            
            elif tool == "circle":
                x1, y1 = start_pos
                x2, y2 = end_pos
                radius = int(((x2 - x1)**2 + (y2 - y1)**2) ** 0.5)
                pygame.draw.circle(canvas, color, start_pos, radius, brush_size)

    
    if text_input and text_pos:
        preview = font.render(text_input, True, color)
        screen.blit(preview, text_pos)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
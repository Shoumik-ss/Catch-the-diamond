from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
import time
import math

window_width = 500
window_height = 500
catcher_x = 200
catcher_width = 80
catcher_height = 20
diamond_x = random.randint(50, 450)
diamond_y = 450
diamond_size = 15
diamond_speed = 250
score = 0
game_over = False
paused = False
last_time = time.time()

def points(x, y):
    glPointSize(5)
    glBegin(GL_POINTS)
    glVertex2f(x, y)
    glEnd()

def find_zone(x1, y1, x2, y2):
    dx = x2 - x1
    dy = y2 - y1
    if abs(dx) >= abs(dy):
        if dx >= 0 and dy >= 0:
            return 0
        elif dx >= 0 and dy < 0:
            return 7
        elif dx < 0 and dy >= 0:
            return 3
        else:
            return 4
    else:
        if dx >= 0 and dy >= 0:
            return 1
        elif dx >= 0 and dy < 0:
            return 6
        elif dx < 0 and dy >= 0:
            return 2
        else:
            return 5

def convert_to_zone0(x, y, zone):
    if zone == 0:
        return x, y
    elif zone == 1:
        return y, x
    elif zone == 2:
        return y, -x
    elif zone == 3:
        return -x, y
    elif zone == 4:
        return -x, -y
    elif zone == 5:
        return -y, -x
    elif zone == 6:
        return y, -x
    else:
        return x, -y

def convert_from_zone0(x, y, zone):
    if zone == 0:
        return x, y
    elif zone == 1:
        return y, x
    elif zone == 2:
        return -y, x
    elif zone == 3:
        return -x, y
    elif zone == 4:
        return -x, -y
    elif zone == 5:
        return -y, -x
    elif zone == 6:
        return -y, x
    else:
        return x, -y

def line(x1, y1, x2, y2):
    zone = find_zone(x1, y1, x2, y2)
    x1, y1 = convert_to_zone0(x1, y1, zone)
    x2, y2 = convert_to_zone0(x2, y2, zone)
    if x1 > x2:
        x1, x2 = x2, x1
        y1, y2 = y2, y1
    dx = x2 - x1
    dy = y2 - y1
    d = 2 * dy - dx
    incE = 2 * dy
    incNE = 2 * (dy - dx)
    y = y1
    for x in range(int(x1), int(x2) + 1):
        px, py = convert_from_zone0(x, y, zone)
        points(px, py)
        if d > 0:
            d += incNE
            y += 1
        else:
            d += incE

def diamond(x, y, size):
    glColor3f(random.random(), random.random(), random.random())
    line(x, y + size, x + size, y)
    line(x + size, y, x, y - size)
    line(x, y - size, x - size, y)
    line(x - size, y, x, y + size)

def catcher(x, y, width, height):
    if game_over:
        glColor3f(1.0, 0.0, 0.0)
    else:
        glColor3f(1.0, 1.0, 1.0)
    line(x, y, x + width, y)
    line(x + width, y, x + width, y + height)
    line(x + width, y + height, x, y + height)
    line(x, y + height, x, y)

def buttons():
    glColor3f(0.0, 1.0, 1.0)
    line(50, 475, 30, 465)
    line(30, 465, 50, 455)
    glColor3f(1.0, 0.75, 0.0)
    if paused:
        line(240, 475, 260, 465)
        line(260, 465, 240, 455)
    else:
        line(245, 475, 245, 455)
        line(255, 475, 255, 455)
    glColor3f(1.0, 0.0, 0.0)
    line(450, 475, 470, 455)
    line(450, 455, 470, 475)

def hascollided():
    global score, diamond_x, diamond_y, game_over
    catcher_box = {'x': catcher_x, 'y': 0, 'width': catcher_width, 'height': catcher_height}
    diamond_box = {'x': diamond_x - diamond_size, 'y': diamond_y - diamond_size, 'width': 2 * diamond_size, 'height': 2 * diamond_size}
    if (catcher_box['x'] < diamond_box['x'] + diamond_box['width'] and
        catcher_box['x'] + catcher_box['width'] > diamond_box['x'] and
        catcher_box['y'] < diamond_box['y'] + diamond_box['height'] and
        catcher_box['y'] + catcher_box['height'] > diamond_box['y']):
        score += 1
        print(f"Score: {score}")
        diamond_x = random.randint(50, 450)
        diamond_y = 450
        return True
    return False

def update_diamond():
    global diamond_y, game_over, diamond_speed
    if not paused and not game_over:
        current_time = time.time()
        delta_time = current_time - last_time
        diamond_y -= diamond_speed * delta_time
        diamond_speed += 250 * delta_time
        if diamond_y < 0:
            game_over = True
            print(f"Game Over! Score: {score}")
        if hascollided():
            diamond_y = 450
            diamond_x = random.randint(50, 450)

def keyboard(key, x, y):
    global catcher_x, game_over
    if not paused and not game_over:
        current_time = time.time()
        delta_time = current_time - last_time
        if key == GLUT_KEY_LEFT and catcher_x > 0:
            catcher_x -= 2500 * delta_time
        if key == GLUT_KEY_RIGHT and catcher_x < window_width - catcher_width:
            catcher_x += 2500 * delta_time
    glutPostRedisplay()

def mouse(button, state, x, y):
    global game_over, paused, score, diamond_x, diamond_y, diamond_speed
    y = window_height - y
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        if 30 <= x <= 50 and 455 <= y <= 475:
            game_over = False
            score = 0
            diamond_x = random.randint(50, 450)
            diamond_y = 450
            diamond_speed = 100
            print("Starting Over")
        elif 240 <= x <= 260 and 455 <= y <= 475:
            paused = not paused
        elif 450 <= x <= 470 and 455 <= y <= 475:
            print(f"Goodbye! Score: {score}")
            glutLeaveMainLoop()
    glutPostRedisplay()

def iterate():
    glViewport(0, 0, window_width, window_height)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, window_width, 0.0, window_height, 0.0, 1.0)
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

def showScreen():
    global last_time
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    iterate()
    update_diamond()
    diamond(diamond_x, diamond_y, diamond_size)
    catcher(catcher_x, 0, catcher_width, catcher_height)
    buttons()
    last_time = time.time()
    glutSwapBuffers()

def display_callback():
    glutPostRedisplay()

glutInit()
glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE)
glutInitWindowSize(window_width, window_height)
glutInitWindowPosition(0, 0)
glutCreateWindow(b"Catch the Diamonds!")
glutDisplayFunc(showScreen)
glutIdleFunc(display_callback)
glutSpecialFunc(keyboard)
glutMouseFunc(mouse)
glutMainLoop()
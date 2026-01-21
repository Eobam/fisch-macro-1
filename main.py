from pynput.mouse import Button, Controller

freaky_weaky_pos = False

mouse = Controller()

print(mouse.position)

mx, myy = mouse.position

get_to_zerox = 0

get_to_zeroy = 0

if mouse.position == 0:
    freaky_weaky_pos = True
else:
    get_to_zerox = 0 - mx
    
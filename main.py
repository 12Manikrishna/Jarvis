import eel
import os
from backend.feature import *
from backend.command import *
eel.init('frontend')
play_assistant_sound()
eel.start('index.html', mode='edge', host="localhost", block=True) 

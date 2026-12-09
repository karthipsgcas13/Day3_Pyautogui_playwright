import pyautogui
import pyscreeze

screenshot = pyautogui.screenshot()
screenshot.save('screenshot.png')

#keyboard operations
#pyautogui.typewrite('Hello world!', interval=0.1)

#hotkeys
#pyautogui.hotkey('ctrl', 'a')

#hold down a key
#pyautogui.keyDown('shift') 
#pyautogui.typewrite('this is uppercase!')
#pyautogui.keyUp('shift')


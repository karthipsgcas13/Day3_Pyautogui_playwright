import pyautogui
import time
pyautogui.FAILSAFE = True

#mouse operations
#pyautogui.moveTo(200, 200, duration=1)
#pyautogui.rightClickclick()
#pyautogui.leftClick()
#pyautogui.dragTo(400, 400, duration=1)
pyautogui.scroll(500) 
time.sleep(2)
pyautogui.scroll(-500)



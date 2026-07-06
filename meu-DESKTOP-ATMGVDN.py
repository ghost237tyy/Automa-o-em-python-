import pyautogui

pyautogui.press('win')
pyautogui.sleep(1)

pyautogui.write('chrome')
pyautogui.sleep(1)

pyautogui.press('enter')
pyautogui.sleep(2)  # Espera o Chrome abrir

pyautogui.hotkey('ctrl', 'l')
pyautogui.write('https://www.youtube.com/watch?v=K3g7l1hIREw&t=440s')
pyautogui.press('enter')

pyautogui.sleep(3)
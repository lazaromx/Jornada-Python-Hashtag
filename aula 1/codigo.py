import pyautogui as pa
pa.PAUSE = 1
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

#Entrar no sistema da empresa

pa.press("win")
pa.write("edge")
pa.press("enter")
pa.write(link)
pa.press("enter")

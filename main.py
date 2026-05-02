from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from fake_useragent import UserAgent
import time
import csv

options = Options()
options.add_experimental_option('useAutomationExtension', False)
options.add_experimental_option('excludeSwitches', ['enable-automation'])
options.add_experimental_option(
    'prefs', {'profile.managed_default_content_settings.media_stream': 2}
)
options.add_argument('--start-maximized')
options.add_argument('--disable-infobars')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--no-sandbox')
options.add_argument('--window-size=1920,1200')
options.add_argument('--start-fullscreen')
options.add_argument('--mute-audio')
options.add_argument('--blink-settings=imagesEnabled=false')
options.add_argument('--disable-notifications')

ua = UserAgent()
user_agent = ua.random
options.add_argument(f"user-agent={user_agent}")

monpilote = webdriver.Chrome(options=options)
print('Chrome démarré')

monpilote.get('https://www.flashscore.fr/')

try:
    monbouton = WebDriverWait(monpilote, timeout=5).until(expected_conditions.element_to_be_clickable((By.XPATH, '//*[@id="onetrust-accept-btn-handler"]')))
    monbouton.click()
except:
    pass

monboutonDirigeant = WebDriverWait(monpilote, timeout=5).until(expected_conditions.element_to_be_clickable((By.XPATH, '//*[@id="search-window"]')))
monboutonDirigeant.click()

siren = 'Paris SG'
mazoneSiren = WebDriverWait(monpilote, timeout=5).until(expected_conditions.presence_of_element_located((By.XPATH, '//input[@class="searchInput__input"]')))
mazoneSiren.send_keys(siren)
time.sleep(2)
mazoneSiren.send_keys(Keys.ENTER)

time.sleep(5)
listZoneDirigeant = WebDriverWait(monpilote, timeout=10).until(expected_conditions.presence_of_all_elements_located((By.XPATH, '//div[contains(@id, "g_1_")]')))

a = []
a.append( ['Equipe', 'Information Match'] )

for x in listZoneDirigeant:
    dirigeant = x.get_attribute('innerText').replace('\n', ' ')
    print(dirigeant)
    if dirigeant != "" :   
        r = [ siren, dirigeant ]
        a.append( r )

print(a)

fichier = open( "resultats_score.csv" , "w", encoding='utf-8-sig', newline='' )
écrivain = csv.writer( fichier , delimiter=";" )
écrivain.writerows( a )
fichier.close()

input("Presser une touche pour quitter...")
monpilote.quit()
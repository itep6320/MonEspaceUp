from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time, logging

#logging.basicConfig(level=logging.DEBUG)

# 🔹 Chemin vers Geckodriver (remplace par ton chemin si nécessaire)
GECKODRIVER_PATH = "U:\\Developpement Python\\MonEspaceUp\\geckodriver.exe"  # Ou chemin complet si nécessaire

# Spécifier le chemin de FireFox
firefox_binary_path = "C:\\Program Files\\Mozilla Firefox\\firefox.exe"

# 🔹 Configurer les options Firefox
options = Options()
options.binary_location = firefox_binary_path
options.headless = False  # Exécuter en mode sans tête

# 🔹 Lancer Firefox avec le chemin correct
service = FirefoxService(GECKODRIVER_PATH)
driver = webdriver.Firefox(service=service, options=options)
wait = WebDriverWait(driver, 5)

try:
    # 🔹 Ouvrir MonEspaceUp
    driver.get("https://monespace.up.coop/tableau-de-bord")
    time.sleep(2)  # Laisse le temps au site de charger

    page_source = driver.page_source
    
    # Recherche de la pop-up de bienvenue et cliquer sur
    agree_button = driver.find_element(By.ID, "didomi-notice-agree-button") 
    if agree_button:
        agree_button.click()

    # Rechercher l'action "Me connecter"    
    login_link = driver.find_element(By.CSS_SELECTOR, "a[href='/login']")
    if login_link:
        login_link.click()
        time.sleep(3)  # Attente du chargement de la page après connexion

    # 🔹 Connexion   
    username = driver.find_element(By.NAME, "email") 
    password = driver.find_element(By.NAME, "password")
    login_button = driver.find_element(By.XPATH, "//*[@id='root']/div/div/main/div/form/div[2]/button") 

    username.send_keys("thierry.enjalbert@orange.com")  
    password.send_keys("Ayi_N@da_Ma02!")  
    login_button.click()

    time.sleep(5)  # Attente du chargement de la page après connexion

    # Acceder au calendrier de saisie
    entry_schedule = driver.find_element(By.XPATH, "//*[@id='block-block-17']/div/div[3]/form/button")
    driver.execute_script("arguments[0].scrollIntoView();", entry_schedule)
    time.sleep(1)  # Petite pause pour éviter les erreurs
    entry_schedule.click()

    # Attendre que la nouvelle fenêtre soit ouverte
    wait.until(EC.number_of_windows_to_be(2))

    # Changer de fenêtre
    driver.switch_to.window(driver.window_handles[1])  # Passe à la nouvelle fenêtre

    # Attendre que la nouvelle page soit complètement chargée
    wait.until(EC.presence_of_element_located((By.ID, "wrapper")))  # Remplacez par un sélecteur approprié

    # Rechercher le tableau
    table = wait.until(EC.presence_of_element_located((By.XPATH, "(//table)[2]")))
    
    # Rechercher la cellule contenant le texte "saisie obligatoire"
    cells = table.find_elements(By.XPATH, ".//td") 

    #####
    cell_after = driver.find_element(By.CSS_SELECTOR, ".content_block div.fc-day-content div")
    cell_after_content = driver.execute_script("return window.getComputedStyle(arguments[0], '::after').getPropertyValue('content');", cell_after).strip('"')
    print(">>>> " + cell_after_content)
    print(">>>> " + cell_after.text)
    #####

    for cell in cells:
        # Afficher le contenu de la cellule si non vide
        if cell.text:
            print(">>>> " + cell.text)

            # Vérifie si le pseudo-élément contient du texte
            after_content = driver.execute_script("return window.getComputedStyle(arguments[0], '::after').getPropertyValue('content');", cell).strip('"')
        
            # Vérifier si le contenu du pseudo-élément est celui attendu
            if after_content and after_content != 'none': 
                print(f">>>> Pseudo-élément détecté: {after_content}")         

            # Vérifie si "saisie obligatoire" est dans le texte normal ou dans le pseudo-élément
            if "saisie obligatoire" in cell_text or "saisie obligatoire" in after_content.lower():
                print(f">>>> Cellule trouvée : {cell_text}")

                # Trouver le jour de la semaine associé à cette case
                jour_element = cell.find_element(By.XPATH, "./preceding::th[1]")  # Trouver le <th> du jour correspondant
                jour_texte = jour_element.text.strip().lower()  # Ex: "Mar", "Ven", "Lun"
                print(f">>>> Jour de la semaine : {jour_texte}")

                # Déterminer le motif selon le jour
                if jour_texte in ["mar", "ven"]:  # Mardi et Vendredi
                    motif_value = "JTS"
                else:  # Autres jours
                    motif_value = "TTVR"

                cell.click()

        # Sélectionner dans la liste box la valeur correspondante au jour
#        select_motif = Select(wait.until(EC.presence_of_element_located((By.NAME, "motif"))))
#        select_motif.select_by_value(motif_value)  

        # Étape 4 : Valider la saisie
 #       valider_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
 #       valider_button.click()

finally:
    # 🔹 Fermer le navigateur
    driver.quit()

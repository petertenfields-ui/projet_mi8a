## Visualisation d'audio à l'aide d'un raspberryPi

Récupère du son depuis depuis un microphone USB, dessine les vagues représentant le son sur une page web, et sauvegarde les enregistrements pour les rejouer. La récupération de son démarre par pression de bouton physique ou web
## Requirements:
-RaspberryPi avec python 3.11 ou une version plus récente <br/>
-un microphone USB <br/>
-bouton GPIO  
## Lancement:
<pre>
-Installation des librairies:<br/>
    pip install -r requirements.txt <br/> 
-Connecter le micro au raspberryPi <br/>
-Connecter le bouton entre le 11e pin (GPIO17) et GND <br/>
-lancer le serveur en utilisant: <br/>
    -"uvicorn server.main:app --reload" et ouvrir http://127.0.0.1:8000  <br/>
    ou si depuis une autre machine que celle où est connectée le raspberryPi <br/>
    -"uvicorn server.main:app --host 0.0.0.0" et ouvrir http://{adresse ip du raspberryPi}:8000<br/>
-démarrer le microphone en appuyant soit  sur le bouton physique soit sur le bouton présent sur la page web
</pre>
## Utilisation:
Pour enregistrer le son: <br />
-Entrer un nom(entrer plusieurs fois le même nom effacera les précédents enregistrements), appuyer sur "save" pour démarrer l'enregistrement, et "arreter" pour sauvegarder ledit enregistrement <br/>
Pour ouvrir un ancien enregistrement:<br/>
-hard refresh la page (ctrl+shift+r) pour que les enregistrements effectués se mettent à jour <br/>
-cliquer sur "ancien enregistrement" puis sur l'enregistrement désiré pour le rejouer<br/>
Pour arrêter le microphone, éteindre le serveur
## License:
[MIT](License)


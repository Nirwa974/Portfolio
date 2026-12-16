##### NECESSITE UNE INSTALLATION WX PYTHON AU PREALABLE #########
### Pour installer WxPython, dans l'invite de commande windows : pip install wxPython (peut ne pas fonctionner)

#### VERSION PYTHON UTILISEE -> IDLE Python 3.12.3
#### VERSION WX PYTHON UTILISEE -> '4.2.1 msw (phoenix) wxWidgets 3.2.2.1'
#### wx.version() pour vérifier la version wx

###
### TOUTE LES IMAGES ET LA LISTE DES MOTS DOIVENT SE TROUVER DANS LE MÊME DOSSIER QUE LE CODE PYTHON
###

## Importation des modules nécessaires

import wx
import unicodedata
from random import choice
from random import randint
import os

## définition variables globales

chemin          = os.path.dirname(__file__) ## récupère le chemin d'accès au code python pour avoir accès aux fichiers du même dossier
alphabet        = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
adresse_fichier = os.path.join(chemin,"liste_francais_modifiee.txt")

#---- ------------------
#---- ------------------
#---- ------------------

## Création d'une classe Frame (Fenêtre) basée sur la classe wx.Frame

class Frame(wx.Frame):
    ## __init__ -> Se déclenche à la création de l'instance
    def __init__(self, parent, titre):  ## self -> Instance de la classe Frame
        super(Frame, self).__init__(parent, title=titre, size=(1280, 756)) ## Initialisation de la classe par la classe "parente" Wx.Frame

        self.SetBackgroundColour('gray') ## Applique une couleur de fond à la fenêtre
        self.Ecran_jeu = Panel(self) ## Crée une instane de la classe Panel, un panneau avec tous les éléments graphiques à l'intérieur
        self.Ecran_Menu() ## Le menu apparait au lancement du jeu

    def Ecran_Menu(self): ## Simule un changement d'écran vers "l'écran menu"

        for element in self.Ecran_jeu.element_menu : ## parcours tout les éléments constitutant le menu
            element.Show() ## Affiche les éléments

        for Element in self.Ecran_jeu.element_pendu : ## parcours tout les éléments constitutant l'écran de jeu
            Element.Hide() ## cache les éléments



    def Ecran_Pendu(self,evt): ## Simule un changement d'écran vers l'écran de jeu/du pendu
        
        bouton = evt.GetEventObject() ## récupère le bouton à l'origine de l'évenment pour savoir quel difficulté à était choisie
        difficulte = bouton.Label ## Récupère la difficulté choisie

        for element in self.Ecran_jeu.element_menu : ## Parcours les éléments du menu
            element.Hide() ## Cache les éléments

        self.Ecran_jeu.Nouvelle_partie(difficulte) ## Lance une nouvelle partie en considérant la difficulté choisie
        
        for element in self.Ecran_jeu.element_pendu : ## parcours les élements de l'écran du jeu/Pendu
            element.Show() ## Affiche les éléments

    def Quitter(self, evt) :
        self.Close() ## Ferme la fenêtre/Quitte le Jeu
        
#---- ------------------
#---- ------------------
#---- ------------------

## Creation de la classe de Panel en se basant sur la classe existante Wx.Panel
## Le panel accueillera tous les élements graphiques

class Panel(wx.Panel):
    
    def __init__(self,parent): ## self -> instance du Panel
        super().__init__(parent) ## Iniatilisation par la classe parente wx.Panel

        self.Dico_difficulte         = {"Facile" : 0, "Normal" : 2, "Difficile":5, "Extrême" : 10} ## dictionnaire qui associe chaque difficulté à un nombre qui correspond à l'étape du pendu à laquellle la parite va commencer
        self.Dico_Couleur_difficulte = {"Facile" : "Light Gray", "Normal" : "Green", "Difficile": "Yellow", "Extrême" : "Red"} ## dictionnaire qui associe une difficulté à une couleur
        self.dico_texte_difficulte   = {"Facile" : "- 10 Droits à l'erreur", "Normal" : "- 8 Droits à l'erreur", "Difficile" : "- 5 Droits à l'erreur","Extrême" : "- Aucun droit à l'erreur"} ## Dico qui associe la difficulté à un texte explicatif
        self.element_pendu  = [] ## initialisation à vide d'une liste qui regroupera les élements qui constituent l'écran du pendu
        self.element_menu   = [] ## initialisation à vide d'une liste qui regroupera les élements qui constituent l'écran du menu
        self.dico_des_boutons  = {} ## Initialisation dun dico pour conserver tous les objets boutons_lettres en leur associant leur lettre associée
        self.parent = parent ## Garde en reférence le parent du Panel (La Frame) dans une variable d'instance

        ########################################### ECRAN DE JEU/DU PENDU ###############################################################################################
    
        x_starter       = 625   ## Position X du premier bouton_lettre
        y_starter       = 80    ## Position Y du premier bouton_lettre
        nb_bouton_ligne = 4     ## Nombre de boutons par ligne
        espacement_x    = 80    ## Espacement horizontal entre chaque bouton
        espacement_y    = 40    ## Espacement vertical entre chaque bouton

        
        for index,L in enumerate(alphabet) : ## Parcourt toute les lettres de l'alphabet pour y créer un bouton associer
            pos_x   = x_starter + index %  nb_bouton_ligne * espacement_x ## (count_lettre %  nb_bouton_ligne) correspond à la colonne du bouton
            pos_y   = y_starter + index // nb_bouton_ligne * espacement_y ## (count_lettre // nb_bouton_ligne) correspond à la ligne du bouton
            self.bouton_L   = bouton(self,(pos_x,pos_y),label = L, lettre = L) ## Création d'un bouton en y passant la lettre associée (L), Le parent du bouton, le panel dans lequel le bouton se trouvera (self), ainsi que sa postion
            self.bouton_L.objet.Bind(wx.EVT_BUTTON, self.bouton_L.action) ## Lie le bouton à une action qui se déclenchera lors de l'appui sur ce dernier
            self.dico_des_boutons[L] = self.bouton_L ## Ajout du bouton à une liste spéciale pour les boutons lettres pour y garder un accès facile
            self.element_pendu.append(self.bouton_L.objet) ## Ajout de l'objet bouton à la liste générale des éléments composant l'écran de jeu

        self.mot = wx.StaticText(self, id = wx.NewIdRef(),pos = (15,500), size = (800,100), label = "") ## Texte qui affichera le mot avec les "_" | Le texte/label sera gérer lors du lancement d'une partie et au cours de la partie
        self.mot.SetFont(wx.Font(50,wx.DEFAULT,wx.NORMAL,wx.NORMAL) ) ## Personnalisation du texte | 56 -> Taille de la police, wx.DEFAULT -> Famille de la police,  wx.NORMAL(premier) -> Style de la police, wx.NORMAL(deuxième) -> Poids de la police
        self.Image_pendu = wx.StaticBitmap(self, id = wx.NewIdRef(), pos = (20,50) ) ## Création d'un objet Image (vide) qui accueillera l'image du pendu
        
        self.element_pendu.append(self.Image_pendu) ## Ajout de l'image à la liste des objets composant l'écran de jeu
        self.element_pendu.append(self.mot) ## Ajout de l'image à la liste des objets composant l'écran de jeu        

        ######################################## ECRAN MENU ############################################################################################################

        Y_starter       = 85    ## Position Y du premier bouton du Menu
        X_starter       = 100   ## Position X des Boutons du menu
        espacement_Y    = 100   ## Espacement horizontal entre chaque bouton du menu      

        for index ,difficulte in enumerate(self.Dico_difficulte.keys()): ## Parcours les clés du dictionnaires (les difficultes) en prenant en compte leur index dans la liste des clés
            y = Y_starter + espacement_Y * index ## Calcule la position Y du bouton
            ## crée un une instance de la classe bouton et la garde || différents paramètres  expliqués dans la classe bouton
            bouton_menu = bouton(self,(X_starter,y ), label = difficulte, size_bouton = (200,90), Couleur_police = self.Dico_Couleur_difficulte[difficulte], Couleur_fond = "Black", Taille_police = 25)
            bouton_menu.objet.Bind(wx.EVT_BUTTON, self.parent.Ecran_Pendu) ## Lie l'action d'appuyer sur le bouton à une fonction
            self.element_menu.append(bouton_menu.objet) ## Ajoute l'objet bouton (pour avoir accès au ".Hide()/.Show()" à la liste des éléments du menu
            self.texte_info_diff = wx.StaticText (self, id = wx.NewIdRef(),pos = (X_starter + 220,y+20 ), size = (800,100), label = self.dico_texte_difficulte[difficulte]) ## Crée un objet texte pour informer sur les difficultés
            self.texte_info_diff.SetFont(wx.Font(25,wx.DEFAULT,wx.NORMAL,wx.FONTWEIGHT_BOLD) ) ## Applique la personnalisation de la police
            self.texte_info_diff.SetForegroundColour("White") ## Change la couleur du texte
            self.element_menu.append(self.texte_info_diff) ## ajoute le texte à la liste des éléments du menu          

        ## Créer une instance de la classe bouton
        self.bouton_quitter = bouton(self,(100,y + 120 ), label = "Quitter", size_bouton = (200,90), Couleur_police = "Purple", Couleur_fond = "Black", Taille_police = 25)
        self.bouton_quitter.objet.Bind(wx.EVT_BUTTON, self.parent.Quitter)## Lie l'action d'appuyer sur le bouton à une fonction
        self.element_menu.append(self.bouton_quitter.objet) ## Ajoute l'objet bouton (pour avoir accès au ".Hide()/.Show()" à la liste des éléments du menu

        ## Créer un texte/zone de texte au dessus des boutons du menu
        self.texte_difficulte = wx.StaticText(self, id = wx.NewIdRef(), pos = (95,27), label = "Niveau de difficulté")
        self.texte_difficulte.SetFont(wx.Font(25,wx.DEFAULT,wx.NORMAL,wx.FONTWEIGHT_EXTRAHEAVY) ) ## Applique de la personnalisation au texte
        self.texte_difficulte.SetForegroundColour("White") ## Change la couleur du texte
        self.element_menu.append(self.texte_difficulte) ## Ajout à la liste des éléments du menu

        self.bouton_aide = bouton(self, (900,420), label = "Aide") ## Crée une instance de bouton, qui servira pour le bouton aide
        self.bouton_aide.objet.Bind(wx.EVT_BUTTON, self.Aide) ## Lie l'événement d'appuie sur le bouton à une fonction
        self.element_pendu.append(self.bouton_aide.objet) ## Ajoute l'objet bouton à la liste des éléments de l'écran du pendu

        self.texte_aide = wx.StaticText(self, id = wx.NewIdRef(), pos = (800,27), label = "Bouton aide :\n\nElimine aléatoirement jusqu'à 3 mauvaises lettres, utilisable une fois par partie")
        self.texte_aide.SetFont(wx.Font(25,wx.DEFAULT,wx.NORMAL,wx.FONTWEIGHT_EXTRAHEAVY) ) ## Applique de la personnalisation au texte
        self.texte_aide.SetSize(380,600)
        self.texte_aide.SetForegroundColour("White")
        self.element_menu.append(self.texte_aide)

        
    def Nouvelle_partie(self,difficulte): 
        self.lettre_utilisees   = "" ## Iniatialise à vide les lettres utilisées en début de partie
        self.mot_a_trouver      = choix_mot() ## Génère un nouveau mot aléatoire
        self.nombre_erreur      = self.Dico_difficulte[difficulte] ## Démarre à une étape (nombe d'erreur) en fonction de la difficultée choisie
        mot_incomplet           = genere_tirets(self.mot_a_trouver,self.lettre_utilisees) ## Génère le mot avec tirets et espace
        self.mot.SetLabel(mot_incomplet)  ## Actualise l'objet texte avec le mot avec tirets et espaces
        self.Affichage_image("image_pendu"+str(self.nombre_erreur)+".png") ## Affiche l'image correspondante à l'étape (nombre d'erreur) de début de partie
        self.bouton_aide.objet.Enable() ## Active/Réactive le bouton d'aide
        for bouton in self.dico_des_boutons.values() : ## parcours les boutons lettres
            bouton.objet.Enable() ## Réactive tous les boutons lettres
            bouton.objet.SetBackgroundColour("White") ## Remet tout les boutons en blanc


    def Affichage_image(self, nom_image) :
        image       = wx.Bitmap(os.path.join(chemin,nom_image)) ## Charge une image sous forme d'image Bitmap via un nom de fichier
        image_tempo = image.ConvertToImage() ## Convertis l'image bitmap en "Image"
        image_tempo = image_tempo.Scale(550,400, wx.IMAGE_QUALITY_HIGH) ## Redimensionne l'image
        image_finale= image_tempo.ConvertToBitmap() ## Reconvertis l'image en image Bitmap
        self.Image_pendu.SetBitmap (image_finale) ## Actualise l'image

    def Aide(self, Evt):
        bouton_aide = Evt.GetEventObject() ## Récupère le bouton qui à créé l'événement (le bouton qui a était appuyé) || cela récupère l'objet bouton wx et non l'instance de la classe bouton
        bouton_aide.Disable() ## Désactive le bouton après appuie, on ne souhaite autoriser l'aide une unique fois par partie
        lettres = aide(self.mot_a_trouver, self.lettre_utilisees) ## selectionne 3 lettres incorrectes
        for l in lettres : ## parcours les trois lettres
            b = self.dico_des_boutons[l] ## récupère le bouton associé à la lettre
            self.lettre_utilisees += l ## Ajoute la lettre aux lettres utilisées
            b.lettre_incorrecte() ## lance l'action du bouton liée aux lettres incorrectes
            b.objet.Disable() ## Désactive le bouton || Les lettres montrées sont fausses, on ne souhaite donc pas appuyer sur les boutons correpsondant
        


#---- ------------------
#---- ------------------
#---- ----------------
#---- ------------------
#---- ------------------
#---- ------------------

## Création d'une classe bouton pour pouvoir y gérer facilement toute les actions liées

class bouton ():

    def __init__(self, parent,Pos,label = '', lettre = None, ## Self -> Instance de chaque bouton
                ## paramètres de personnalisation du bouton
                ## -> passés en paramètres d'entrée pour pouvoir gérer différents boutons et pas des boutons lettres uniquement
                 size_bouton            = (75,23), ## taille par défault du bouton
                 Taille_police          = 16, ## taille par défaut de la police
                 Famille_police         = wx.DEFAULT, ## famille par défaut de la police
                 Style_police           = wx.NORMAL, ## style par défaut de la police
                 Poids_police           = wx.NORMAL, ## poids par défaut de la police
                 Couleur_police         = 'black', ## couleur par défaut de la police
                 Couleur_fond           = 'White'): ## couleur par défaut du bouton
        
        self.parent = parent ## Garde en mémoire l'accès du parent (Panel) dans lequel se trouve le bouton
        self.lettre = lettre ## Garde en mémoire la lettre associée au bouton, indispendable pour les boutons lettres        

        ## Création de l'objet bouton via wx.Button || Wx.NewIdRef permet au programme de sélectionner automatiquement un ID libre
        self.objet = wx.Button (parent, id = wx.NewIdRef(),pos = Pos , label = label)
        
        Font = wx.Font(Taille_police,Famille_police,Style_police,Poids_police) ## synthétisation de la police du bouton
        self.objet.SetSize(size_bouton) ## Ajuste la taille du bouton
        self.objet.SetFont(Font) ## Application de la Police
        self.objet.SetForegroundColour(wx.Colour(Couleur_police)) ## Application de la couleur de la police
        self.objet.SetBackgroundColour(wx.Colour(Couleur_fond)) ## Application de la couleur du bouton

    def action(self, evt) :
        self.objet.Disable() ## Désactive le bouton après appui
        self.parent.lettre_utilisees += self.lettre ## ajout de la lettre du bouton aux lettres utilisées

        if self.lettre in self.parent.mot_a_trouver : ## Vérifie si la lettre est présente dans le mot à trouver
            self.lettre_correcte() ## action liée aux lettres correctes
        else :
            self.parent.nombre_erreur += 1 ## augmente le nombre d'erreur par 1
            self.parent.Affichage_image("image_pendu"+str(self.parent.nombre_erreur)+".png") ## actualise l'image en fonction du nombre d'erreur
            self.lettre_incorrecte() ## action liée aux lettres incorrectes

    def lettre_correcte(self) : ## En cas de bonne lettre
        self.objet.SetBackgroundColour('Green') ## Change la couleur du bouton en vert
        mot_incomplet = genere_tirets(self.parent.mot_a_trouver,self.parent.lettre_utilisees) ## Génère de nouveau le mot avec tirets/espaces et lettres trouvées
        self.parent.mot.SetLabel(mot_incomplet) ## Actualise le mot de l'objet texte 
        lettre_restantes = compte_restantes(self.parent.mot_a_trouver, self.parent.lettre_utilisees) ## caculce le nombre de lettres restantes à trouver
        if lettre_restantes == 0 : ## équivalent au mot étant totalement trouvé
            wx.MessageBox("Vous avez gagné félicitations !!!") ## Affiche un message de victoire
            self.parent.parent.Ecran_Menu() ## "Renvoi" à l'écran de menu

    def lettre_incorrecte(self): ## En cas de mauvaise lettre
        self.objet.SetBackgroundColour('Red') ## change la couleur du bouton en rouge
        if self.parent.nombre_erreur == 11 : ## vérifie si le dessin du pendu est complet ou non| 11 correspond au nombres d'étapes maximales du dessin
            wx.MessageBox("Vous avez perdu... Le mot était : {}".format(self.parent.mot_a_trouver)) ## Affiche un message de défaite en y révélant le mot que l'on cherchait
            self.parent.parent.Ecran_Menu() ## "Renvoi" à l'écran de menu

            
def format_mot(mot):
    ## Remplace les caractères accentués par les caractères non-accentués équivalents
    mot = ''.join( ( l for l in unicodedata.normalize("NFD", mot) if unicodedata.category(l) != "Mn") )
    ## Définition d'un mot vide pour y ajouter les lettres formatéesq au fur et à mesure
    mot_formate = ''
    ## Met tout les caractèrs du mot en majuscules puis remplace le OE spéciale par deux lettres distinctes
    ## Parcours chaque caractère/lettre du mot
    for L in mot.upper().replace("Œ" , "OE") :
        ## Vérifie si le cractère du mot est une lettre ou un tiret puisque l'on souhaite garder les tirets présents
        if L.isalpha() or L == "-":
            ## Ajoute la lettre au mot formaté final
            mot_formate += L
    ## Retourne le mot formaté 
    return mot_formate


def choix_mot() :
    """ fonction ouvrant un fichier texte dont l'adresse absolue ou relative
    est passée en argument sous la forme d'une chaine de caractère
    et renvoyant une chaine de caractère issue d'une ligne aléatoire du fichier
    """
    with open(adresse_fichier,'r', encoding='utf8') as file :
        mot = choice([m for m in file.readlines()]).replace('\n', '').strip()
    return format_mot(mot)


def genere_tirets(mot_a_trouver, lettres_utilisees) :
    # creation du mot a completé
    mot_incomplet = '_ ' * len(mot_a_trouver)
    # parcours par le nombre de caractère du mot
    for i in range(len(mot_a_trouver)):
        # ajoute les '-' au mot à affiché 
        if mot_a_trouver[i] == '-':
            mot_incomplet = mot_incomplet[:i*2] +'- '+mot_incomplet[i*2+2:]
        else:
            for u in lettres_utilisees:
                if mot_a_trouver[i] == u:# ajoute la lettre au mot à affiché si elle a été utilisée
                    mot_incomplet = mot_incomplet[:i*2] +u+' '+mot_incomplet[i*2+2:]    
    return mot_incomplet


def compte_restantes(mot_a_trouver, lettres_utilisees) :
    ## Iniatialise le nombre de lettre trouvée à 0
    lettres_trouvees = 0
    ## Parcours chaque lettre utilisée
    for L in lettres_utilisees :
        ## Compte le nombre de lettre présente dans le mot à trouver et ajoute ce nombre au nombre de lettres trouvées
        lettres_trouvees += mot_a_trouver.count(L)
    ## calcul le nombre de lettres restantes de lettres à trouver
    ## retire le nombre de lettres trouvées au nombre de lettre du mot à trouver et le nombre de tirets dans le mot
    lettres_restantes = len(mot_a_trouver) - lettres_trouvees - mot_a_trouver.count("-")
    ## renvoi le nombre de lettres à trouver estantes 
    return lettres_restantes


def aide(mot, lettre_utiliser):
    alf = alphabet #creation d'un deuxième alphabet modifiable/pour garder le premier intact
    for u in lettre_utiliser:
        alf = alf.replace(u, '') # supprime les lettres utilisées
    for k in mot:
        alf = alf.replace(k, '') # supprime les lettres du mot
    lettres_restantes = len(alf)
    a = '' # initialise la variable de retour
    while len(a) < min(3 ,lettres_restantes ) : ## pour renvoyer jusqu'à 3 lettres
        j = randint(0, len(alf)-1)# une position de lettre au hasard
        a += alf[j] # ajoute la lettre à la variable a
        alf = alf.replace(alf[j], '') #supprime la lettre de l'alphabet
    return a

#---- ------------------
#---- ------------------
#---- ------------------

if __name__ == "__main__" :
    app = wx.App(False)
    frame = Frame(None, "Jeu du pendu")
    frame.Show()
    app.MainLoop()

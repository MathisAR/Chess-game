import time
from tkiteasy import *
import random
from math import *


class damier():
    def __init__(self):
        self.tableau = [[None for i in range(8)] for y in range(8)]
        self.pieces_blanches = []
        self.pieces_noires = []
        self.dictionnaire = {}
        self.objet_damier = {}
        self.echec2 = None

        self.dicoEchec = {}
        self.condition = False


        self.temps1 = 1200
        self.temps2 = 1200

        self.tempsfin1 = time.time() + 1200
        self.tempsfin2 = time.time() + 1200


    def afficherTableau(self):
        for i in range(8):
            print(self.tableau[i])

    def recupPiece(self,x,y):
        if  -1 < x < 8 and -1 < y < 8 :
            return self.tableau[x][y]
        else:
            return False

    def initialisationPieces(self):

        #Initialisation des pieces noires
        self.tableau[0][0] = tour("black", (0, 0))
        self.tableau[0][1] = cavalier("black", (0, 1))
        self.tableau[0][2] = fou("black", (0, 2))
        self.tableau[0][3] = roi("black",(0,3))
        self.tableau[0][4] = reine("black", (0, 4))
        self.tableau[0][5] = fou("black", (0, 5))
        self.tableau[0][6] = cavalier("black", (0, 6))
        self.tableau[0][7] = tour("black",(0,7))

        for i in range(8):
            self.tableau[1][i] = pion("black",(1,i))

        # Initialisation des pieces noires
        self.tableau[7][0] = tour("white", (7, 0))
        self.tableau[7][1] = cavalier("white", (7, 1))
        self.tableau[7][2] = fou("white", (7, 2))
        self.tableau[7][3] = roi("white", (7, 3))
        self.tableau[7][4] = reine("white", (7, 4))
        self.tableau[7][5] = fou("white", (7, 5))
        self.tableau[7][6] = cavalier("white", (7, 6))
        self.tableau[7][7] = tour("white", (7, 7))

        for i in range(8):
            self.tableau[6][i] = pion("white", (6, i))




        #Ajout de chaque piece dans leurs listes respecitves
        #On ajoute le roi en premier pour permettre de retrouver la position du roi plus facilement

        self.pieces_noires.append(self.tableau[0][3])
        self.pieces_blanches.append(self.tableau[7][3])
        for i in range(2):
            for y in range(8):
                if (i,y) != (0,3): #verifie de pas mettre deux fois le roi
                    self.pieces_noires.append(self.tableau[i][y])

        for i in range(2):
            for y in range(8):
                if (i,y) != (7,3):
                    self.pieces_blanches.append(self.tableau[i+6][y])
        for i in range(4):
            for y in range(8):
                self.tableau[i+2][y] = vide((i+2,y))


    def initialisationGraphique(self):

        self.g = ouvrirFenetre(600, 750)

        #Initialisation Plateau
        for y in range(8):
            for i in range(8):
                couleur = "#EEEED2" if (y + i) % 2 == 0 else "#769656"
                self.objet_damier[(y, i)] = self.g.dessinerRectangle(y * 75, (75 * i) + 75, 75, 75, couleur)

        #Initialisation Piece

        for i in range(8):
            for y in range(8):
                if self.tableau[y][i].nom != "vide":
                     mot = f"{self.tableau[y][i].couleur[0]}{self.tableau[y][i].objet}.png"
                     obj = self.g.afficherImage(i * 75, (y * 75) + 75, mot, 75, 75)
                     self.dictionnaire[obj] = self.tableau[y][i]


        self.objTemps1 = self.g.afficherTexte("20 : 00",488,700)
        self.objTemps2 = self.g.afficherTexte("20 : 00", 488, 45)





    def changementCouleurDebut(self, piece, couleur):
        x, y = piece.position
        objDamier = self.objet_damier[(y, x)]

        if couleur == "white":
            self.g.changerCouleur(objDamier, ("#FFD700"))
        else:
            self.g.changerCouleur(objDamier, ("#FF4500"))


    def changementCouleurFin(self, piece1):
        x, y = piece1.position
        couleur = "#EEEED2" if (y + x) % 2 == 0 else "#769656"
        self.g.changerCouleur(self.objet_damier[(y, x)], couleur)



    def piece1(self, couleur):

        piece1 = False

        while piece1 is False:
            clic = self.attendreClic2(couleur)
            x = clic.x // 75
            y = (clic.y - 75) // 75

            if 600 >= clic.x >= 0 and 675 >= clic.y >= 75 and self.tableau[y][x].nom != "vide" and self.tableau[y][x].couleur == couleur:
                obj1 = self.g.recupererObjet(clic.x, clic.y)
                piece1 = self.tableau[y][x]

        return piece1, obj1

    def piece2(self, couleur):

        clic = self.attendreClic2(couleur)
        x = clic.x // 75
        y = (clic.y - 75) // 75


        if 675 < clic.y or clic.y < 75:
            return False, False
        elif self.tableau[y][x].nom == "vide":
            return self.tableau[y][x], None
        elif self.tableau[y][x].couleur == self.inverseCouleur(couleur):
            obj2 = self.g.recupererObjet(clic.x, clic.y)
            return self.tableau[y][x], obj2
        elif self.tableau[y][x].couleur == couleur:
            obj1 = self.g.recupererObjet(clic.x, clic.y)
            return self.tableau[y][x], obj1



    def renvoiePieces(self, couleur, piece1 = None, obj1 = None):

        if piece1 is None:
            piece1, obj1 = self.piece1(couleur)

        self.changementCouleurDebut(piece1,couleur)
        piece2, obj2 = self.piece2(couleur)

        if piece2 == False:
            self.changementCouleurFin(piece1)
            return self.renvoiePieces(couleur)
        elif piece1.couleur == piece2.couleur:
            self.changementCouleurFin(piece1)
            return self.renvoiePieces(couleur, piece2, obj2)
        self.changementCouleurFin(piece1)
        return piece1, obj1, piece2, obj2



    def ValideDeplacement(self, piece1, piece2, couleur):

        liste = piece1.deplacements_possibles()

        if piece2.position in liste:

            x, y = piece1.position
            self.tableau[x][y] = vide((x, y))
            self.tableau[piece2.position[0]][piece2.position[1]] = piece1
            piece1.position = piece2.position

            if piece2.nom != "vide":
                if couleur == "white":
                    self.pieces_noires.remove(piece2)
                else:
                    self.pieces_blanches.remove(piece2)

            if self.echec(couleur) is False:
                r, z = (piece2.position[0] - x) * 75, (piece2.position[1] - y) * 75
                return True, r, z

            else:
                self.tableau[x][y] = piece1
                piece1.position = (x, y)
                self.tableau[piece2.position[0]][piece2.position[1]] = piece2

                if piece2.nom != "vide":
                    if couleur == "white":
                        self.pieces_noires.append(piece2)
                    else:
                        self.pieces_blanches.append(piece2)
                return False, False, False
        return False, False, False

    def attendreClic2(self, couleur):

        clic = None
        while clic == None:
            self.g.pause(0.1)
            self.ActualisationTemps(couleur)
            clic = self.g.recupererClic()
        return clic

    def ActualisationTemps(self, couleur):

        if couleur == "white":
            tempsfin = self.tempsfin1
        else:
            tempsfin = self.tempsfin2

        tempsActuel = time.time()
        tempsRestant = (tempsfin - tempsActuel)
        minute = (tempsfin - tempsActuel) // 60
        seconde = tempsRestant - minute * 60

        if seconde < 10:
            seconde = f"0{int(seconde)}"
        else:
            seconde = int(seconde)

        if couleur == "white":

            self.g.changerTexte(self.objTemps1, f"{int(minute)} : {seconde}")
            self.g.actualiser()

            x = (self.temps1 - tempsRestant)
            self.temps1 -= x
            self.tempsfin2 += x

        else:
            self.g.changerTexte(self.objTemps2, f"{int(minute)} : {seconde}")
            self.g.actualiser()

            x = (self.temps2 - tempsRestant)
            self.temps2 -= x
            self.tempsfin1 += x


    def jeu(self,couleur):

        piece1, obj1, piece2, obj2 = self.renvoiePieces(couleur)
        condition, depla_x, depla_y = self.ValideDeplacement(piece1, piece2, couleur)

        if condition == True:

            if self.condition == True:
                self.g.supprimer(self.dictionnaire[1])
                self.g.supprimer(self.dictionnaire[2])




            self.g.supprimer(obj1)
            mot = f"{piece1.couleur[0]}{piece1.objet}.png"
            if obj1 != None:
                del self.dictionnaire[obj1]
            obj = self.g.afficherImage((piece1.position[1] * 75), (piece1.position[0] * 75) + 75, mot, 75, 75)
            self.dictionnaire[obj] = self.tableau[piece1.position[0]][piece1.position[1]]

            if piece2.nom != "vide":
                self.g.supprimer(obj2)
            if piece1.nom == "pion":
                self.pionExtremité(piece1,obj)
            self.g.actualiser()
            if self.echec(self.inverseCouleur(couleur)) is True:

                self.condition = True
                self.dictionnaire[1] = self.g.dessinerRectangle(300,27,80,20,"red")
                self.dictionnaire[2] = self.g.afficherTexte("ECHEC", 340, 35, "white",10)

                if self.echecEtMat(self.inverseCouleur(couleur)) is True:
                    self.g.supprimer(self.dictionnaire[2])
                    self.dictionnaire[2] = self.g.afficherTexte("ECHEC ET MAT", 340, 35, "white", 10)



            self.jeu(self.inverseCouleur(couleur))


        else:
            self.jeu(couleur)





    def pionExtremité(self, piece1, obj1):
        condition = False
        if piece1.nom == "pion" and piece1.couleur == "white" and piece1.position[0] == 0:
            condition = True
        elif piece1.nom == "pion" and piece1.couleur == "black" and piece1.position[0] == 7:
            condition = True

        if condition == True:
            piece = self.affichageGraphique(piece1.couleur)

            self.g.supprimer(obj1)
            if piece == "reine":
                self.tableau[piece1.position[0]][piece1.position[1]] = reine(piece1.couleur,piece1.position)
                self.modificationPiecePion(piece1)
            elif piece == "tour":
                self.tableau[piece1.position[0]][piece1.position[1]] = tour(piece1.couleur, piece1.position)
                self.modificationPiecePion(piece1)
            elif piece == "cavalier":
                self.tableau[piece1.position[0]][piece1.position[1]] = cavalier(piece1.couleur, piece1.position)
                self.modificationPiecePion(piece1)
            else:
                self.tableau[piece1.position[0]][piece1.position[1]] = fou(piece1.couleur, piece1.position)
                self.modificationPiecePion(piece1)

    def modificationPiecePion(self,piece1):

        mot = f"{piece1.couleur[0]}{self.tableau[piece1.position[0]][piece1.position[1]].objet}.png"
        obj = self.g.afficherImage((piece1.position[1] * 75), (piece1.position[0] * 75) + 75, mot, 75, 75)
        self.dictionnaire[obj] = self.tableau[piece1.position[0]][piece1.position[1]]

        if piece1.couleur == "white":
            self.pieces_blanches.remove(piece1)
            self.pieces_blanches.append(self.tableau[piece1.position[0]][piece1.position[1]])
        else:
            self.pieces_noires.remove(piece1)
            self.pieces_noires.append(self.tableau[piece1.position[0]][piece1.position[1]])
    def affichageGraphique(self,couleur):
        if couleur == "white":

            reine = self.g.afficherImage(170, 20, "wQ.png", 50, 50)
            cavalier = self.g.afficherImage(240, 20, "wKN.png", 50, 50)
            tour = self.g.afficherImage(310, 20, "wR.png", 50, 50)
            fou = self.g.afficherImage(390, 20, "wB.png", 50, 50)
            liste = [reine, cavalier, tour, fou]

        else:

            reine = self.g.afficherImage(170, 20, "bQ.png", 50, 50)
            cavalier = self.g.afficherImage(240, 20, "bKN.png", 50, 50)
            tour = self.g.afficherImage(310, 20, "bR.png", 50, 50)
            fou = self.g.afficherImage(390, 20, "bB.png", 50, 50)
            liste = [reine, cavalier, tour, fou]


        obj1 = self.g.dessinerRectangle(0, 0, 600, 75, "red")
        if couleur == "white":
            obj2 = self.g.afficherTexte("Blanc choisissez votre piece", 310, 14, "white", 16)
        else:
            obj2 = self.g.afficherTexte("Noir choisissez votre piece", 310, 14, "white", 16)

        obj = None
        while obj not in liste:

            self.g.changerCouleur(obj1, "red")
            for i in liste:
                self.g.placerAuDessus(i)
            self.g.placerAuDessus(obj2)
            self.g.actualiser()
            time.sleep(0.5)

            self.g.changerCouleur(obj1, "black")
            for i in liste:
                self.g.placerAuDessus(i)
            self.g.placerAuDessus(obj2)
            self.g.actualiser()
            time.sleep(0.5)

            clic = self.g.recupererClic()
            if clic != None:
                obj = self.g.recupererObjet(clic.x,clic.y)


        for i in liste:
            self.g.supprimer(i)
        self.g.supprimer(obj1)
        self.g.supprimer(obj2)
        self.g.actualiser()

        if obj == reine:
            return "reine"
        elif obj == fou:
            return "fou"
        elif obj == tour:
            return "tour"
        else:
            return "cavalier"




    def inverseCouleur(self,couleur):
        if couleur == "white":
            return "black"
        return "white"

    def echec(self, couleur):

        if couleur == "white":
            liste = self.pieces_noires
            roi = self.pieces_blanches[0]
        else:
            liste = self.pieces_blanches
            roi = self.pieces_noires[0]

        for i in liste:
            if i.nom != "pion":
                for y in i.deplacements_possibles():
                    if y == roi.position:
                        return True
            else:
                for y in i.prise_en_passant_pion():
                    if y == roi.position:
                        return True
        return False

    def echecEtMat(self, couleur):
        if couleur == "white":
            liste = self.pieces_blanches
            roi = self.pieces_blanches[0]
        else:
            liste = self.pieces_noires
            roi = self.pieces_noires[0]

        for i in liste:
            for y in i.deplacements_possibles():
                print(y,"y")
                print(y[0])
                z = y[0]
                t = y[1]

                x, y = i.position

                piece2 = self.recupPiece(z,t)
                condition = self.ValideDeplacement(i,piece2,couleur)[0]

                self.tableau[x][y] = i
                i.position = (x, y)
                self.tableau[piece2.position[0]][piece2.position[1]] = piece2

                if piece2.nom != "vide":
                    if couleur == "white":
                        self.pieces_noires.append(piece2)
                    else:
                        self.pieces_blanches.append(piece2)
                if condition is True:
                    print("pas ecehc")

                    return False
        print("echec et mat")
        return True














class piece():

    def __init__(self, couleur, position, nom, objet):
        self.couleur = couleur
        self.position = position
        self.nom = nom
        self.objet = objet

class cavalier(piece):
    def __init__(self, couleur, position):
        super().__init__(couleur, position, "cavalier","KN")

    def deplacements_possibles(self):

        liste = []
        deplacements_cavalier = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]

        for x, y in deplacements_cavalier:

            nx = self.position[0] + x
            ny = self.position[1] + y
            piece = damier.recupPiece(nx, ny)

            if piece is False:
                pass
            elif piece.nom == "vide":
                liste.append((nx, ny))
            elif piece.couleur != self.couleur:
                liste.append((nx, ny))
        return liste

class tour(piece):
    def __init__(self, couleur, position):
        super().__init__(couleur, position, "tour","R")

    def deplacements_possibles(self):

        liste = []
        deplacements_tour = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        pos1, pos2 = self.position

        for x, y in deplacements_tour:

            nx = pos1 + x
            ny = pos2 + y
            piece = damier.recupPiece(nx, ny)

            if piece is False:
                pass

            elif piece.nom == "vide":
                while piece is not False and piece.nom == "vide":

                    liste.append((nx, ny))

                    nx += x
                    ny += y
                    piece = damier.recupPiece(nx, ny)




                if piece is not False and self.couleur != piece.couleur:
                    liste.append((nx, ny))

            elif piece is False:
                pass

            elif piece.couleur != self.couleur:
                liste.append((nx, ny))
        return liste


class fou(piece):
    def __init__(self, couleur, position):
        super().__init__(couleur, position, "fou","B")

    def deplacements_possibles(self):

        liste = []
        deplacements_fou = [(1, -1), (1, 1), (-1, -1), (-1, 1)]
        pos1, pos2 = self.position

        for x, y in deplacements_fou:

            nx = pos1 + x
            ny = pos2 + y
            piece = damier.recupPiece(nx, ny)

            if piece is False:
                pass
            elif piece.nom == "vide":
                while piece is not False and piece.nom == "vide":
                    liste.append((nx, ny))

                    nx += x
                    ny += y
                    piece = damier.recupPiece(nx, ny)



                if piece is not False and self.couleur != piece.couleur:
                    liste.append((nx, ny))

            elif piece is False:
               pass

            elif piece.couleur != self.couleur:
                liste.append((nx, ny))

        return liste


class pion(piece):
    def __init__(self, couleur, position):
        super().__init__(couleur, position, "pion","P")

    def prise_en_passant_pion(self):

        liste = []
        x, y = self.position

        if self.couleur == "black":
            liste_deplacements = 1
        else:
            liste_deplacements = -1

        piece2 = damier.recupPiece(x + liste_deplacements, y + 1)
        piece3 = damier.recupPiece(x + liste_deplacements, y - 1)

        if piece2 is not False and piece2.nom != "vide" and piece2.couleur != self.couleur:
            liste.append(piece2.position)
        if piece3 is not False and piece3.nom != "vide" and piece3.couleur != self.couleur:
            liste.append(piece3.position)
        return liste

    def deplacements_possibles(self):

        liste = self.prise_en_passant_pion()
        x, y = self.position

        if self.couleur == "black":
            liste_deplacements = [1, 1, 2]
        else:
            liste_deplacements = [-1, 6, -2]

        piece1 = damier.recupPiece(x + liste_deplacements[0], y)

        if piece1 is False:
            pass
        elif piece1.nom == "vide":
            liste.append((x + liste_deplacements[0], y))

        if x == liste_deplacements[1]:
            piece4 = damier.recupPiece(x + liste_deplacements[2], y)
            if piece4.nom == "vide":
                liste.append((x + liste_deplacements[2], y))

        return liste

class roi(piece):
    def __init__(self, couleur, position):
        super().__init__(couleur, position, "roi","Q")

    def deplacements_possibles(self):

        liste = []
        deplacements_roi = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        for x, y in deplacements_roi:

            nx = self.position[0] + x
            ny = self.position[1] + y

            piece = damier.recupPiece(nx, ny)

            if piece is False:
                pass
            elif piece.nom == "vide":
                liste.append((nx, ny))
            elif piece.couleur != self.couleur:
                liste.append((nx, ny))
        return liste


class reine(piece):
    def __init__(self, couleur, position):
        super().__init__(couleur, position, "reine","K")

    def deplacements_possibles(self):

        deplacements_tour = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        deplacements_fou = [(1, -1), (1, 1), (-1, -1), (-1, 1)]

        liste1 = self.deplacements_lineaires(deplacements_tour)
        liste2 = self.deplacements_lineaires(deplacements_fou)

        if liste1 is not None:
            for i in range(len(liste1)):
                liste2.append(liste1[i])

        return liste2

    def deplacements_lineaires(self, liste_deplacement):

        liste = []
        pos1, pos2 = self.position

        for x, y in liste_deplacement:

            nx = pos1 + x
            ny = pos2 + y
            piece = damier.recupPiece(nx, ny)

            if piece is False:
                pass


            elif piece.nom == "vide":  #piece dans la diagonale pour le fou est vide, on regarde la diagonale d'encore apres

                while piece is not False and piece.nom == "vide":
                    liste.append((nx, ny))

                    nx += x
                    ny += y
                    piece = damier.recupPiece(nx, ny)


                if piece is not False and self.couleur != piece.couleur:
                    liste.append((nx, ny))

            elif piece.couleur != self.couleur:
                liste.append((nx,ny))

        return liste

class vide(piece):
    def __init__(self, position):
        super().__init__(None, position, "vide", "")


damier = damier()   
damier.initialisationPieces()
damier.initialisationGraphique()
damier.jeu("white")


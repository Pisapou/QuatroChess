import pygame

def co_valides(i,j) :
    return i >= 0 and j >= 0 and i < N and j < N

# coucou

class Piece :

    # Chaque pièce soit avoir les fonctions : signature, coups_jouables, valeur

    def __init__(self, i, j, joueur, sens) :
        self.i = i 
        self.j = j
        self.sens = sens # Un tuple qui indique le sens, par exemple (0,1) veut dire vers à droite
        self.joueur = joueur # numéroté de 1 à 4
        return None
    
    def dessine(self) :
        if self.joueur == 1 : # Rouge
            return "\033[91m" + self.signature() + "\033[0m"
        if self.joueur == 2 : # Vert
            return "\033[92m" + self.signature() + "\033[0m"
        if self.joueur == 3 : # Jaune
            return "\033[93m" + self.signature() + "\033[0m"
        if self.joueur == 4 : # Bleu
            return "\033[94m" + self.signature() + "\033[0m"
        else :
            return "@"
    
class Pion(Piece) :
    def signature(self) :
        return "P"
    
    def coups_jouables(self) :
        res = []
        if (co_valides(self.i + self.sens[0], self.j + self.sens[1]) and plateau[self.i + self.sens[0]][self.j + self.sens[1]].est_vide()) : # avance classique
            res.append((self.i + self.sens[0], self.j + self.sens[1]))
        if (self.sens[0] == 0) : # on se déplace verticalement
            if co_valides(self.i + 1, self.j + self.sens[1]) and not (plateau[self.i + 1][self.j + self.sens[1]].est_vide()) and (plateau[self.i + 1][self.j + self.sens[1]].contenu.joueur != plateau[self.i][self.j].contenu.joueur) :
                res.append((self.i + 1, self.j + self.sens[1]))
            if co_valides(self.i - 1 , self.j + self.sens[1]) and not (plateau[self.i - 1][self.j + self.sens[1]].est_vide()) and (plateau[self.i - 1][self.j + self.sens[1]].contenu.joueur != plateau[self.i][self.j].contenu.joueur) :
                res.append((self.i - 1, self.j + self.sens[1]))
        if (self.sens[1] == 0) : # on se déplace horizontalement
            if co_valides(self.i + self.sens[0], self.j + 1) and not (plateau[self.i + self.sens[0]][self.j + 1].est_vide()) and (plateau[self.i + self.sens[0]][self.j + 1].contenu.joueur != plateau[self.i][self.j].contenu.joueur) :
                res.append((self.i + self.sens[0], self.j + 1))
            if co_valides(self.i + self.sens[0], self.j - 1) and not (plateau[self.i + self.sens[0]][self.j - 1].est_vide()) and (plateau[self.i + self.sens[0]][self.j - 1].contenu.joueur != plateau[self.i][self.j].contenu.joueur) :
                res.append((self.i + self.sens[0], self.j - 1))
        return res
    
    def valeur(self) :
        return 1
    
class Cavalier(Piece) :
    def signature(self) :
        return 'C'

    def valeur(self) :
        return 2
    
    def coups_jouables(self) :
        res = []
        m = [(-2,-1), (-2, +1), (-1, -2), (-1, +2), (1, -2), (1, +2), (2, -1), (2, +1)]
        for couple in m :
            it = self.i + couple[0]
            jt = self.j + couple[1]
            if co_valides(it, jt) and (plateau[it][jt].est_vide() or (plateau[it][jt].contenu.joueur != plateau[self.i][self.j].contenu.joueur)) :
                res.append((it, jt))
        return res
                
class Fou(Piece) :
    def signature(self) :
        return 'F'

    def valeur(self) :
        return 2
    
    def coups_jouables(self) :
        res = []
        k1 = 1
        while co_valides(self.i+k1, self.j+k1) and (plateau[self.i+k1][self.j+k1].est_vide() or (plateau[self.i+k1][self.j+k1].contenu.joueur != plateau[self.i][self.j].contenu.joueur)) :
            res.append((self.i+k1, self.j+k1))
            k1 += 1
        k2 = -1
        while co_valides(self.i+k2, self.j+k2) and (plateau[self.i+k2][self.j+k2].est_vide() or (plateau[self.i+k2][self.j+k2].contenu.joueur != plateau[self.i][self.j].contenu.joueur)) :
            res.append((self.i+k2, self.j+k2))
            k2 -= 1
        k3 = 1
        while co_valides(self.i-k3, self.j+k3) and (plateau[self.i-k3][self.j+k3].est_vide() or (plateau[self.i-k3][self.j+k3].contenu.joueur != plateau[self.i][self.j].contenu.joueur)) :
            res.append((self.i-k3, self.j+k3))
            k3 += 1
        k4 = -1
        while co_valides(self.i-k4, self.j+k4) and (plateau[self.i-k4][self.j+k4].est_vide() or (plateau[self.i-k4][self.j+k4].contenu.joueur != plateau[self.i][self.j].contenu.joueur)) :
            res.append((self.i-k4, self.j+k4))
            k4 -= 1
        return res
    
class Tour(Piece) :
    def signature(self) :
        return 'T'

    def valeur(self) :
        return 2
    
    def coups_jouables(self) :
        res = []
        k1 = 1
        while co_valides(self.i+k1, self.j) and (plateau[self.i+k1][self.j].est_vide() or (plateau[self.i+k1][self.j].contenu.joueur != plateau[self.i][self.j].contenu.joueur)) :
            res.append((self.i+k1, self.j))
            k1 += 1
        k2 = -1
        while co_valides(self.i+k2, self.j) and (plateau[self.i+k2][self.j].est_vide() or (plateau[self.i+k2][self.j].contenu.joueur != plateau[self.i][self.j].contenu.joueur)) :
            res.append((self.i+k2, self.j))
            k2 -= 1
        k3 = 1
        while co_valides(self.i, self.j+k3) and (plateau[self.i][self.j+k3].est_vide() or (plateau[self.i][self.j+k3].contenu.joueur != plateau[self.i][self.j].contenu.joueur)) :
            res.append((self.i, self.j+k3))
            k3 += 1
        k4 = -1
        while co_valides(self.i, self.j+k4) and (plateau[self.i][self.j+k4].est_vide() or (plateau[self.i][self.j+k4].contenu.joueur != plateau[self.i][self.j].contenu.joueur)) :
            res.append((self.i, self.j+k4))
            k4 -= 1
        return res
    
class Roi(Piece) :
    def signature(self) :
        return 'R'

    def valeur(self) :
        return 3
    
    def coups_jouables(self) :
        res = []
        m = [(-1,-1), (-1,0), (-1,1), (0,-1), (0,1), (1,-1), (1,0),(1,1)]
        for couple in m :
            it = self.i + couple[0]
            jt = self.j + couple[1]
            if co_valides(it, jt) and (plateau[it][jt].est_vide() or (plateau[it][jt].contenu.joueur != plateau[self.i][self.j].contenu.joueur)) :
                res.append((it, jt))
        return res
        

class Case :
    def __init__(self, i, j) :
        self.contenu = None
        self.i = i
        self.j = j
        return None

    def est_vide(self) :
        return (self.contenu == None)
    
    def cont(self) :
        if self.est_vide() :
            return "."
        return self.contenu.signature()
    
    def arrive(self, pion) :
        self.contenu = pion
        return None
    
    def __str__(self):
        if self.est_vide() :
            return "."
        return self.contenu.dessine()
    
N = 4
    
plateau = [[Case(i,j) for j in range(N)] for i in range(N)]

plateau[0][0].arrive(Pion(0,0,1,(0,1)))
plateau[1][0].arrive(Pion(1,0,1,(0,1)))

plateau[0][N-1].arrive(Pion(0,N-1,2,(1,0)))
plateau[0][N-2].arrive(Pion(0,N-2,2,(1,0)))

plateau[N-2][N-1].arrive(Pion(N-2,N-1,3,(0,-1)))
plateau[N-1][N-1].arrive(Pion(N-1,N-1,3,(0,-1)))

plateau[N-1][0].arrive(Pion(N-1,0,4,(-1,0)))
plateau[N-1][1].arrive(Pion(N-1,1,4,(-1,0)))

plateau[1][1].arrive(Fou(1,1,1,(0,0)))

for i in range(N) :
    for j in range(N) :
        print(plateau[i][j], end = "  ")
    print("\n")

print(plateau[1][1].contenu.coups_jouables())

pygame.init()
screen = pygame.display.set_mode((500, 500))
board = pygame.transform.scale(pygame.image.load('PE/v1/sprites/chess_board.jpg').convert_alpha(), (500,500))

run = True

while run :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    screen.blit(board, (0,0))
    pygame.display.flip()

pygame.quit()
exit()
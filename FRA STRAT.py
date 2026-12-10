#OBJ:
#Simuler uen stratégie de couverture par FRA en gérant l'exposition aux taux d'interêt à l'aide de futures


import pandas as pd
import numpy as np

#assumptions

K= 0.025                #2.5% => Taux fixe du FRA 
N= 10_000_000           #Montant du Nominal du prêt 
tau=0.25                #durée de la période couverte 
t1=0.25                 #Date de début@
sigma=0.01              #Volatilité annuelle du taux forward 
r=0.02                  #2% => taux d'actualisation pour ramener la valeur future du FRA à adj
days=21                 #Nb de jours de la simulation (1 mois environ)
dt=1/252                #  252 j de trading
F0=0.0245 #2.45%        #Taux forward de départ
t=np.arange(days)*dt    #Créer un tableau de 21 dates


#fonction de valorisation du FRA
#Formule qui génère des taux forward qui bougent chaque jour de façon aléatoire totu en restant positif

Ft=F0* np.exp(-0.5*sigma**2*t + sigma * np.sqrt(t)* np.random.randn(len(t)))

#Formule du mouvement brownien géométrique =>stimule un taux d'intêret futur (Ft) qui fluctue de façon aléatoire tout en restant positif
#F0: le taux forward de départ (2,45%)
#np.exp = l'exponentielle -> garantie que les taux stimulés restent positifs
#-0.5 * sigma**2 * t= le petit ajustement qui évite que la moyenne des taux ne soit pas trop à la hausse à cause de l'exponentielle -> correctif
#sigma * np.sqrt(t= amplifie la Vol (le sigma) en fonction de la racine
#np.random.randn(len(t))= genere des nb aléatoire avec randn (loi normale) et len(t)= créer un nb exact et limité égal à la taille de t

######################################################################################################################################################


#Création de la fonction Fra_value
#Permet de nous dire day to day combien vaut le contrat et à quel point il est sensible aux variations de taux grace à la formuel du DV01 et du FRA à l'instant t

Vt = N * (Ft - K) * tau * np.exp(-r * (t1 - t))
#Valeur du FRA instant t

#Condition si F==K

def fra_value(F,K,r,t1,t,N,tau):
    if F == K:
        Vt=0.0
        dv01=0.0
    else:
        Vt= N*(F-K)*tau*np.exp(-r*(t1-t))
        dv01= -tau*Vt
    return Vt,dv01


V_0, dv01_0 = fra_value(Ft[0], K, r, t1, t[0], N, tau)
print("Jour 0 -> Valeur FRA :", V_0, "| DV01 :", dv01_0)




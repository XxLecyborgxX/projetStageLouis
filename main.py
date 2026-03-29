import matplotlib.pyplot as plt
import pandas
import argparse
from scipy.optimize import curve_fit
import numpy as np



table = []


tableTSNormalise = []
tableContrastes = []
S1tableTSNormalise = []
S1tableContrastes = []
globaltableTSNormalise = []
globaltableContrastes = []

def contraste(a, b):
    contraste = (a-b)/b
    return contraste
def normaliserTS(TS, BG, Suv70):
    tsNormalise = TS/(Suv70-BG)
    return tsNormalise
def EquationCourbe(x, k, a):
    result = k / x + a
    if args.verbose:
        print("----------------------------------------------------------------------------------------------------")
        print("")
        print(f"k = {k}, a = {a}, x = {x}, result = {result}")
        print("")
    return result
def InvertTable(Table):
    newtable = []
    for x in Table:
        x = 1/x
        newtable.append(x)
    print("--------------------------")
    print(newtable)
    return newtable

parser = argparse.ArgumentParser(description='Script permettant de faire un graphique')
parser.add_argument('-data', help="Fichier CSV avec donnees", required=True)
parser.add_argument('-v', '--verbose', action='store_true', help="Affiche des informations detaillees")
parser.add_argument('-v2', '--verbose2', action='store_true', help="Affiche des informations en tres detaillees")
parser.add_argument('-VG', '--ValeursGraphiques', action='store_true', help="Affiche des valeurs graphiques")
#parser.print_help()
args = parser.parse_args()

fichier = pandas.read_csv(args.data, sep=",")
'''fichierglobalts = fichier[['TS']]

S1Fichier = fichier[['Spheres'] == 'S1']


print (fichierglobalts)
globaltable = fichier.values.tolist()

tableS1 = S1Fichier.values.tolist()

if args.verbose:
    print (S1Fichier)
'''

for ligne in fichier.iloc:

    sphere = ligne.loc['Spheres']
    if sphere == 'S1':
        ts = ligne.loc['TS']
        bg = ligne.loc['SUVBgMoyen']
        suv70 = ligne.loc['suv70']
        tsnormalise = normaliserTS(float(ts), float(bg), float(suv70))
        Contraste = contraste(suv70, bg)
        S1tableTSNormalise.append(round(tsnormalise, 2))
        S1tableContrastes.append(round(Contraste, 2))
    else:
        ts = ligne.loc['TS']
        bg = ligne.loc['SUVBgMoyen']
        suv70 = ligne.loc['suv70']
        tsnormalise = normaliserTS(float(ts), float(bg), float(suv70))
        Contraste = contraste(suv70, bg)
        tableTSNormalise.append(round(tsnormalise, 2))
        tableContrastes.append(round(Contraste, 2))
        if args.verbose:
            print(f"TS : {ts}, Bg : {bg}, Suv70 : {suv70}, TsNormalise : {tsnormalise}")

            if args.verbose2:
                print(f"table TS Normalise : {tableTSNormalise}")
                print(f"table contrastes : {tableContrastes}")
    globaltableContrastes.append(Contraste)
    globaltableTSNormalise.append(tsnormalise)
x = tableContrastes
y = tableTSNormalise
sorted_x = sorted(x)
sorted_y = sorted(y)
popt, pcov = curve_fit(EquationCourbe, x, y)

S1x = S1tableContrastes
S1y = S1tableTSNormalise
S1sorted_x = sorted(S1x)
S1sorted_y = sorted(S1y)
S1popt, S1pcov = curve_fit(EquationCourbe, S1x, S1y)

globalx = globaltableContrastes
globaly= globaltableTSNormalise
globalsorted_x = sorted(globalx)
globalsorted_y = sorted(globaly)
globalpopt, globalpcov = curve_fit(EquationCourbe, globalx, globaly)

fit = np.linspace(min(tableContrastes), max(tableContrastes), num=100)
S1fit = np.linspace(min(S1tableContrastes), max(S1tableContrastes), num=100)
globalfit = np.linspace(min(globaltableContrastes), max(globaltableContrastes), num=100)

# 5 plus grosses spheres
plt.figure(figsize=(6.8, 4.2))
plt.plot(fit, EquationCourbe(fit, *popt), label=f'a = {round(min(popt), 3)}, k = {round(max(popt), 3)}')
plt.legend()
plt.scatter(tableContrastes, tableTSNormalise)
plt.xlabel('Contraste')
plt.ylabel('TS normalisé')



# global
plt.figure(figsize=(6.8, 4.2))
plt.plot(globalfit, EquationCourbe(globalfit, *globalpopt), color='green', label=f'a = {round(min(globalpopt), 3)}, k = {round(max(globalpopt), 3)}')
plt.legend()
plt.scatter(tableContrastes, tableTSNormalise)
plt.xlabel('Contraste')
plt.ylabel('TS normalisé')

# plus petite sphère
plt.figure(figsize=(6.8, 4.2))
plt.plot(S1fit, EquationCourbe(S1fit, *S1popt), color='red', label=f'a = {round(min(S1popt), 3)}, k = {round(max(S1popt), 3)}')
plt.legend()
plt.scatter(S1tableContrastes, S1tableTSNormalise)
plt.xlabel('Contraste')
plt.ylabel('TS normalisé')


if args.ValeursGraphiques:
    plt.xticks(tableContrastes, tableTSNormalise, rotation=45, size=8)

plt.show()


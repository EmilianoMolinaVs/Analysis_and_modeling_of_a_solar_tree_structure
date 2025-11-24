# Este código genera los mapas de calor con los datos de excel calculados por 
# "Análisis de la Hoja"

import matplotlib.pyplot as plt
import numpy as np
import math
import pandas as pd

def heatmap(data, row_labels, col_labels, ax = None,
            cbar_kw = {}, cbarlabel = "", **kwargs):

    if not ax:
      ax = plt.gca()

    im = ax.imshow(data, **kwargs)

    cbar = ax.figure.colorbar(im, ax = ax, **cbar_kw)
    cbar.ax.set_ylabel(cbarlabel, rotation = -90, va = "bottom")

    ax.set_xticks(np.arange(data.shape[1]), labels = col_labels)
    ax.set_yticks(np.arange(data.shape[0]), labels = row_labels)

    ax.tick_params(top = True, bottom = False,
                   labeltop = True, labelbottom = False)

    plt.setp(ax.get_xticklabels(), rotation = -30, ha = "right",
             rotation_mode = "anchor")

    ax.spines[:].set_visible(False)

    ax.set_xticks(np.arange(data.shape[1] + 1) - 0.5, minor = True)
    ax.set_yticks(np.arange(data.shape[0] + 1) - 0.5, minor = True)
    ax.grid(which = "minor", color = "w", linestyle = '-', linewidth = 0)
    ax.tick_params(which =  "minor", bottom = False, left = False)
    # ax.set_title("Power Density [$W/m^2$]", fontsize=14)
    ax.set_title("Angle [$Deg$]", fontsize=14)


    return im, cbar


def annotate_heatmap(im, data = None, valfmt="{x:.2f}",
                     textcolors = ("black", "white"),
                     threshold = None, **textkw):

    if not isinstance(data, (list, np.ndarray)):
        data = im.get_array()

    if threshold is not None:
        threshold = im.norm(threshold)
    else:
        threshold = im.norm(data.max())/2.

    kw = dict(horizontalalignment = "center",
              verticalalignment = "center")
    kw.update(textkw)

    if isinstance(valfmt, str):
        valfmt = matplotlib.ticker.StrMethodFormatter(valfmt)

    texts = []
    for i in range(data.shape[0]):
        for j in range(data.shape[1]):
            kw.update(color=textcolors[int(im.norm(data[i, j]) > threshold)])
            text = im.axes.text(j, i, valfmt(data[i, j], None), **kw)
            texts.append(text)

    return texts



#LA GRAFICA DE CALOR ESTA CONFIGURADA PARA INTERPRETAR LA DENSIDAD DE
#POTENCIA DEL ARCHIVO EXCEL

# Condiciones para el codigo Borrar4
archivo_excel = pd.read_excel("archivo_combinado.xlsx")

# values = archivo_excel['Densidad P'].values
values = archivo_excel["Angulo"].values


matriz = np.array(values)
longitud = len(matriz)
longitud = int(math.sqrt(longitud))
valores = []
k = 0

for i in range(longitud):
    valores.append([])
    for j in range(longitud):
        valores[i].append(values[k])
        k+=1

matriz = np.array(valores).reshape(longitud,longitud)

np.random.seed(2)

# Datos
data = matriz
limiteMinX = -10

i = limiteMinX

xlabs = []
ylabs = []

# Mapa de calor
fig2, ax = plt.subplots()
       
# heatmap(data, row_labels = xlabs, col_labels = ylabs, ax = ax, cmap = "PuRd", cbarlabel = r"Power Density [$W/m^2$]")

heatmap(data, row_labels = xlabs, col_labels = ylabs, ax = ax, cmap = "PuRd", cbarlabel = r"Angle")

fig2.savefig("MapaCalor60Grd.png", dpi = 900)








import numpy as np
import matplotlib.pyplot as plt

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

#Colores de las graficas
FONDO = "#1F2937"
FONDO_GRAFICA = "#293548"
TEXTO = "#E2E8F0"
AZUL = "#3B82F6"
VERDE = "#10B981"
NARANJA = "#F59E0B"


def preparar_grafica(panel):
    """Prepara el espacio y el lienzo de Matplotlib."""
    # Eliminar la gráfica anterior
    for elemento in panel.winfo_children():
        elemento.destroy()
    figura = Figure(
        figsize=(6, 3),
        dpi=100,
        facecolor=FONDO
    )
    eje = figura.add_subplot(111)
    eje.set_facecolor(FONDO_GRAFICA)
    eje.tick_params(colors=TEXTO, labelsize=8)
    eje.xaxis.label.set_color(TEXTO)
    eje.yaxis.label.set_color(TEXTO)
    eje.title.set_color(TEXTO)
    for borde in eje.spines.values():
        borde.set_color("#64748B")
    lienzo = FigureCanvasTkAgg(
        figura,
        master=panel
    )
    lienzo.draw()
    lienzo.get_tk_widget().pack(
        fill="both",
        expand=True,
        padx=10,
        pady=5
    )
    return eje, lienzo
def graficar_ecuacion(panel, a, b, c, raices, xv):
    """Dibuja la parábola de una ecuación cuadrática."""
    eje, lienzo = preparar_grafica(panel)
    # Rango horizontal alrededor del vértice
    margen = max(5, abs(xv) * 0.5)
    raices_reales = [
        raiz.real
        for raiz in raices
        if isinstance(raiz, (int, float, complex))
        and abs(complex(raiz).imag) < 1e-9
    ]
    if raices_reales:
        margen = max(
            margen,
            max(abs(raiz - xv) for raiz in raices_reales) + 2
        )
    x = np.linspace(
        xv - margen,
        xv + margen,
        400
    )
    y = a * x**2 + b * x + c
    # Parábola
    eje.plot(
        x,
        y,
        color=AZUL,
        linewidth=2.5,
        label="y = ax² + bx + c"
    )
    # Ejes coordenados
    eje.axhline(0, color=TEXTO, linewidth=0.8)
    eje.axvline(0, color=TEXTO, linewidth=0.8)
    # Vértice
    yv = a * xv**2 + b * xv + c
    eje.scatter(
        xv,
        yv,
        color=NARANJA,
        s=55,
        zorder=5,
        label="Vértice"
    )
    # Eje de simetría
    eje.axvline(
        xv,
        color=NARANJA,
        linestyle="--",
        alpha=0.7,
        linewidth=1
    )
    # Raíces reales
    for raiz in raices_reales:
        eje.scatter(
            raiz,
            0,
            color=VERDE,
            s=55,
            zorder=5,
            label="Raíz real" if raiz == raices_reales[0] else None
        )
    eje.set_title("Gráfica de la función cuadrática", fontsize=10)
    eje.set_xlabel("Eje X")
    eje.set_ylabel("Eje Y")
    eje.grid(
        True,
        color="#64748B",
        alpha=0.25
    )
    eje.legend(
        facecolor=FONDO,
        labelcolor=TEXTO,
        fontsize=7
    )
    eje.margins(y=0.15)
    lienzo.draw()
def graficar_desigualdad(panel, a, b, c, operador, raices):
    """Dibuja la solución de una desigualdad en la recta numérica."""
    eje, lienzo = preparar_grafica(panel)
    raices = sorted(raices)
    # Definir el rango de la recta numérica
    if raices:
        margen = max(3, abs(raices[-1] - raices[0]) * 0.5)
        minimo = raices[0] - margen
        maximo = raices[-1] + margen
    else:
        minimo, maximo = -8, 8
    eje.set_xlim(minimo, maximo)
    eje.set_ylim(-1, 1)
    # Recta numérica
    eje.axhline(
        0,
        color=TEXTO,
        linewidth=1.5
    )
    # Separar la recta en intervalos
    limites = [minimo] + raices + [maximo]
    def cumple_desigualdad(valor):
        resultado = a * valor**2 + b * valor + c
        if operador == "<":
            return resultado < 0
        if operador == ">":
            return resultado > 0
        if operador == "<=":
            return resultado <= 0
        if operador == ">=":
            return resultado >= 0
        return False
    # Resaltar los intervalos que cumplen
    for i in range(len(limites) - 1):
        izquierda = limites[i]
        derecha = limites[i + 1]
        punto_prueba = (izquierda + derecha) / 2
        if cumple_desigualdad(punto_prueba):
            eje.plot(
                [izquierda, derecha],
                [0, 0],
                color=VERDE,
                linewidth=8,
                solid_capstyle="butt"
            )
    # Cuando no hay raíces, comprobar toda la recta
    if not raices and cumple_desigualdad(0):
        eje.plot(
            [minimo, maximo],
            [0, 0],
            color=VERDE,
            linewidth=8,
            solid_capstyle="butt"
        )
    # Marcar los puntos críticos
    incluye_raiz = operador in ("<=", ">=")
    for raiz in raices:
        eje.scatter(
            raiz,
            0,
            s=75,
            facecolors=VERDE if incluye_raiz else FONDO_GRAFICA,
            edgecolors=VERDE,
            linewidths=2,
            zorder=5
        )
        eje.annotate(
            f"{raiz:.2f}",
            (raiz, 0),
            xytext=(0, 15),
            textcoords="offset points",
            color=TEXTO,
            ha="center",
            fontsize=8
        )
    eje.set_title(
        f"Solución de la desigualdad: {operador}",
        fontsize=10
    )
    eje.set_yticks([])
    eje.set_xlabel("Recta numérica")
    eje.grid(
        axis="x",
        color="#64748B",
        alpha=0.25
    )
    eje.tick_params(axis="x", colors=TEXTO)
    lienzo.draw()

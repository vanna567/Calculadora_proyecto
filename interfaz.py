
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk

from ecuaciones import calcular_raices, calcular_vertice
from desigualdades import resolver_desigualdad
from validaciones import convertir_numero, validar_coeficientes

from graficas import graficar_ecuacion, graficar_desigualdad


class Calculadora:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Python y las matemáticas | Calculadora Matemática")
        self.ventana.geometry("1050x750")
        self.ventana.minsize(850, 650)

        # COLORES
        self.azul = "#2563EB"
        self.azul_hover = "#1D4ED8"
        self.fondo = "#111827"
        self.tarjeta = "#1F2937"
        self.tarjeta_secundaria = "#293548"
        self.verde = "#10B981"

        # VENTANA
        self.ventana.configure(fg_color=self.fondo)
        self.crear_interfaz()

    # ESTRUCTURA PRINCIPAL

    def crear_interfaz(self):

        # ENCABEZADO

        encabezado = ctk.CTkFrame(
self.ventana,
            fg_color=self.tarjeta,
            corner_radius=0,
            height=95
        )

        encabezado.pack(fill="x")
        encabezado.pack_propagate(False)

        ctk.CTkLabel(
            encabezado,
            text="MathLab",
            font=("Arial", 25, "bold"),
            text_color="white"
        ).pack(anchor="w", padx=25, pady=(15, 0))

        ctk.CTkLabel(
            encabezado,
            text="Calculadora de ecuaciones cuadráticas y desigualdades",
            font=("Arial", 12),
            text_color="#94A3B8"
        ).pack(anchor="w", padx=25)

        # CONTENEDOR PRINCIPAL

        principal = ctk.CTkFrame(
            self.ventana,
            fg_color="transparent"
        )
        principal.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )
        principal.grid_columnconfigure(0, weight=1)
        principal.grid_columnconfigure(1, weight=2)
        principal.grid_rowconfigure(1, weight=1)

        # PANEL DE ENTRADA

        panel_entrada = ctk.CTkFrame(
            principal,
            fg_color=self.tarjeta,
            corner_radius=18
        )

        panel_entrada.grid(
            row=0,
            column=0,
            rowspan=2,
            sticky="nsew",
            padx=(0, 12)
        )
        self.crear_panel_entrada(panel_entrada)

        # PANEL DE RESULTADOS

        self.panel_resultado = ctk.CTkFrame(
            principal,
            fg_color=self.tarjeta,
            corner_radius=18
        )
        self.panel_resultado.grid(
            row=0,
            column=1,
            sticky="nsew",
            pady=(0, 12)
        )
        self.crear_panel_resultado()

        # PANEL DE GRÁFICAS

        self.panel_grafica = ctk.CTkFrame(
            principal,
            fg_color=self.tarjeta,
            corner_radius=18
        )
        self.panel_grafica.grid(
            row=1,
            column=1,
            sticky="nsew"
        )
        self.crear_panel_grafica()


    # PANEL DE ENTRADA
    def crear_panel_entrada(self, panel):
        panel.configure(
            border_width=1,
            border_color="#374151"
        )
        titulo = ctk.CTkLabel(
            panel,
            text="DATOS DE ENTRADA",
            font=("Arial", 15, "bold"),
            text_color="white"
        )
        titulo.pack(
            anchor="w",
            padx=20,
            pady=(25, 20)
        )

        # TIPO DE OPERACIÓN

        ctk.CTkLabel(
            panel,
            text="Tipo de operación",
            font=("Arial", 12),
            text_color="#CBD5E1"
        ).pack(anchor="w", padx=20, pady=(0, 7))
        self.tipo_operacion = tk.StringVar(
            value="Ecuación cuadrática"
        )
        self.selector_tipo = ctk.CTkComboBox(
            panel,
            variable=self.tipo_operacion,
            values=[
                "Ecuación cuadrática",
                "Desigualdad"
            ],
            state="readonly",
            height=40,
            corner_radius=10,
            border_color="#475569",
            button_color=self.azul,
            button_hover_color=self.azul_hover
        )
        self.selector_tipo.pack(
            fill="x",
            padx=20,
            pady=(0, 25)
        )
        self.selector_tipo.configure(
            command=self.cambiar_operacion
        )

        # COEFICIENTES

        ctk.CTkLabel(
            panel,
            text="Coeficientes",
            font=("Arial", 12, "bold"),
            text_color="#CBD5E1"
        ).pack(anchor="w", padx=20, pady=(0, 10))
        self.entradas = {}
        for nombre in ("a", "b", "c"):
            fila = ctk.CTkFrame(
                panel,
                fg_color="transparent"
            )
            fila.pack(
                fill="x",
                padx=20,
                pady=7
            )
            ctk.CTkLabel(
                fila,
                text=nombre,
                font=("Arial", 15, "bold"),
                text_color="#60A5FA",
                width=25
            ).pack(side="left")
            entrada = ctk.CTkEntry(
                fila,
                placeholder_text=f"Coeficiente {nombre}",
                height=42,
                corner_radius=10,
                border_width=1,
                border_color="#475569",
                fg_color="#293548",
                text_color="white",
                placeholder_text_color="#94A3B8"
            )
            entrada.pack(
                side="left",
                fill="x",
                expand=True
            )
            self.entradas[nombre] = entrada

        # OPERADOR

        self.panel_operador = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )
        ctk.CTkLabel(
            self.panel_operador,
            text="Operador de desigualdad",
            font=("Arial", 12),
            text_color="#CBD5E1"
        ).pack(anchor="w", pady=(10, 7))
        self.operador = tk.StringVar(value=">")
        self.selector_operador = ctk.CTkComboBox(
            self.panel_operador,
            variable=self.operador,
            values=["<", ">", "<=", ">="],
            state="readonly",
            height=40,
            corner_radius=10,
            button_color=self.azul,
            button_hover_color=self.azul_hover
        )
        self.selector_operador.pack(fill="x")

        # BOTONES

        self.botones = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )
        self.botones.pack(
            fill="x",
            padx=20,
            pady=(30, 15)
        )
        ctk.CTkButton(
            self.botones,
            text="RESOLVER",
            height=45,
            corner_radius=12,
            fg_color=self.azul,
            hover_color=self.azul_hover,
            font=("Arial", 13, "bold"),
            command=self.resolver
        ).pack(fill="x", pady=6)

        ctk.CTkButton(
            self.botones,
            text="LIMPIAR",
            height=42,
            corner_radius=12,
            fg_color="#374151",
            hover_color="#475569",
            text_color="white",
            font=("Arial", 12, "bold"),
            command=self.limpiar
        ).pack(fill="x", pady=6)

    
    # PANEL DE RESULTADO

    def crear_panel_resultado(self):
        ctk.CTkLabel(
            self.panel_resultado,
            text="RESULTADOS Y PROCEDIMIENTO",
            font=("Arial", 15, "bold"),
            text_color="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(18, 10)
        )
        self.resultado_texto = ctk.CTkTextbox(
            self.panel_resultado,
            height=250,
            corner_radius=12,
            border_width=1,
            border_color="#374151",
            fg_color="#293548",
            text_color="#E2E8F0",
            font=("Arial", 12),
            wrap="word"
        )
        self.resultado_texto.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )
        self.mostrar_texto(
            "Introduce los coeficientes y pulsa RESOLVER."
        )

    # PANEL DE GRÁFICAS

    def crear_panel_grafica(self):
        ctk.CTkLabel(
            self.panel_grafica,
            text="VISUALIZACIÓN GRÁFICA",
            font=("Arial", 15, "bold"),
            text_color="white"
        ).pack(
            anchor="w",
            padx=20,
            pady=(18, 5)
        )
        #Area de visaulización graficA
        self.area_grafica = ctk.CTkFrame(
            self.panel_grafica,
            fg_color= "transparent"
        )
        self.area_grafica.pack(
            fill= "both",
            expand=True,
            padx=10,
            pady=(0, 10)
        )
        self.mostrar_mensaje_grafica()

    def mostrar_mensaje_grafica(self):

        for elemento in self.area_grafica.winfo_children():
            elemento.destroy()

        self.mensaje_grafica = ctk.CTkLabel(
        self.area_grafica,
        text="Aquí aparecerán las gráficas matemáticas.",
        font=("Arial", 12),
        text_color="#94A3B8"
    )
        self.mensaje_grafica.pack(
        fill="both",
        expand=True
    )

    # CAMBIAR OPERACIÓN
    def cambiar_operacion(self, valor=None):

        if self.tipo_operacion.get() == "Desigualdad":

            self.panel_operador.pack(
                fill="x",
                padx=20,
                pady=5,
                before=self.botones
            )

        else:

            self.panel_operador.pack_forget()

        self.limpiar()

    # MOSTRAR RESULTADO
    
    def mostrar_texto(self, texto):
        self.resultado_texto.configure(
            state="normal"
        )
        self.resultado_texto.delete(
            "1.0",
            tk.END
        )
        self.resultado_texto.insert(
            tk.END,
            texto
        )
        self.resultado_texto.configure(
            state="disabled"
        )

    # FORMATEAR NÚMEROS

    def formatear_numero(self, numero):
        if isinstance(numero, complex):
            real = numero.real
            imaginario = numero.imag
            signo = "+" if imaginario >= 0 else "-"
            return ( f"{real:.2f} " f"{signo} " f"{abs(imaginario):.2f}i" )

        return f"{numero:.2f}"

    # RESOLVER OPERACIÓN

    def resolver(self):
        try:
            a = convertir_numero(
                self.entradas["a"].get(),
                "a"
            )
            b = convertir_numero(
                self.entradas["b"].get(),
                "b"
            )
            c = convertir_numero(
                self.entradas["c"].get(),
                "c"
            )
            validar_coeficientes(a, b, c)
            if self.tipo_operacion.get() == "Ecuación cuadrática":
                self.resolver_ecuacion(a, b, c)
            else:
                operador = self.operador.get()
                self.resolver_desigualdad(
                    a, b, c, operador
                )
        except ValueError as error:
            messagebox.showerror(
                "Datos incorrectos",
                str(error),
                parent=self.ventana
            )
        except Exception as error:
            messagebox.showerror(
                "Error",
                f"Ocurrió un problema: {error}",
                parent=self.ventana
            )

    # RESOLVER ECUACIÓN

    def resolver_ecuacion(self, a, b, c):
        resultado = calcular_raices(a, b, c)
        delta = resultado["delta"]
        x1 = resultado["x1"]
        x2 = resultado["x2"]
        xv, yv = calcular_vertice(a, b, c)
        pasos = []
        pasos.append("ECUACIÓN CUADRÁTICA")
        pasos.append("=" * 35)
        pasos.append(
            f"\nExpresión: {a}x² + ({b})x + ({c}) = 0"
        )
        pasos.append("\n1. DISCRIMINANTE")
        pasos.append("Δ = b² - 4ac")
        pasos.append(
            f"Δ = ({b})² - 4({a})({c})"
        )
        pasos.append(f"Δ = {delta:.2f}")
        pasos.append("\n2. TIPO DE SOLUCIONES")
        if delta > 0:
            pasos.append("Dos raíces reales diferentes.")
        elif delta == 0:
            pasos.append("Una raíz real doble.")

        else:
            pasos.append("Dos raíces complejas conjugadas.")
        pasos.append("\n3. FÓRMULA GENERAL")
        pasos.append("x = (-b ± √Δ) / 2a")
        pasos.append("\n4. RAÍCES")
        pasos.append(
            f"x₁ = {self.formatear_numero(x1)}"
        )
        pasos.append(
            f"x₂ = {self.formatear_numero(x2)}"
        )
        pasos.append("\n5. VÉRTICE")
        pasos.append(f"Xv = {xv:.2f}")
        pasos.append(f"Yv = {yv:.2f}")
        pasos.append(f"V = ({xv:.2f}, {yv:.2f})")
        pasos.append("\nEje de simetría:")
        pasos.append(f"x = {xv:.2f}")
        self.mostrar_texto("\n".join(pasos))
        graficar_ecuacion(self.area_grafica, a, b, c, [x1,x2], xv)

    # RESOLVER DESIGUALDAD
    def resolver_desigualdad(self, a, b, c, operador):
        resultado = resolver_desigualdad(
            a, b, c, operador
        )
        pasos = []
        pasos.append("DESIGUALDAD CUADRÁTICA")
        pasos.append("=" * 35)

        pasos.append(
            f"\nExpresión: {a}x² + ({b})x + ({c}) {operador} 0"
        )
        pasos.append("\n1. PUNTOS CRÍTICOS")
        if resultado["raices"]:

            for i, raiz in enumerate(
                resultado["raices"], start=1
            ):

                pasos.append(f"x{i} = {raiz:.2f}")

        else:
            pasos.append(
                "No existen puntos críticos reales."
            )
        pasos.append("\n2. ANÁLISIS DE SIGNOS")
        for signo in resultado["signos"]:
            pasos.append(f"Signo: {signo}")
        pasos.append("\n3. PROCEDIMIENTO")
        pasos.append(resultado["pasos"])
        pasos.append("\n4. SOLUCIÓN")
        if resultado["intervalos"]:
            for intervalo in resultado["intervalos"]:
                pasos.append(intervalo)
        else:
            pasos.append("Sin solución.")
        self.mostrar_texto("\n".join(pasos))
        graficar_desigualdad(self.area_grafica, a,b,c, operador, resultado ["raices"])

    # LIMPIAR CAMPOS
    def limpiar(self):
        for entrada in self.entradas.values():
            entrada.delete(0, tk.END)
        self.mostrar_texto(
            "Introduce los coeficientes y pulsa RESOLVER."
        )
        self.mostrar_mensaje_grafica()


# INICIAR APLICACIÓN
def iniciar_aplicacion():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    ventana = ctk.CTk()
    Calculadora(ventana)
    ventana.mainloop()

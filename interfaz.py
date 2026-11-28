import tkinter as tk
from tkinter import ttk, messagebox
import threading
import queue
import time
import random
import tracemalloc

# Importa los algoritmos modulares
from ordenamiento import bubble_sort, insertion_sort, quick_sort
from busqueda import busqueda_secuencial, busqueda_binaria


# Formatea la hora en formato HH:MM:SS.mmm
def formatear_hora(segundos_float):
    ms = int((segundos_float % 1) * 1000)
    return time.strftime("%H:%M:%S", time.localtime(segundos_float)) + f".{ms:03d}"


class AppCarreraAlgoritmos:
    def __init__(self, root):
        self.root = root
        self.root.title("Carrera entre Algoritmos - Ejecucion Paralela")
        self.root.geometry("1180x800")
        self.root.minsize(1060, 720)

        # Configura el tema visual morado oscuro y fuentes grandes
        self.configurar_estilos()

        # Variables de datos y cola de comunicacion segura para hilos
        self.arreglo_original = []
        self.resultados = []
        self.cola_eventos = queue.Queue()

        # Construccion de los elementos graficos
        self.crear_panel_superior()
        self.crear_tabla_resultados()
        self.crear_panel_estadisticas()
        self.crear_barra_estado()

        # Inicia el ciclo de escucha de eventos de la cola en el hilo principal
        self.root.after(50, self.verificar_cola)

    # Aplica estilos visuales en escala de morados oscuros
    def configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")

        # Paleta de colores morados oscuros
        self.COLOR_FONDO = "#0d0614"
        self.COLOR_PANEL = "#170c26"
        self.COLOR_BORDE = "#3b165d"
        self.COLOR_PRIMARIO = "#7928ca"
        self.COLOR_PRIMARIO_HOVER = "#601ea6"
        self.COLOR_SECUNDARIO = "#341452"
        self.COLOR_SECUNDARIO_HOVER = "#461b6e"
        self.COLOR_TEXTO = "#f5f3ff"
        self.COLOR_MUTED = "#c4b5fd"
        self.COLOR_LILA = "#d8b4fe"
        self.COLOR_INPUT = "#221138"
        self.COLOR_TABLA_FILA1 = "#130821"
        self.COLOR_TABLA_FILA2 = "#1c0d30"
        self.COLOR_TABLA_HEAD = "#281142"
        self.COLOR_TABLA_SEL = "#581c87"
        self.COLOR_ESTADO = "#08030d"

        self.root.configure(bg=self.COLOR_FONDO)

        # Fuente base para listas desplegables
        self.root.option_add("*TCombobox*Listbox.font", ("Segoe UI", 12))

        # Estilos generales para frames y etiquetas con mayor tamano de letra
        style.configure("TFrame", background=self.COLOR_PANEL)
        style.configure("TLabelframe", background=self.COLOR_PANEL, bordercolor=self.COLOR_BORDE, darkcolor=self.COLOR_BORDE, lightcolor=self.COLOR_BORDE)
        style.configure("TLabelframe.Label", background=self.COLOR_PANEL, foreground=self.COLOR_LILA, font=("Segoe UI", 13, "bold"))
        style.configure("TLabel", background=self.COLOR_PANEL, foreground=self.COLOR_TEXTO, font=("Segoe UI", 12))

        # Estilo para campos de entrada y selector
        style.configure("TEntry", fieldbackground=self.COLOR_INPUT, foreground="#ffffff", insertcolor="#ffffff", bordercolor=self.COLOR_BORDE, font=("Segoe UI", 12))
        style.configure("TCombobox", fieldbackground=self.COLOR_INPUT, background=self.COLOR_SECUNDARIO, foreground="#ffffff", arrowcolor=self.COLOR_LILA, bordercolor=self.COLOR_BORDE, font=("Segoe UI", 12))
        style.map("TCombobox",
            fieldbackground=[("readonly", self.COLOR_INPUT), ("!disabled", self.COLOR_INPUT)],
            foreground=[("readonly", "#ffffff"), ("!disabled", "#ffffff")],
            selectbackground=[("readonly", self.COLOR_TABLA_SEL), ("!disabled", self.COLOR_TABLA_SEL)],
            selectforeground=[("readonly", "#ffffff"), ("!disabled", "#ffffff")]
        )

        # Boton principal
        style.configure("BotonIniciar.TButton", font=("Segoe UI", 12, "bold"), background=self.COLOR_PRIMARIO, foreground="#ffffff", borderwidth=0, focuscolor="none", padding=(14, 6))
        style.map("BotonIniciar.TButton",
            background=[("active", self.COLOR_PRIMARIO_HOVER), ("disabled", "#2a1442")],
            foreground=[("disabled", "#6d5885")]
        )

        # Boton secundario
        style.configure("BotonSecundario.TButton", font=("Segoe UI", 11, "bold"), background=self.COLOR_SECUNDARIO, foreground=self.COLOR_MUTED, borderwidth=0, focuscolor="none", padding=(10, 5))
        style.map("BotonSecundario.TButton",
            background=[("active", self.COLOR_SECUNDARIO_HOVER), ("disabled", "#1d0c2e")],
            foreground=[("disabled", "#6d5885")]
        )

        # Estilos de la tabla de resultados con letras mas grandes y filas mas comodas
        style.configure("Treeview.Heading", font=("Segoe UI", 12, "bold"), background=self.COLOR_TABLA_HEAD, foreground=self.COLOR_LILA, relief="flat", padding=(6, 6))
        style.map("Treeview.Heading", background=[("active", "#38175c")])

        style.configure("Treeview", font=("Segoe UI", 11), rowheight=32, background=self.COLOR_TABLA_FILA1, fieldbackground=self.COLOR_TABLA_FILA1, foreground=self.COLOR_TEXTO, borderwidth=0)
        style.map("Treeview", background=[("selected", self.COLOR_TABLA_SEL)], foreground=[("selected", "#ffffff")])

        # Scrollbar y barra de estado
        style.configure("Vertical.TScrollbar", background=self.COLOR_TABLA_HEAD, troughcolor=self.COLOR_FONDO, bordercolor=self.COLOR_BORDE, arrowcolor=self.COLOR_LILA)
        style.configure("BarraEstado.TLabel", background=self.COLOR_ESTADO, foreground=self.COLOR_MUTED, font=("Segoe UI", 11), padding=(12, 6))

    # Panel para configurar el tamano del arreglo y el numero buscado
    def crear_panel_superior(self):
        panel = ttk.LabelFrame(self.root, text=" Configuracion de la Carrera ", padding=12)
        panel.pack(fill=tk.X, padx=16, pady=(12, 6))

        # Tamano del arreglo
        lbl_tam = ttk.Label(panel, text="Tamano del arreglo:")
        lbl_tam.grid(row=0, column=0, sticky=tk.W, padx=6, pady=4)

        self.var_tamano = tk.StringVar(value="5000")
        combo_tamano = ttk.Combobox(panel, textvariable=self.var_tamano, width=12, state="normal")
        combo_tamano["values"] = ("1000", "5000", "10000", "50000")
        combo_tamano.grid(row=0, column=1, padx=6, pady=4)

        # Numero buscado
        lbl_buscar = ttk.Label(panel, text="Numero a buscar:")
        lbl_buscar.grid(row=0, column=2, sticky=tk.W, padx=6, pady=4)

        self.var_buscar = tk.StringVar(value="")
        self.entry_buscar = ttk.Entry(panel, textvariable=self.var_buscar, width=14)
        self.entry_buscar.grid(row=0, column=3, padx=6, pady=4)

        btn_azar = ttk.Button(panel, text="Elegir al azar del arreglo", style="BotonSecundario.TButton", command=self.generar_objetivo_azar)
        btn_azar.grid(row=0, column=4, padx=6, pady=4)

        # Boton para iniciar la carrera paralela
        self.btn_iniciar = ttk.Button(panel, text="INICIAR CARRERA PARALELA", style="BotonIniciar.TButton", command=self.iniciar_carrera)
        self.btn_iniciar.grid(row=0, column=5, padx=16, pady=4)

    # Tabla para mostrar los resultados de tiempo y memoria
    def crear_tabla_resultados(self):
        frame_tabla = ttk.LabelFrame(self.root, text=" Resultados de la Carrera (Tiempos y Memoria) ", padding=8)
        frame_tabla.pack(fill=tk.BOTH, expand=True, padx=16, pady=6)

        columnas = ("algoritmo", "tipo", "inicio", "fin", "tiempo_ms", "tiempo_ns", "mem_antes", "mem_durante", "mem_fin", "resultado")
        self.tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", selectmode="browse")

        encabezados = [
            ("algoritmo", "Algoritmo", 150),
            ("tipo", "Tipo", 120),
            ("inicio", "Hora Inicio", 115),
            ("fin", "Hora Fin", 115),
            ("tiempo_ms", "Tiempo (ms)", 115),
            ("tiempo_ns", "Tiempo (ns)", 135),
            ("mem_antes", "Mem. Antes", 110),
            ("mem_durante", "Mem. Durante", 120),
            ("mem_fin", "Mem. Final", 110),
            ("resultado", "Estado / Hallazgo", 160),
        ]

        for col, texto, ancho in encabezados:
            self.tabla.heading(col, text=texto)
            self.tabla.column(col, width=ancho, anchor=tk.CENTER)

        # Colores alternados para filas
        self.tabla.tag_configure("fila_par", background=self.COLOR_TABLA_FILA1)
        self.tabla.tag_configure("fila_impar", background=self.COLOR_TABLA_FILA2)

        scrollbar = ttk.Scrollbar(frame_tabla, orient=tk.VERTICAL, command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)

        self.tabla.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # Panel inferior de estadisticas, ranking y consumo global de memoria
    def crear_panel_estadisticas(self):
        frame_stats = ttk.LabelFrame(self.root, text=" Analisis de la Carrera y Ranking de Velocidad ", padding=10)
        frame_stats.pack(fill=tk.X, padx=16, pady=6)

        # Ranking de ordenamiento
        col1 = ttk.Frame(frame_stats)
        col1.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=8)

        lbl_tit_ord = ttk.Label(col1, text="Ranking - Algoritmos de Ordenamiento:", font=("Segoe UI", 12, "bold"), foreground=self.COLOR_LILA)
        lbl_tit_ord.pack(anchor=tk.W)

        self.lbl_ganador_ordenamiento = ttk.Label(col1, text="Ganador: Pendiente de ejecucion", font=("Segoe UI", 12, "bold"), foreground=self.COLOR_MUTED)
        self.lbl_ganador_ordenamiento.pack(anchor=tk.W, pady=(2, 4))

        self.lbl_ranking_ordenamiento = ttk.Label(col1, text="1° Lugar: ---\n2° Lugar: ---\n3° Lugar: ---", font=("Segoe UI", 11), justify=tk.LEFT)
        self.lbl_ranking_ordenamiento.pack(anchor=tk.W)

        # Ranking de busqueda
        col2 = ttk.Frame(frame_stats)
        col2.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=8)

        lbl_tit_busq = ttk.Label(col2, text="Ranking - Algoritmos de Busqueda:", font=("Segoe UI", 12, "bold"), foreground=self.COLOR_LILA)
        lbl_tit_busq.pack(anchor=tk.W)

        self.lbl_ganador_busqueda = ttk.Label(col2, text="Mas rapido: Pendiente de ejecucion", font=("Segoe UI", 12, "bold"), foreground=self.COLOR_MUTED)
        self.lbl_ganador_busqueda.pack(anchor=tk.W, pady=(2, 4))

        self.lbl_ranking_busqueda = ttk.Label(col2, text="1° Lugar: ---\n2° Lugar: ---", font=("Segoe UI", 11), justify=tk.LEFT)
        self.lbl_ranking_busqueda.pack(anchor=tk.W)

        # Consumo global de memoria
        col3 = ttk.Frame(frame_stats)
        col3.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=8)

        lbl_tit_mem = ttk.Label(col3, text="Consumo Global de Memoria:", font=("Segoe UI", 12, "bold"), foreground=self.COLOR_LILA)
        lbl_tit_mem.pack(anchor=tk.W)

        self.lbl_mem_global = ttk.Label(col3, text="- Antes: ---\n- Durante (Pico): ---\n- Al Finalizar: ---", font=("Segoe UI", 11), justify=tk.LEFT)
        self.lbl_mem_global.pack(anchor=tk.W, pady=2)

    # Barra inferior de estado
    def crear_barra_estado(self):
        self.var_estado = tk.StringVar(value="Listo. Selecciona el tamano del arreglo y presiona 'INICIAR CARRERA PARALELA'.")
        barra = ttk.Label(self.root, textvariable=self.var_estado, style="BarraEstado.TLabel", relief=tk.SUNKEN, anchor=tk.W)
        barra.pack(fill=tk.X, side=tk.BOTTOM)

    # Revisa periodicamente mensajes enviados por los hilos secundarios
    def verificar_cola(self):
        try:
            while True:
                tipo_evento, datos = self.cola_eventos.get_nowait()
                if tipo_evento == "resultado":
                    self.agregar_fila_resultado(datos)
                elif tipo_evento == "finalizado":
                    mem_ini, mem_pic, mem_fin = datos
                    self.finalizar_carrera(mem_ini, mem_pic, mem_fin)
        except queue.Empty:
            pass
        self.root.after(50, self.verificar_cola)

    # Selecciona un elemento del arreglo actual o genera un entero al azar
    def generar_objetivo_azar(self):
        if self.arreglo_original:
            obj = random.choice(self.arreglo_original)
            self.var_buscar.set(str(obj))
        else:
            self.var_buscar.set(str(random.randint(1, 100000)))

    # Valida parametros e inicia la carrera en segundo plano
    def iniciar_carrera(self):
        try:
            tamano = int(self.var_tamano.get().replace(",", "").replace(".", "").strip())
            if tamano <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Ingresa un tamano de arreglo entero y positivo (ej: 1000, 5000, 10000).")
            return

        # Genera el arreglo de numeros enteros aleatorios
        self.var_estado.set(f"Generando arreglo con {tamano:,} numeros aleatorios...")
        self.root.update()

        self.arreglo_original = [random.randint(1, tamano * 10) for _ in range(tamano)]

        # Determina el numero objetivo para las busquedas
        if not self.var_buscar.get().strip():
            self.generar_objetivo_azar()
        try:
            objetivo = int(self.var_buscar.get().strip())
        except ValueError:
            messagebox.showerror("Error", "El numero a buscar debe ser un numero entero valido.")
            return

        # Limpia resultados de la ejecucion anterior
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        self.resultados = []
        self.btn_iniciar.config(state="disabled")
        self.var_estado.set(f"Carrera iniciada: Ejecutando {tamano:,} elementos con hilos simultaneos...")

        # Inicia el coordinador en un hilo secundario para evitar bloquear la interfaz
        hilo_coordinador = threading.Thread(target=self.ejecutar_carrera_en_paralelo, args=(tamano, objetivo), daemon=True)
        hilo_coordinador.start()

    # Coordina la ejecucion simultanea de todos los algoritmos en hilos paralelos
    def ejecutar_carrera_en_paralelo(self, tamano, objetivo):
        # Inicia el rastreo de consumo de memoria
        tracemalloc.start()
        mem_inicial_bytes, _ = tracemalloc.get_traced_memory()

        # Cada algoritmo de ordenamiento recibe su propia copia exacta del arreglo
        copia_bubble = self.arreglo_original.copy()
        copia_insertion = self.arreglo_original.copy()
        copia_quick = self.arreglo_original.copy()

        # Copia para busqueda secuencial sobre el arreglo sin ordenar
        copia_secuencial = self.arreglo_original.copy()

        # Copia ordenada requerida exclusivamente para la busqueda binaria
        copia_ordenada_para_binaria = sorted(self.arreglo_original)

        # Funcion envoltorio para medir tiempo y memoria de cada algoritmo
        def envoltorio_algoritmo(nombre, tipo, funcion, *args):
            m_antes, _ = tracemalloc.get_traced_memory()

            # Toma marcas de tiempo de inicio
            t_inicio_rel = time.time()
            t_inicio_ns = time.perf_counter_ns()

            # Ejecucion del algoritmo
            resultado_valor = funcion(*args)

            # Toma marcas de tiempo de finalizacion
            t_fin_ns = time.perf_counter_ns()
            t_fin_rel = time.time()

            m_fin, m_pico = tracemalloc.get_traced_memory()

            tiempo_ns = t_fin_ns - t_inicio_ns
            tiempo_ms = tiempo_ns / 1_000_000.0

            if tipo == "Busqueda":
                if resultado_valor != -1:
                    estado_res = f"Encontrado (indice {resultado_valor})"
                else:
                    estado_res = "No encontrado"
            else:
                estado_res = f"Ordenado ({tamano:,} elem.)"

            dato = {
                "nombre": nombre,
                "tipo": tipo,
                "inicio": formatear_hora(t_inicio_rel),
                "fin": formatear_hora(t_fin_rel),
                "tiempo_ms": tiempo_ms,
                "tiempo_ns": tiempo_ns,
                "mem_antes_kb": m_antes / 1024.0,
                "mem_durante_kb": m_pico / 1024.0,
                "mem_fin_kb": m_fin / 1024.0,
                "resultado": estado_res
            }

            self.resultados.append(dato)
            self.cola_eventos.put(("resultado", dato))

        # Definicion de los 5 hilos independientes
        hilos = [
            threading.Thread(target=envoltorio_algoritmo, args=("Bubble Sort", "Ordenamiento", bubble_sort, copia_bubble), name="Hilo-Bubble"),
            threading.Thread(target=envoltorio_algoritmo, args=("Insertion Sort", "Ordenamiento", insertion_sort, copia_insertion), name="Hilo-Insertion"),
            threading.Thread(target=envoltorio_algoritmo, args=("Quick Sort", "Ordenamiento", quick_sort, copia_quick), name="Hilo-Quick"),
            threading.Thread(target=envoltorio_algoritmo, args=("Busqueda Secuencial", "Busqueda", busqueda_secuencial, copia_secuencial, objetivo), name="Hilo-Secuencial"),
            threading.Thread(target=envoltorio_algoritmo, args=("Busqueda Binaria", "Busqueda", busqueda_binaria, copia_ordenada_para_binaria, objetivo), name="Hilo-Binaria"),
        ]

        # Inicia todos los hilos simultaneamente en paralelo
        for h in hilos:
            h.start()

        # Espera que todos los hilos finalicen su tarea
        for h in hilos:
            h.join()

        # Medicion final de memoria
        mem_final_bytes, mem_pico_bytes = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        # Envia senal de finalizacion a traves de la cola
        self.cola_eventos.put(("finalizado", (mem_inicial_bytes, mem_pico_bytes, mem_final_bytes)))

    # Inserta una fila en la tabla cuando un algoritmo termina
    def agregar_fila_resultado(self, r):
        idx = len(self.tabla.get_children())
        tag = "fila_par" if idx % 2 == 0 else "fila_impar"
        self.tabla.insert("", tk.END, values=(
            r["nombre"],
            r["tipo"],
            r["inicio"],
            r["fin"],
            f"{r['tiempo_ms']:,.3f}",
            f"{r['tiempo_ns']:,}",
            f"{r['mem_antes_kb']:,.1f} KB",
            f"{r['mem_durante_kb']:,.1f} KB",
            f"{r['mem_fin_kb']:,.1f} KB",
            r["resultado"]
        ), tags=(tag,))

    # Calcula ganadores, genera rankings y actualiza el estado general
    def finalizar_carrera(self, mem_inicial, mem_pico, mem_final):
        self.btn_iniciar.config(state="normal")
        self.var_estado.set("Carrera finalizada. Todos los algoritmos han completado su ejecucion en paralelo.")

        ordenamiento = [r for r in self.resultados if r["tipo"] == "Ordenamiento"]
        busqueda = [r for r in self.resultados if r["tipo"] == "Busqueda"]

        # Ranking de algoritmos de ordenamiento
        ordenamiento.sort(key=lambda x: x["tiempo_ns"])
        if ordenamiento:
            ganador_ord = ordenamiento[0]
            self.lbl_ganador_ordenamiento.config(
                text=f"Ganador: {ganador_ord['nombre']} ({ganador_ord['tiempo_ms']:,.3f} ms)",
                foreground=self.COLOR_LILA
            )
            texto_rank_ord = ""
            medallas = ["1° Lugar", "2° Lugar", "3° Lugar"]
            for idx, item in enumerate(ordenamiento):
                med = medallas[idx] if idx < len(medallas) else f"{idx+1}° Lugar"
                texto_rank_ord += f"{med}: {item['nombre']}  ->  {item['tiempo_ms']:,.3f} ms ({item['tiempo_ns']:,} ns)\n"
            self.lbl_ranking_ordenamiento.config(text=texto_rank_ord.strip())

        # Ranking de algoritmos de busqueda
        busqueda.sort(key=lambda x: x["tiempo_ns"])
        if busqueda:
            ganador_busq = busqueda[0]
            self.lbl_ganador_busqueda.config(
                text=f"Mas rapido: {ganador_busq['nombre']} ({ganador_busq['tiempo_ns']:,} ns)",
                foreground=self.COLOR_LILA
            )
            texto_rank_busq = ""
            medallas_busq = ["1° Lugar", "2° Lugar"]
            for idx, item in enumerate(busqueda):
                med = medallas_busq[idx] if idx < len(medallas_busq) else f"{idx+1}° Lugar"
                texto_rank_busq += f"{med}: {item['nombre']}  ->  {item['tiempo_ms']:,.3f} ms ({item['tiempo_ns']:,} ns)\n"
            self.lbl_ranking_busqueda.config(text=texto_rank_busq.strip())

        # Consumo global de memoria
        antes_kb = mem_inicial / 1024.0
        pico_kb = mem_pico / 1024.0
        fin_kb = mem_final / 1024.0
        self.lbl_mem_global.config(
            text=f"- Antes: {antes_kb:,.2f} KB\n- Durante (Pico): {pico_kb:,.2f} KB\n- Al Finalizar: {fin_kb:,.2f} KB"
        )

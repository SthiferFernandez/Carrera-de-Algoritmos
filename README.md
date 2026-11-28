# Carrera entre Algoritmos — Simulación Concurrente

**Estudiante:** Sthifer  
**Matrícula:** 1-22-2483  
**Materia:** Algoritmos y Complejidad Computacional  

---

## 📌 Descripción del Proyecto

Aplicación con interfaz gráfica desarrollada en Python (`Tkinter`) que simula una carrera en tiempo real entre distintos algoritmos clásicos de ordenamiento y búsqueda ejecutados de forma paralela mediante hilos (`threading.Thread`).

El objetivo es comparar visual y cuantitativamente la complejidad computacional, el tiempo de ejecución y el consumo de memoria de cada algoritmo bajo condiciones concurrentes.

---

## 🚀 Algoritmos Implementados

### 🔄 Ordenamiento
1. **Quick Sort:** Estrategia *Divide y Vencerás* ($\mathcal{O}(n \log n)$ promedio).
2. **Insertion Sort:** Ordenamiento por inserción directa ($\mathcal{O}(n^2)$).
3. **Bubble Sort:** Ordenamiento por burbuja con intercambios adyacentes ($\mathcal{O}(n^2)$).

### 🔍 Búsqueda
1. **Búsqueda Binaria:** Búsqueda logarítmica sobre arreglos previamente ordenados ($\mathcal{O}(\log n)$).
2. **Búsqueda Secuencial (Lineal):** Búsqueda secuencial elemento a elemento ($\mathcal{O}(n)$).

---

## 📊 Informe Técnico y Respuestas (PDF)

El análisis completo, fundamentación teórica de la complejidad algorítmica, comparativas, mediciones de memoria con `tracemalloc` y lecciones sobre programación paralela se encuentran detallados en el documento:

📄 **[Preguntas_Carrera_de_Algoritmos.pdf](./Preguntas_Carrera_de_Algoritmos.pdf)**

---

## ⚙️ Cómo Ejecutar el Proyecto

### Opción 1: Acceso Directo (Windows)
Hacer doble clic en el archivo:
```bat
ejecutar.bat
```

### Opción 2: Desde la Terminal
```bash
python carrera.py
```

---

## 🛠️ Estructura del Repositorio

```text
Carrera de Algoritmos/
├── busqueda.py                        # Algoritmos de búsqueda lineal y binaria
├── ordenamiento.py                    # Algoritmos de ordenamiento (Bubble, Insertion, Quick)
├── interfaz.py                        # GUI en Tkinter con monitoreo de hilos y consola
├── carrera.py                         # Punto de entrada principal
├── ejecutar.bat                       # Script lanzador rápido para Windows
├── Preguntas_Carrera_de_Algoritmos.pdf# Informe técnico y respuestas a las preguntas
├── README.md                          # Documentación del proyecto
└── .gitignore                         # Exclusión de archivos temporales
```

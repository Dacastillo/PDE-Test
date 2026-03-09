# STL Mesh Visualization — Visualización de Mallas STL para FEM/PDE

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)](https://www.python.org/)
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)

Implementación de visualización de **mallas STL** para su uso en simulaciones
de **Elementos Finitos (FEM)** y resolución de **Ecuaciones en Derivadas Parciales (PDEs)**.

## Descripción del proyecto

Este repositorio proporciona herramientas para visualizar geometrías 3D definidas
por archivos STL, comúnmente utilizadas como dominios computacionales en simulaciones
FEM. El proyecto incluye un visor interactivo de mallas y scripts de visualización
usando matplotlib y numpy-stl.

Las geometrías incluidas son:
- `Big_Flat_Square.stl`: Cuadrado plano para validación en dominios simples
- `BracketWithHole.stl`: L-bracket con agujero — benchmark estándar para análisis
  de concentración de tensiones en FEM

## Estructura del repositorio

```
PDE-Test/
├── README.md                        ← Este archivo
├── LICENSE                          ← Licencia AGPL-3.0
├── CITATION.cff                     ← Información de citación
├── .gitignore                       ← Configuración de git
├── requirements.txt                 ← Dependencias Python
│
├── stl_mesh_visualization.ipynb     ← Notebook principal: visualización STL
├── meshviewer_mpl_tk.py             ← Visor interactivo de mallas (Precise Simulation)
│
├── src/                             ← Scripts auxiliares propios
│   └── view_stl_mesh.py             ← Script de visualización rápida
│
├── geometry/                        ← Geometrías STL de los dominios
│   ├── README.md
│   ├── Big_Flat_Square.stl
│   └── BracketWithHole.stl
│
├── results/                         ← Figuras y resultados de referencia
│   └── mesh_preview.png
│
└── doc/                             ← Documentación técnica
    └── pde_formulation.md           ← Formulación matemática (si aplica)
```

## Geometrías incluidas

| Archivo STL | Descripción | Uso |
|-------------|-------------|-----|
| `geometry/Big_Flat_Square.stl` | Cuadrado plano — dominio simple | Validación y casos de prueba |
| `geometry/BracketWithHole.stl` | L-bracket con agujero — benchmark FEM clásico | Análisis de concentración de tensiones |

Ver `geometry/README.md` para más detalles sobre las geometrías.

## Instalación

```bash
# Crear entorno conda (recomendado)
conda create -n stl-viz python=3.9
conda activate stl-viz

# Instalar dependencias
pip install -r requirements.txt
```

> ⚠️ **Nota sobre sintaxis de pip:** usar siempre `==` (doble igual) para
> especificar versiones. `pip install numpy=1.24` (un solo `=`) es un error
> de sintaxis que crea un archivo inútil en el directorio actual.
> El comando correcto es `pip install numpy==1.24`.

## Uso

### Visualizar una geometría STL con el visor interactivo

```bash
conda activate stl-viz
python meshviewer_mpl_tk.py
# En la GUI: File → Open → seleccionar geometry/BracketWithHole.stl
```

### Visualizar con el script simple

```bash
conda activate stl-viz
python src/view_stl_mesh.py
# Muestra BracketWithHole.stl en una ventana matplotlib
```

### Visualizar con el Jupyter Notebook

```bash
conda activate stl-viz
jupyter notebook stl_mesh_visualization.ipynb
```

## Dependencias

Ver `requirements.txt` para la lista completa de dependencias:

- `numpy` — Computación numérica
- `matplotlib` — Visualización 2D/3D
- `numpy-stl` — Lectura y manipulación de archivos STL
- `jupyter` — Notebook interactivo

## Atribución

El archivo `meshviewer_mpl_tk.py` es © 2020 Precise Simulation Ltd., distribuido
bajo licencia AGPL-3.0.

Repositorio original: https://github.com/precise-simulation/mesh-viewer

## Autor

Daniel Castillo-Castro · [dacastillo.github.io](http://dacastillo.github.io) · Santiago, Chile

## Licencia

Este proyecto está distribuido bajo la licencia **AGPL-3.0** (GNU Affero General
Public License v3). Ver el archivo [LICENSE](LICENSE) para más detalles.

# Instrucciones de reorganización y documentación — `Dacastillo/PDE-Test`

> **Destinatario:** Gestor de código autónomo (Claude Code, Copilot Workspace o similar)
> **Repositorio objetivo:** https://github.com/Dacastillo/PDE-Test
> **Nombre del archivo de instrucciones:** `Reorganize_instructions_PDE-Test.md`
> **Rama de trabajo:** crear `refactor/docs-and-structure` antes de hacer cualquier cambio; abrir PR hacia `main` al finalizar
> **Idioma de documentación:** español para texto narrativo, inglés para docstrings Python

---

## 0. Diagnóstico del estado actual

### Inventario completo y análisis de cada archivo

| Archivo / Carpeta | Tipo | Estado | Severidad |
|---|---|---|---|
| `=20.3` | Artefacto de error de pip | **Debe eliminarse** ❌ | 🔴 Crítico |
| `.ipynb_checkpoints/` | Caché de Jupyter | **Versionado incorrectamente** ❌ | 🔴 Crítico |
| `README.md` | Documentación | Solo contiene "Ahora sí" | 🔴 Crítico |
| `meshviewer_mpl_tk.py` | Visualizador de mallas STL | Copiado sin atribución de licencia | 🟠 Importante |
| `Notebook.ipynb` | Notebook principal de PDE/FEM | Sin documentación del problema | 🟠 Importante |
| `Big_Flat_Square.stl` | Geometría 3D — malla STL | Sin descripción | 🟠 Importante |
| `BracketWithHole.stl` | Geometría 3D — malla STL | Sin descripción | 🟠 Importante |
| `a.py` | Script Python | Nombre genérico; propósito desconocido | 🟡 Deseable |
| `a.png` | Imagen de resultado | Nombre genérico; sin contexto | 🟡 Deseable |
| `.gitignore` | Configuración de git | **Ausente** | 🔴 Crítico |
| `requirements.txt` | Dependencias Python | **Ausente** | 🟠 Importante |

### Contexto técnico identificado

**Este repositorio implementa visualización y/o resolución numérica de PDEs sobre
geometrías 3D definidas por archivos STL.**

Los elementos clave identificados:

**`meshviewer_mpl_tk.py`** es una copia directa del archivo homónimo del repositorio
[`precise-simulation/mesh-viewer`](https://github.com/precise-simulation/mesh-viewer)
(Copyright © 2020 Precise Simulation Ltd., licencia **AGPL-3.0**). Proporciona un
visor interactivo de mallas STL/OBJ usando matplotlib como backend de renderizado 3D
y tkinter como framework de GUI. Requiere Python 3.7 y `matplotlib==3.2.2`.

**`BracketWithHole.stl`** es una geometría de referencia estándar en FEM — el
*L-bracket con agujero* es un benchmark clásico para análisis de concentración
de tensiones (stress analysis) y verificación de solucionadores de elasticidad lineal.

**`Big_Flat_Square.stl`** es una geometría 2D extruida (cuadrado plano) usada
típicamente para probar solucionadores de PDEs en dominios simples como la ecuación
de Poisson, ecuación de calor o de Laplace.

**`=20.3`** es un artefacto creado por un error de sintaxis en pip. Al ejecutar:
```bash
pip install numpy=20.3   # ← INCORRECTO: = simple en lugar de ==
```
pip crea un archivo literal llamado `=20.3` en el directorio de trabajo en lugar
de instalar el paquete. El comando correcto es `pip install numpy==20.3`.
Este archivo no tiene ningún contenido útil y debe eliminarse.

**`a.py` y `a.png`** son probablemente un script de prueba rápida y su figura
de salida, respectivamente — el patrón de nomenclatura `a.*` es consistente con
trabajo de exploración no pensado para persistir.

**Nota sobre el README:** el texto "Ahora sí" sugiere que este fue un commit de
prueba para verificar que el repo funcionaba tras un primer intento fallido. Es
el texto más visible del repositorio y debe reemplazarse.

### Problema de licencia que requiere decisión explícita del dueño del repo

`meshviewer_mpl_tk.py` está bajo **AGPL-3.0** (GNU Affero General Public License v3),
que es una licencia copyleft fuerte. Incluir código AGPL en un proyecto implica que
**el proyecto completo debe distribuirse también bajo AGPL-3.0** si se hace público.
Hay tres opciones posibles (ver §2.3 para los detalles de implementación de cada una):

1. **Adoptar AGPL-3.0** para todo el repo — opción más simple y legal
2. **Reemplazar el visualizador** por una alternativa con licencia más permisiva
3. **Mover a submódulo git** — mantiene la separación de licencias pero es más complejo

---

## 1. Tarea previa obligatoria: auditoría del contenido

Ejecutar antes de cualquier modificación. Guardar en `audit_log.txt` (no commitear):

```bash
# 1. Árbol completo con tamaños
find . -not -path './.git/*' -type f -exec ls -lh {} \; | sort -k5 -rh > audit_log.txt

# 2. Verificar que '=20.3' es efectivamente el artefacto de pip descrito
echo "=== CONTENIDO DE =20.3 ===" >> audit_log.txt
cat "=20.3" >> audit_log.txt 2>/dev/null || echo "(archivo vacío o ilegible)" >> audit_log.txt

# 3. Leer el script a.py
echo "=== a.py ===" >> audit_log.txt
cat a.py >> audit_log.txt

# 4. Convertir el notebook a script para leer su contenido
echo "=== Notebook.ipynb (convertido) ===" >> audit_log.txt
jupyter nbconvert --to script Notebook.ipynb --stdout 2>/dev/null >> audit_log.txt

# 5. Identificar la librería FEM/PDE usada en el notebook
echo "=== IMPORTS DEL NOTEBOOK ===" >> audit_log.txt
jupyter nbconvert --to script Notebook.ipynb --stdout 2>/dev/null | \
    grep -E "^import|^from" >> audit_log.txt

# 6. Identificar si a.py importa alguna librería FEM
grep -E "^import|^from" a.py >> audit_log.txt 2>/dev/null

# 7. Inspeccionar los STL: número de triángulos y dimensiones
python3 -c "
import struct, sys
for fname in ['Big_Flat_Square.stl', 'BracketWithHole.stl']:
    try:
        with open(fname, 'rb') as f:
            f.read(80)  # header
            n = struct.unpack('<I', f.read(4))[0]
        print(f'{fname}: {n} triángulos')
    except Exception as e:
        print(f'{fname}: {e}')
" >> audit_log.txt

# 8. Verificar si los STL son ASCII o binarios
file Big_Flat_Square.stl BracketWithHole.stl >> audit_log.txt

# 9. Confirmar origen de meshviewer_mpl_tk.py
head -5 meshviewer_mpl_tk.py >> audit_log.txt
grep -i "copyright\|license\|precise\|author" meshviewer_mpl_tk.py | head -10 >> audit_log.txt
```

Registrar especialmente:
- Qué librería FEM/PDE usa el notebook (scikit-fem, FEniCS, NGSolve, getfem, scipy, custom)
- Qué hace `a.py` (¿es código de apoyo al notebook, o scratch independiente?)
- Qué PDE resuelve el notebook y sobre cuál geometría STL
- Si `=20.3` está vacío o contiene algo

---

## 2. Correcciones críticas e inmediatas

### 2.1 Eliminar el archivo `=20.3`

Este archivo es basura creada por el error `pip install numpy=20.3`. Eliminarlo:

```bash
git rm "=20.3"
```

Documentar en el README (§4.1) y en `requirements.txt` (§5.1) el comando correcto
de instalación con sintaxis `==` (doble igual).

### 2.2 Crear `.gitignore`

```gitignore
# ─── Jupyter ─────────────────────────────────────────────────────────────────
.ipynb_checkpoints/
*.ipynb_checkpoints

# ─── Python ──────────────────────────────────────────────────────────────────
__pycache__/
*.py[cod]
*.pyo
.eggs/
*.egg-info/
dist/ build/
.venv/ env/ venv/

# ─── Outputs generados (regenerables desde el notebook) ──────────────────────
# Mantener solo los PNGs de referencia que se versionan explícitamente
# *.png    ← NO descomentar si se quieren versionar figuras de referencia
*.svg
*.pdf

# ─── Datos de simulación FEM (grandes, regenerables) ─────────────────────────
*.vtu *.vtk *.xdmf *.h5
*.pvd *.pvtu
*.npz *.npy

# ─── Sistema operativo y editores ────────────────────────────────────────────
.DS_Store Thumbs.db *~ *.swp
.vscode/ .idea/
audit_log.txt

# ─── Artefactos de pip mal invocado ──────────────────────────────────────────
# (el archivo '=20.3' ya fue eliminado; esta regla previene futuros accidentes)
=*
```

Destrackear el checkpoint ya versionado:

```bash
git rm -r --cached .ipynb_checkpoints/
```

### 2.3 Resolver el problema de licencia de `meshviewer_mpl_tk.py`

Antes de proceder, presentar las tres opciones al dueño del repo y esperar
confirmación. Implementar **solo la opción elegida**:

---

**Opción A — Adoptar AGPL-3.0 para todo el repo (recomendada para código de
investigación sin restricciones comerciales)**

```bash
# Crear archivo LICENSE con AGPL-3.0
curl -s https://www.gnu.org/licenses/agpl-3.0.txt > LICENSE

# Añadir al encabezado de cada archivo .py propio:
# Copyright (C) [AÑO] Daniel Castillo-Castro
# SPDX-License-Identifier: AGPL-3.0-or-later
```

Añadir al README el badge correspondiente:
```markdown
[![License: AGPL v3](https://img.shields.io/badge/License-AGPL_v3-blue.svg)](LICENSE)
```

---

**Opción B — Reemplazar `meshviewer_mpl_tk.py` por una alternativa compatible**

Si se prefiere una licencia MIT/BSD para el resto del código, reemplazar el
visualizador por una de estas alternativas con licencias permisivas:

```python
# Opción B.1: pyvista (BSD-3, excelente para STL)
pip install pyvista
# Uso:
import pyvista as pv
mesh = pv.read('BracketWithHole.stl')
mesh.plot()

# Opción B.2: trimesh (MIT)
pip install trimesh
import trimesh
mesh = trimesh.load('BracketWithHole.stl')
mesh.show()

# Opción B.3: matplotlib directo (BSD-compatible)
from mpl_toolkits import mplot3d
from stl import mesh as stl_mesh
import matplotlib.pyplot as plt
# (requiere: pip install numpy-stl)
```

Si se elige esta opción, eliminar `meshviewer_mpl_tk.py` y reescribir la
visualización en el notebook con la alternativa elegida:

```bash
git rm meshviewer_mpl_tk.py
# Escribir nuevo código de visualización directamente en el notebook o en
# un módulo propio mesh_utils.py con licencia MIT
```

---

**Opción C — Mantener como submódulo git (preserva separación de licencias)**

```bash
# Eliminar el archivo copiado
git rm meshviewer_mpl_tk.py

# Añadir el repo original como submódulo
git submodule add https://github.com/precise-simulation/mesh-viewer.git \
    vendor/mesh-viewer

# Referenciar desde el notebook:
# import sys; sys.path.insert(0, 'vendor/mesh-viewer')
# from meshviewer_mpl_tk import MeshViewer
```

---

### 2.4 Renombrar `a.py` y `a.png`

Leer `a.py` (§1 auditoría). Renombrar según el contenido:

```bash
# Si a.py es un script de prueba del visualizador de mallas:
git mv a.py test_mesh_viewer.py
git mv a.png results/mesh_preview.png

# Si a.py es un script de post-procesado de la solución FEM:
git mv a.py postprocess_solution.py
git mv a.png results/solution_plot.png

# Si a.py es un script auxiliar de generación de geometría:
git mv a.py generate_geometry.py
git mv a.png results/geometry_preview.png
```

> **Decisión para el agente:** inferir el propósito leyendo `a.py` en la auditoría
> y elegir el nombre más descriptivo. Si no está claro, usar `scratch.py` y
> `scratch_output.png` como nombres temporales, y dejar un comentario en el
> PR pidiendo al dueño que los renombre.

---

## 3. Nueva estructura de directorios propuesta

```
PDE-Test/
├── README.md                      ← reescribir completamente (§4.1)
├── LICENSE                        ← añadir (§2.3)
├── CITATION.cff                   ← añadir (§5.3)
├── .gitignore                     ← crear (§2.2)
├── requirements.txt               ← crear (§5.1)
│
├── Notebook.ipynb                 ← notebook principal (renombrar, §3.1)
├── meshviewer_mpl_tk.py           ← mantener o reemplazar (§2.3)
│
├── geometry/                      ← NUEVA: archivos de geometría STL
│   ├── README.md
│   ├── Big_Flat_Square.stl
│   └── BracketWithHole.stl
│
├── src/                           ← NUEVA: código fuente propio
│   └── [a.py renombrado]          ← script renombrado (§2.4)
│
├── results/                       ← NUEVA: figuras y outputs de referencia
│   └── [a.png renombrada]
│
└── doc/                           ← NUEVA: documentación técnica
    └── pde_formulation.md         ← formulación matemática del problema (§4.4)
```

Crear las carpetas nuevas y mover archivos STL:

```bash
mkdir -p geometry src results doc

git mv Big_Flat_Square.stl  geometry/
git mv BracketWithHole.stl  geometry/
```

### 3.1 Renombrar `Notebook.ipynb`

`Notebook.ipynb` es un nombre genérico. Una vez identificado el problema resuelto
en la auditoría, renombrar a algo descriptivo:

```bash
# Ejemplos según el contenido encontrado:
git mv Notebook.ipynb fem_poisson_equation.ipynb        # si resuelve la ec. de Poisson
git mv Notebook.ipynb fem_heat_equation.ipynb           # si resuelve la ec. de calor
git mv Notebook.ipynb fem_linear_elasticity.ipynb       # si resuelve elasticidad lineal
git mv Notebook.ipynb fem_bracket_stress_analysis.ipynb # si analiza el bracket
git mv Notebook.ipynb pde_mesh_visualization.ipynb      # si es principalmente visualización
```

---

## 4. Documentación

### 4.1 Reescribir `README.md`

Reemplazar "Ahora sí" con:

````markdown
# PDE-Test — Resolución de EDPs sobre geometrías STL con Elementos Finitos

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-[COMPLETAR]-yellow.svg)](LICENSE)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Dacastillo/PDE-Test/blob/main/[NOMBRE_NOTEBOOK].ipynb)

Implementación y exploración de métodos numéricos para la resolución de
**ecuaciones en derivadas parciales (PDEs)** sobre dominios geométricos
definidos por archivos STL, usando el método de elementos finitos (FEM).

## Descripción del proyecto

[COMPLETAR: describir en 3–5 oraciones qué PDE se resuelve, sobre qué dominio,
con qué condiciones de contorno y con qué objetivo científico/técnico.
Ejemplo:]

> Se implementa la resolución de la ecuación de [COMPLETAR] sobre dos geometrías
> de referencia: un cuadrado plano (`Big_Flat_Square.stl`) para validación en
> dominio simple, y un bracket con agujero (`BracketWithHole.stl`) como benchmark
> estándar para análisis de [COMPLETAR]. La librería FEM utilizada es [COMPLETAR].

## Ecuación resuelta

[COMPLETAR: escribir la formulación matemática. Ejemplo para Poisson:]

$$-\nabla^2 u = f \quad \text{en } \Omega$$
$$u = u_D \quad \text{en } \partial\Omega_D \quad \text{(Dirichlet)}$$
$$\nabla u \cdot \mathbf{n} = g \quad \text{en } \partial\Omega_N \quad \text{(Neumann)}$$

Ver `doc/pde_formulation.md` para la formulación débil y la discretización FEM.

## Geometrías incluidas

| Archivo STL | Descripción | Uso |
|-------------|-------------|-----|
| `geometry/Big_Flat_Square.stl` | Cuadrado plano — dominio simple | Validación y casos de prueba |
| `geometry/BracketWithHole.stl` | L-bracket con agujero — benchmark FEM clásico | Análisis de [COMPLETAR] |

Visualizar las mallas:
\`\`\`bash
python meshviewer_mpl_tk.py
# Abrir → seleccionar el archivo STL desde la interfaz
\`\`\`

## Estructura del repositorio

\`\`\`
PDE-Test/
├── [NOMBRE_NOTEBOOK].ipynb    # Notebook principal: solución FEM completa
├── meshviewer_mpl_tk.py       # Visor interactivo de mallas STL (Precise Simulation)
├── src/                       # Scripts auxiliares propios
├── geometry/                  # Geometrías STL de los dominios
├── results/                   # Figuras y resultados de referencia
└── doc/                       # Formulación matemática del problema
\`\`\`

## Instalación

\`\`\`bash
# Crear entorno conda (recomendado)
conda create -n pde-test python=3.9
conda activate pde-test

# Instalar dependencias
pip install -r requirements.txt
\`\`\`

> ⚠️ **Nota sobre sintaxis de pip:** usar siempre `==` (doble igual) para
> especificar versiones. `pip install numpy=1.24` (un solo `=`) es un error
> de sintaxis que crea un archivo inútil en el directorio actual.
> El comando correcto es `pip install numpy==1.24`.

## Uso

### Visualizar una geometría STL

\`\`\`bash
conda activate pde-test
python meshviewer_mpl_tk.py
# En la GUI: File → Open → seleccionar geometry/BracketWithHole.stl
\`\`\`

### Ejecutar la solución FEM

\`\`\`bash
conda activate pde-test
jupyter notebook [NOMBRE_NOTEBOOK].ipynb
\`\`\`

## Librería FEM utilizada

[COMPLETAR: nombre de la librería — scikit-fem / FEniCS / NGSolve / getfem / otra]

## Atribución

El archivo `meshviewer_mpl_tk.py` es © 2020 Precise Simulation Ltd., distribuido
bajo licencia AGPL-3.0.
Repositorio original: https://github.com/precise-simulation/mesh-viewer

## Autor

Daniel Castillo-Castro · [dacastillo.github.io](http://dacastillo.github.io) · Santiago, Chile
````

### 4.2 Documentar `meshviewer_mpl_tk.py` — añadir encabezado de atribución

**Sin importar qué opción de licencia se elija en §2.3**, añadir inmediatamente
al inicio del archivo el siguiente bloque de atribución (si no está ya presente):

```python
# meshviewer_mpl_tk.py
#
# Source: https://github.com/precise-simulation/mesh-viewer
# Copyright (C) 2020 Precise Simulation Ltd.
# License: AGPL-3.0 (https://www.gnu.org/licenses/agpl-3.0.html)
#
# Included in this project under the terms of the AGPL-3.0 license.
# Modifications from original (if any): [COMPLETAR o "none"]
#
# ── Original description ────────────────────────────────────────────────────
# STL/OBJ Python Mesh Viewer prototype with Matplotlib/Tkinter backend.
# Provides interactive 3D visualization of STL and OBJ mesh geometries.
```

### 4.3 Documentar `src/[a.py renombrado]`

Leer el archivo en la auditoría (§1). Añadir al inicio:

```python
"""
[nombre_descriptivo].py — [COMPLETAR: descripción del propósito en una línea]

[COMPLETAR: descripción extendida. Ejemplos posibles:]
- "Script de prueba para cargar y visualizar archivos STL usando meshviewer_mpl_tk"
- "Post-procesado de la solución FEM: cálculo de gradientes y visualización del campo"
- "Generación programática de la geometría STL del dominio de prueba"

Usage:
    python src/[nombre].py [argumentos si los hay]

Author: Daniel Castillo-Castro
"""
```

Para cada función encontrada en el archivo, añadir docstring NumPy style
(ver plantilla en los documentos de instrucciones anteriores de esta serie).

### 4.4 Crear `doc/pde_formulation.md`

```markdown
# Formulación matemática del problema

## Ecuación diferencial parcial (forma fuerte)

[COMPLETAR: escribir la EDP con notación matemática.
Ejemplos:]

### Ecuación de Poisson
$$-\nabla^2 u(\mathbf{x}) = f(\mathbf{x}), \quad \mathbf{x} \in \Omega$$

### Ecuación de calor estacionaria
$$-\nabla \cdot (k \nabla T) = Q, \quad \mathbf{x} \in \Omega$$

### Elasticidad lineal (si aplica al BracketWithHole)
$$\nabla \cdot \boldsymbol{\sigma} + \mathbf{f} = \mathbf{0}, \quad
  \boldsymbol{\sigma} = \mathbf{C} : \boldsymbol{\varepsilon}$$

## Dominio computacional

- **Geometría:** [COMPLETAR: Big_Flat_Square / BracketWithHole / ambas]
- **Archivo STL:** `geometry/[COMPLETAR].stl`
- **Dimensiones aproximadas:** [COMPLETAR: inferir de la inspección del STL en §1]

## Condiciones de contorno

| Frontera | Tipo | Valor |
|----------|------|-------|
| [COMPLETAR] | Dirichlet | [COMPLETAR] |
| [COMPLETAR] | Neumann | [COMPLETAR] |

## Formulación débil

[COMPLETAR: escribir la forma variacional. Ejemplo para Poisson:]

Multiplicar por función de prueba v ∈ H¹₀(Ω) e integrar por partes:

$$\int_\Omega \nabla u \cdot \nabla v \, d\Omega = \int_\Omega f v \, d\Omega
  + \int_{\partial\Omega_N} g v \, ds$$

## Discretización FEM

- **Librería:** [COMPLETAR]
- **Tipo de elemento:** [COMPLETAR: P1 / P2 / Q1 — tetraédrico / hexaédrico]
- **Generación de malla:** [COMPLETAR: ¿se usa directamente el STL o se remalla?
  Si se remalla, ¿con qué herramienta? (Gmsh, Netgen, meshio, etc.)]

## Parámetros del problema

```python
# [COMPLETAR: parámetros físicos usados en el notebook]
# Ejemplo:
k = 1.0        # conductividad térmica [W/(m·K)]
f = 1.0        # fuente volumétrica [W/m³]
u_D = 0.0      # valor de Dirichlet en la frontera
```

## Referencias

- [COMPLETAR: libro o paper del que se extrae la formulación]
- Logg, A., Mardal, K.-A., Wells, G. (2012). *Automated Solution of Differential
  Equations by the Finite Element Method*. Springer.
  https://doi.org/10.1007/978-3-642-23099-8
```

### 4.5 `geometry/README.md`

```markdown
# Geometrías STL — `geometry/`

Archivos de malla de superficie 3D en formato STL (STereoLithography)
que definen los dominios computacionales para la resolución de PDEs.

## Archivos

### `Big_Flat_Square.stl`

- **Descripción:** Cuadrado plano de baja altura — equivalente a un dominio 2D
  extruido, usado para validar la solución en geometrías simples donde la
  solución analítica es conocida.
- **Dimensiones:** [COMPLETAR: inferir de la inspección en §1]
- **Número de triángulos:** [COMPLETAR: del output de §1]
- **Uso en el proyecto:** [COMPLETAR: ¿validación? ¿caso base?]

### `BracketWithHole.stl`

- **Descripción:** L-bracket con agujero circular — geometría de referencia
  estándar en benchmarks de FEM para análisis de concentración de tensiones y
  verificación de solucionadores de elasticidad.
- **Dimensiones:** [COMPLETAR]
- **Número de triángulos:** [COMPLETAR]
- **Uso en el proyecto:** [COMPLETAR: ¿análisis de stress? ¿prueba del visor?]
- **Referencia del benchmark:** [COMPLETAR si aplica]

## Visualización

```bash
# Usando el visor incluido en el repo
python meshviewer_mpl_tk.py
# File → Open → seleccionar el STL

# Alternativa con pyvista (si está instalado)
python -c "import pyvista as pv; pv.read('geometry/BracketWithHole.stl').plot()"

# Alternativa con trimesh
python -c "import trimesh; trimesh.load('geometry/BracketWithHole.stl').show()"
```

## Cómo crear geometrías STL propias

Para generar nuevos dominios STL compatibles con el flujo de trabajo:

- **FreeCAD** (libre): File → Export → STL Mesh
- **Gmsh** (libre): `gmsh -3 archivo.geo -format stl`
- **Blender** (libre): File → Export → Stl
- **OpenSCAD** (libre): para geometrías paramétricas
```

---

## 5. Archivos de configuración y soporte

### 5.1 Crear `requirements.txt`

Construir a partir de los imports encontrados en la auditoría (§1):

```bash
# Si el entorno está activo con las dependencias correctas:
pip freeze | grep -E "numpy|scipy|matplotlib|scikit-fem|fenics|ngsolve|\
meshio|pyvista|trimesh|jupyter|ipykernel|numpy-stl" > requirements.txt
```

Si no, construir manualmente. La configuración mínima para el visor STL es la
documentada en `precise-simulation/mesh-viewer`:

```
# ─── Visualización de mallas STL ─────────────────────────────────────────────
# NOTA: meshviewer_mpl_tk.py requiere Python 3.7 y matplotlib==3.2.2 exactamente
# Si se usa Python 3.9+, considerar la Opción B de §2.3 (reemplazar el visor)
matplotlib==3.2.2
numpy>=1.20.0

# ─── Librería FEM/PDE ────────────────────────────────────────────────────────
# Descomentar según la librería encontrada en §1:
# scikit-fem>=8.0.0
# fenics-dolfinx>=0.7.0
# ngsolve>=6.2.2302
# getfem>=5.4.2

# ─── Procesado de mallas ─────────────────────────────────────────────────────
# meshio>=5.3.0     # lectura/escritura de formatos de malla (VTK, XDMF, etc.)
# numpy-stl>=3.0.0  # lectura directa de STL en NumPy

# ─── Visualización alternativa (si se reemplaza meshviewer_mpl_tk.py) ────────
# pyvista>=0.42.0
# trimesh>=3.21.0

# ─── Jupyter ─────────────────────────────────────────────────────────────────
jupyter>=1.0.0
ipykernel>=6.25.0

# [COMPLETAR: añadir dependencias adicionales encontradas en §1]
```

> ⚠️ **Advertencia de compatibilidad:** `meshviewer_mpl_tk.py` fue diseñado y
> probado con Python 3.7 y `matplotlib==3.2.2`. En versiones más recientes de
> matplotlib la API de `mplot3d` tiene cambios de comportamiento. Si el visor
> falla con versiones modernas, considerar la Opción B de §2.3.

### 5.2 Añadir `LICENSE`

La licencia a usar depende de la decisión tomada en §2.3:

```bash
# Opción A (AGPL-3.0):
# Descargar de https://www.gnu.org/licenses/agpl-3.0.txt

# Opción B (MIT, si se reemplazó meshviewer_mpl_tk.py):
cat > LICENSE << 'EOF'
MIT License
Copyright (c) 2023 Daniel Castillo-Castro
[texto MIT estándar]
EOF
```

### 5.3 Añadir `CITATION.cff`

```yaml
cff-version: 1.2.0
message: "Si usas este código, cita como se indica."
type: software
authors:
  - family-names: Castillo-Castro
    given-names: Daniel
    affiliation: "Universidad Mayor, Chile"
title: "PDE-Test: Resolución de EDPs sobre geometrías STL con FEM"
version: "1.0.0"
date-released: "2023-11-01"   # COMPLETAR con fecha real
url: "https://github.com/Dacastillo/PDE-Test"
license: [COMPLETAR según §2.3]
keywords:
  - finite element method
  - partial differential equations
  - STL geometry
  - computational physics
  - Python
references:
  - type: software
    authors:
      - name: "Precise Simulation Ltd."
    title: "mesh-viewer: Python STL/OBJ CAD mesh viewers"
    url: "https://github.com/precise-simulation/mesh-viewer"
    license: AGPL-3.0
```

---

## 6. Mejoras opcionales

### 6.1 GitHub Actions — Verificar ejecución del notebook

```yaml
# .github/workflows/test_notebook.yml
name: Test notebook execution
on:
  push:
    paths: ['*.ipynb', 'src/*.py', 'geometry/*.stl', 'requirements.txt']
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.9'
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install nbconvert
      - name: Execute notebook
        run: |
          jupyter nbconvert --to notebook --execute \
            --ExecutePreprocessor.timeout=300 \
            [NOMBRE_NOTEBOOK].ipynb \
            --output [NOMBRE_NOTEBOOK]_executed.ipynb
      - uses: actions/upload-artifact@v4
        with:
          name: executed-notebook
          path: "[NOMBRE_NOTEBOOK]_executed.ipynb"
```

### 6.2 Renombrar el repositorio

`PDE-Test` transmite provisionalidad. Si el trabajo es concreto, considerar
renombrar a algo como `fem-stl-solver` o `pde-fem-python`. Se hace en
GitHub → Settings → Repository name.

### 6.3 Topics recomendados para GitHub

Añadir en Settings → Topics:
`finite-element-method`, `pde`, `numerical-methods`, `computational-physics`,
`stl`, `mesh`, `python`, `jupyter-notebook`, `scientific-computing`

### 6.4 Considerar migrarlo al repo `r`

Dado que el repo `r` (`Dacastillo/r`) es el repositorio central de investigación
con carpetas como `Python/` y `Abinitio/`, este proyecto podría integrarse
naturalmente en `r/python/pde/` o mantenerse como repo independiente si el
trabajo es suficientemente autónomo. Evaluar con el dueño del repo.

---

## 7. Orden de ejecución recomendado

| Paso | Tarea | Sección | Prioridad |
|------|-------|---------|-----------|
| 1 | Crear rama `refactor/docs-and-structure` | — | — |
| 2 | Ejecutar auditoría completa y leer `audit_log.txt` | §1 | **Obligatorio antes de todo** |
| 3 | Eliminar `=20.3` con `git rm "=20.3"` | §2.1 | 🔴 Crítico |
| 4 | Crear `.gitignore` y des-trackear `.ipynb_checkpoints/` | §2.2 | 🔴 Crítico |
| 5 | Presentar opciones de licencia al dueño y esperar decisión | §2.3 | 🔴 Crítico |
| 6 | Implementar la opción de licencia elegida | §2.3 | 🔴 Crítico |
| 7 | Añadir encabezado de atribución a `meshviewer_mpl_tk.py` | §4.2 | 🔴 Crítico |
| 8 | Crear carpetas `geometry/`, `src/`, `results/`, `doc/` | §3 | 🟠 Importante |
| 9 | Mover STLs a `geometry/` | §3 | 🟠 Importante |
| 10 | Renombrar `a.py` y `a.png` según propósito inferido | §2.4 | 🟠 Importante |
| 11 | Renombrar `Notebook.ipynb` según PDE resuelta | §3.1 | 🟠 Importante |
| 12 | Reescribir `README.md` completo | §4.1 | 🟠 Importante |
| 13 | Crear `doc/pde_formulation.md` | §4.4 | 🟠 Importante |
| 14 | Crear `geometry/README.md` | §4.5 | 🟠 Importante |
| 15 | Documentar `src/[a.py renombrado]` | §4.3 | 🟡 Deseable |
| 16 | Crear `requirements.txt` | §5.1 | 🟠 Importante |
| 17 | Añadir `LICENSE` | §5.2 | 🔴 Crítico (depende de §2.3) |
| 18 | Añadir `CITATION.cff` | §5.3 | 🟡 Deseable |
| 19 | Configurar GitHub Actions | §6.1 | 🟢 Opcional |
| 20 | Commit: `refactor: fix license, remove pip artifact, add full documentation` | — | — |
| 21 | Abrir PR hacia `main` con descripción de todos los cambios | — | — |

---

## 8. Restricciones y advertencias

- **El archivo `=20.3` debe eliminarse antes de cualquier commit de documentación.** Es la anomalía más visible del repo para cualquier visitante.
- **La decisión de licencia (§2.3) bloquea el resto de los pasos:** no commitear nada hasta tener confirmación del dueño sobre qué hacer con `meshviewer_mpl_tk.py`. Incluir AGPL sin saberlo puede tener implicaciones legales.
- **No modificar el contenido científico** del notebook ni de los STLs. Solo estructura, nombres y documentación.
- **`matplotlib==3.2.2` es un requisito específico del visor:** forzar esta versión puede romper otras partes del entorno. Si el notebook usa características modernas de matplotlib (3.5+), habrá conflicto. Documentar esto claramente en el `requirements.txt` o resolver optando por la Opción B de §2.3.
- **No hacer `--force-push` sobre `main`** bajo ninguna circunstancia.
- **El único commit del historial** (`1 Commit`) contiene tanto el código útil como el artefacto `=20.3` y los checkpoints. Limpiar el historial con `git filter-repo` no es imprescindible aquí dado que el historial tiene un solo commit; pero si se decide limpiar, `git filter-repo --path "=20.3" --invert-paths` lo elimina retroactivamente.

---

## 9. Criterio de éxito

El trabajo está completo cuando:

- [ ] El archivo `=20.3` no existe en el repo (`git ls-files | grep "=20.3"` devuelve vacío)
- [ ] `.ipynb_checkpoints/` no aparece en `git ls-files`
- [ ] El README no contiene "Ahora sí" y describe el proyecto, la PDE resuelta y cómo reproducir los resultados
- [ ] `meshviewer_mpl_tk.py` tiene encabezado de atribución con copyright y licencia AGPL-3.0 originales
- [ ] Existe un archivo `LICENSE` coherente con la decisión tomada en §2.3
- [ ] `requirements.txt` lista las dependencias con versiones, incluyendo la nota sobre `matplotlib==3.2.2`
- [ ] Los archivos STL están en `geometry/` con un README que los describe
- [ ] `a.py` y `a.png` tienen nombres descriptivos
- [ ] `Notebook.ipynb` tiene un nombre descriptivo
- [ ] `doc/pde_formulation.md` describe la ecuación resuelta con formulación matemática
- [ ] El PR está abierto con descripción clara de todos los cambios, especialmente la decisión de licencia

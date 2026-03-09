# Geometrías STL — `geometry/`

Archivos de malla de superficie 3D en formato STL (STereoLithography)
que definen los dominios computacionales para la resolución de PDEs.

## Archivos

### `Big_Flat_Square.stl`

- **Descripción:** Cuadrado plano de baja altura — equivalente a un dominio 2D
  extruido, usado para validar la solución en geometrías simples donde la
  solución analítica es conocida.
- **Dimensiones:** Verificar con el script de visualización
- **Número de triángulos:** 12
- **Formato:** STL binario
- **Uso en el proyecto:** Validación y casos de prueba

### `BracketWithHole.stl`

- **Descripción:** L-bracket con agujero circular — geometría de referencia
  estándar en benchmarks de FEM para análisis de concentración de tensiones y
  verificación de solucionadores de elasticidad.
- **Dimensiones:** Verificar con el script de visualización
- **Número de triángulos:** ~350
- **Formato:** STL ASCII
- **Uso en el proyecto:** Análisis de stress concentration, benchmark FEM
- **Referencia del benchmark:** Geometría clásica para validación de códigos
  de elasticidad lineal (stress analysis)

## Visualización

### Usando el visor incluido en el repo

```bash
python meshviewer_mpl_tk.py
# File → Open → seleccionar el STL deseado
```

### Usando el script simple

```bash
python src/view_stl_mesh.py
# Muestra BracketWithHole.stl por defecto
```

### Alternativa con pyvista (si está instalado)

```bash
python -c "import pyvista as pv; pv.read('geometry/BracketWithHole.stl').plot()"
```

### Alternativa con trimesh

```bash
python -c "import trimesh; trimesh.load('geometry/BracketWithHole.stl').show()"
```

### Alternativa con matplotlib directo

```bash
python src/view_stl_mesh.py
```

## Cómo crear geometrías STL propias

Para generar nuevos dominios STL compatibles con el flujo de trabajo:

- **FreeCAD** (libre): File → Export → STL Mesh
- **Gmsh** (libre): `gmsh -3 archivo.geo -format stl`
- **Blender** (libre): File → Export → Stl
- **OpenSCAD** (libre): para geometrías paramétricas

## Formato STL

El formato STL (STereoLithography) describe la geometría de superficie como una
malla de triángulos. Existen dos variantes:

- **STL ASCII:** Legible por humanos, más grande en disco
- **STL binario:** Más compacto, lectura más rápida

Ambos son compatibles con las herramientas de este repositorio.

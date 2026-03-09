# Formulación Matemática — Visualización de Mallas STL

## Propósito del proyecto

Este repositorio se centra en la **visualización de geometrías STL** para su uso
posterior en simulaciones de Elementos Finitos (FEM) y resolución de Ecuaciones
en Derivadas Parciales (PDEs). No implementa directamente un solucionador FEM,
sino que proporciona las herramientas para inspeccionar y validar las geometrías
de dominio antes de la simulación.

## Dominios computacionales

### Geometría: Big_Flat_Square.stl

- **Descripción:** Cuadrado plano de baja altura — equivalente a un dominio 2D extruido
- **Número de triángulos:** 12
- **Tipo:** STL binario
- **Uso:** Validación de solucionadores FEM en dominios simples donde la solución
  analítica es conocida

### Geometría: BracketWithHole.stl

- **Descripción:** L-bracket con agujero circular — geometría de referencia estándar
  en benchmarks de FEM
- **Número de triángulos:** ~350 (archivo ASCII con 2101 líneas)
- **Tipo:** STL ASCII
- **Uso:** Análisis de concentración de tensiones (stress concentration analysis)
- **Aplicación típica:** Verificación de solucionadores de elasticidad lineal

## Ecuaciones PDE aplicables

Las geometrías proporcionadas pueden utilizarse para resolver las siguientes PDEs:

### Ecuación de Poisson

Para problemas de potencial electrostático, conducción de calor, o flujo de fluidos:

$$-\nabla^2 u(\mathbf{x}) = f(\mathbf{x}), \quad \mathbf{x} \in \Omega$$

con condiciones de contorno:
- Dirichlet: $u = u_D$ en $\partial\Omega_D$
- Neumann: $\nabla u \cdot \mathbf{n} = g$ en $\partial\Omega_N$

### Elasticidad Lineal

Para el bracket con agujero, la aplicación principal es el análisis de tensiones:

$$\nabla \cdot \boldsymbol{\sigma} + \mathbf{f} = \mathbf{0}$$
$$\boldsymbol{\sigma} = \mathbf{C} : \boldsymbol{\varepsilon}$$
$$\boldsymbol{\varepsilon} = \frac{1}{2}(\nabla\mathbf{u} + \nabla\mathbf{u}^T)$$

donde:
- $\boldsymbol{\sigma}$: tensor de tensiones
- $\boldsymbol{\varepsilon}$: tensor de deformaciones
- $\mathbf{C}$: tensor de rigidez del material
- $\mathbf{u}$: campo de desplazamientos

### Concentración de tensiones en el agujero

El agujero circular en el bracket genera concentración de tensiones. Para una placa
infinita con agujero bajo tracción uniaxial, el factor de concentración de tensiones
teórico es:

$$K_t = \frac{\sigma_{max}}{\sigma_{nom}} = 3$$

Este benchmark permite verificar que la simulación FEM recupera este valor teórico.

## Formulación Débil (Ejemplo: Poisson)

Multiplicar por función de prueba $v \in H^1_0(\Omega)$ e integrar por partes:

$$\int_\Omega \nabla u \cdot \nabla v \, d\Omega = \int_\Omega f v \, d\Omega
  + \int_{\partial\Omega_N} g v \, ds$$

## Discretización FEM

Para implementar la resolución de estas PDEs, se recomienda:

- **Librerías:** FEniCS, scikit-fem, NGSolve, o getfem
- **Tipo de elemento:** P1 (lineal) o P2 (cuadrático) en tetraédros/hexaédros
- **Generación de malla:** El STL proporciona la superficie; el volumen debe
  mallarse internamente con herramientas como Gmsh o Netgen

## Parámetros típicos del problema

```python
# Ejemplo para elasticidad lineal
E = 210e9          # Módulo de Young [Pa] - acero
nu = 0.3           # Coeficiente de Poisson
sigma_yield = 250e6  # Límite elástico [Pa]

# Ejemplo para Poisson (calor estacionario)
k = 1.0            # Conductividad térmica [W/(m·K)]
f = 1.0            # Fuente volumétrica [W/m³]
u_D = 0.0          # Temperatura en frontera Dirichlet
```

## Referencias

1. Zienkiewicz, O. C., Taylor, R. L., & Zhu, J. Z. (2013). *The Finite Element
   Method: Its Basis and Fundamentals* (7th ed.). Elsevier.

2. Logg, A., Mardal, K.-A., & Wells, G. (2012). *Automated Solution of
   Differential Equations by the Finite Element Method*. Springer.
   https://doi.org/10.1007/978-3-642-23099-8

3. Pilkey, W. D., & Pilkey, D. F. (2008). *Peterson's Stress Concentration
   Factors* (3rd ed.). Wiley. (Para factores de concentración de tensiones)

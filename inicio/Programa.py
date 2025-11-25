import sys
import sys
import sys
import importlib

from matplotlib import pyplot as plt
# ... resto del código original ...
plt.show()
def _ensure_module(name, install_hint=None):
    """Intenta importar un módulo y muestra una instrucción clara si falta."""
    try:
        return importlib.import_module(name)
    except ImportError:
        hint = install_hint or f"python -m pip install {name}"
        print(f"Error: no se pudo importar '{name}'. Instálalo con: {hint}")
        sys.exit(1)

# Importaciones seguras
np = _ensure_module('numpy')
matplotlib = _ensure_module('matplotlib')
# Importar matplotlib.pyplot específicamente
try:
    plt = matplotlib.pyplot
except AttributeError:
    print("Error: no se pudo importar 'matplotlib.pyplot'. Instala matplotlib con: python -m pip install matplotlib")
    sys.exit(1)
interpolate = _ensure_module('scipy.interpolate', install_hint='python -m pip install scipy')

# Configurar backend de matplotlib para entornos sin pantalla
matplotlib.use('Agg')

# Función para calcular la curva de Bézier cúbica
def bezier_curve(points, t):
    if len(points) != 4:
        raise ValueError("La curva de Bézier cúbica requiere exactamente 4 puntos de control")
    p0, p1, p2, p3 = points
    t = np.array(t)
    return (1-t)**3 * p0 + 3*(1-t)**2 * t * p1 + 3*(1-t) * t**2 * p2 + t**3 * p3

# Puntos de control para la curva de Bézier
control_points_bezier = np.array([
    [0, 0],   # P0
    [1, 2],   # P1
    [3, 3],   # P2
    [4, 0]    # P3
])

# Puntos de control para la curva B-spline
control_points_bspline = np.array([
    [0, 0],   # P0
    [1, 2],   # P1
    [3, 3],   # P2
    [4, 0],   # P3
    [5, 2]    # P4
])

try:
    # Generar puntos para la curva de Bézier
    t = np.linspace(0, 1, 100)
    bezier_points = bezier_curve(control_points_bezier, t)

    # Calcular la curva B-spline cúbica
    tck, u = interpolate.splprep(control_points_bspline.T, s=0, k=3)
    u_fine = np.linspace(0, 1, 100)
    bspline_points = np.array(interpolate.splev(u_fine, tck)).T

    # Visualización
    plt.figure(figsize=(10, 5))

    # Graficar curva de Bézier
    plt.subplot(1, 2, 1)
    plt.plot(bezier_points[:, 0], bezier_points[:, 1], 'b-', label='Curva de Bézier')
    plt.plot(control_points_bezier[:, 0], control_points_bezier[:, 1], 'ro--', label='Puntos de control')
    plt.title('Curva de Bézier Cúbica')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()
    plt.grid(True)

    # Graficar curva B-spline
    plt.subplot(1, 2, 2)
    plt.plot(bspline_points[:, 0], bspline_points[:, 1], 'g-', label='Curva B-spline')
    plt.plot(control_points_bspline[:, 0], control_points_bspline[:, 1], 'ro--', label='Puntos de control')
    plt.title('Curva B-spline Cúbica')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.savefig('output.png')  # Guardar la gráfica como imagen
    plt.close()  # Cerrar la figura para liberar memoria

except Exception as e:
    print(f"Error durante la ejecución: {e}")
    print("Por favor, verifica que los puntos de control sean correctos y que scipy esté instalado.")
    sys.exit(1)

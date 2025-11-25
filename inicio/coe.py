import math
import matplotlib.pyplot as plt

def coeficiente_binomial(n, k):
    """Calcula el coeficiente binomial C(n, k)"""
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    k = min(k, n - k)
    resultado = 1
    for i in range(1, k + 1):
        resultado = resultado * (n - k + i) // i
    return resultado

def curva_bezier(puntos_control, num_puntos=50):
    """Calcula una curva de Bézier usando polinomios de Bernstein"""
    n = len(puntos_control) - 1
    curva = []
    
    for i in range(num_puntos):
        t = i / (num_puntos - 1)
        x = 0.0
        y = 0.0
        
        for j in range(n + 1):
            binom = coeficiente_binomial(n, j)
            polinomio = binom * (t ** j) * ((1 - t) ** (n - j))
            x += polinomio * puntos_control[j][0]
            y += polinomio * puntos_control[j][1]
        
        curva.append((x, y))
    
    return curva

def dibujar_curva_simple(puntos_control, curva):
    """Genera una gráfica de la curva de Bézier usando matplotlib"""
    # Configurar backend para entornos sin pantalla
    plt.switch_backend('Agg')
    
    # Convertir puntos a listas para graficar
    puntos_control = [(p[0], p[1]) for p in puntos_control]
    curva = [(p[0], p[1]) for p in curva]
    
    # Crear la gráfica
    plt.figure(figsize=(8, 6))
    plt.plot([p[0] for p in curva], [p[1] for p in curva], 'b-', label='Curva de Bézier')
    plt.plot([p[0] for p in puntos_control], [p[1] for p in puntos_control], 'ro--', label='Puntos de control')
    plt.title('Curva de Bézier')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.legend()
    plt.grid(True)
    
    # Guardar como PNG
    plt.savefig('output_ascii.png', bbox_inches='tight')
    plt.close()

def main():
    """Función principal para generar la gráfica"""
    # Usar el primer ejemplo predefinido: Curva Cuadrática Simple
    puntos = [(0, 0), (3, 4), (6, 0)]
    print(f"Generando curva con puntos: {puntos}")
    
    # Calcular la curva
    curva = curva_bezier(puntos, num_puntos=30)
    
    # Generar la gráfica
    dibujar_curva_simple(puntos, curva)

if __name__ == "__main__":
    main()
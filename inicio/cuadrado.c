#include <GL/glut.h>
#include <math.h>

float angulo = 0.0;     // Ángulo para rotar
float movX = 0.0;       // Posición en X
float direccion = 1.0;  // Dirección del movimiento

void dibujarCuadrado() {
    glClear(GL_COLOR_BUFFER_BIT);    // Limpia la pantalla
    glLoadIdentity();                // Reinicia las transformaciones

    // --- Transformaciones 2D ---
    glTranslatef(movX, 0.0, 0.0);   // Mueve el cuadrado
    glRotatef(angulo, 0.0, 0.0, 1.0); // Rota en eje Z

    // --- Dibuja el cuadrado ---
    glColor3f(0.0, 0.5, 1.0); // Azul
    glBegin(GL_QUADS);
        glVertex2f(-0.2, -0.2);
        glVertex2f(0.2, -0.2);
        glVertex2f(0.2, 0.2);
        glVertex2f(-0.2, 0.2);
    glEnd();

    glFlush(); // Muestra el dibujo
}

void actualizar(int valor) {
    // --- Actualiza los valores de transformación ---
    angulo += 2.0; // Rota 2 grados cada frame
    movX += 0.01 * direccion; // Se mueve en X

    // Cambia de dirección al llegar a los bordes
    if (movX > 0.7 || movX < -0.7) {
        direccion = -direccion;
    }

    glutPostRedisplay();              // Redibuja
    glutTimerFunc(33, actualizar, 0); // Llama de nuevo en 33 ms (~30 FPS)
}

void inicializar() {
    glClearColor(0.0, 0.0, 0.0, 1.0); // Fondo negro
    glMatrixMode(GL_PROJECTION);
    glLoadIdentity();
    gluOrtho2D(-1, 1, -1, 1);         // Coordenadas 2D
}

int main(int argc, char** argv) {
    glutInit(&argc, argv);
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB);
    glutInitWindowSize(500, 500);
    glutCreateWindow("Transformaciones 2D - Movimiento y Rotación");
    inicializar();
    glutDisplayFunc(dibujarCuadrado);
    glutTimerFunc(33, actualizar, 0);
    glutMainLoop();
    return 0;
}
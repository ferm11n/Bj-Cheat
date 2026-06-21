# Blackjack Strategy Assistant & Card Counter

Una aplicación de escritorio rápida, ligera e infalible diseñada para brindarte la estrategia matemática perfecta en el Blackjack y llevar el conteo de cartas (Hi-Lo) en tiempo real.

## Características Principales

- **Estrategia Básica 100% Precisa**: Te indica instantáneamente la mejor decisión matemática (Pedir, Plantarse, Doblar o Separar) basada en tu mano y la carta descubierta del crupier.
- **Conteo Hi-Lo Integrado**: Mantiene el *Running Count* (RC) y calcula el *True Count* (Ventaja real del jugador) dinámicamente de acuerdo a la cantidad de mazos restantes en el zapato.
- **Interfaz Táctil Rápida**: Diseñada con `CustomTkinter` para permitir una carga de datos ultrarrápida mediante botones, sin depender de cámaras ni tener errores de reconocimiento óptico (OCR).
- **Overlay Discreto**: Se mantiene siempre por encima de tus otras ventanas (`topmost`) para que puedas usarlo cómodamente mientras juegas en tu casino online de preferencia.

## Instalación

1. **Clonar o descargar** este repositorio.
2. **Crear y activar un entorno virtual** (recomendado):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # En Linux/Mac
   # venv\Scripts\activate   # En Windows
   ```
3. **Instalar las dependencias**:
   ```bash
   pip install -r requirements.txt
   ```

## Uso

Para iniciar la aplicación, ejecuta:
```bash
python main.py
```

### Flujo de uso:
1. Asegúrate de configurar la cantidad correcta de **Mazos en juego** (usualmente 6 o 8 en casinos online).
2. Selecciona la carta boca arriba del **Crupier**.
3. Selecciona tus **dos cartas**.
4. ¡Lee la pantalla gigante superior! Te dirá exactamente qué hacer.
5. Si otros jugadores en la mesa reciben cartas, puedes presionar la opción **Solo Contar** e ingresar sus cartas para mantener el conteo matemático perfecto del zapato.
6. Al finalizar la ronda, presiona **Limpiar Mesa (Nueva Mano)**.

## Tecnologías Utilizadas
- [Python 3](https://www.python.org/)
- [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) - Para una interfaz gráfica moderna y oscura.

---
*Nota: Esta herramienta está desarrollada con fines educativos y estadísticos. Úsala con responsabilidad.*

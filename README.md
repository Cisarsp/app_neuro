# NeuroScore | Perfil Neuropsicológico

Una aplicación Streamlit para evaluar y visualizar perfiles neuropsicológicos basados en pruebas estandarizadas.

## Características

- 📋 Interfaz interactiva para ingreso de puntajes brutos
- 📊 Cálculo automático de puntuaciones Z
- 📈 Visualización gráfica del perfil neuropsicológico
- 🧮 Interpretación clínica automatizada
- 📁 Procesamiento dinámico de baremos desde archivos Excel

## Requisitos

- Python 3.8+
- Las librerías especificadas en `requirements.txt`

## Instalación

1. Clona el repositorio:
```bash
git clone https://github.com/Cisarsp/app_neuro.git
cd app_neuro
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

3. Asegúrate de tener el archivo `perfil_neuro.xlsx` en la raíz del proyecto con la siguiente estructura:
   - Hoja: "Tablas Promedio" (contiene medias de los baremos)
   - Hoja: "Tablas SD" (contiene desviaciones estándar)

## Uso

Ejecuta la aplicación con:
```bash
streamlit run app.py
```

La aplicación se abrirá en `http://localhost:8501`

### Estructura del archivo Excel esperada

El archivo `perfil_neuro.xlsx` debe contener:

**Tablas Promedio y Tablas SD:**
- Fila 1: Nombres de los tests/instrumentos
- Fila 2: Nombres de las variables (EDAD, nombres de pruebas)
- Fila 3+: Datos (edad, puntajes medios/SD)

## Flujo de uso

1. Selecciona la prueba/instrumento en la barra lateral
2. Elige la edad del evaluado
3. Ingresa los puntajes brutos para cada subprueba
4. Presiona "Calcular Perfil"
5. Revisa los resultados analíticos y el gráfico del perfil

## Interpretación de resultados

Las puntuaciones Z se interpretan como:
- **Z ≤ -2**: Muy bajo
- **-2 < Z ≤ -1**: Bajo promedio
- **-1 < Z < 1**: Promedio
- **1 ≤ Z < 2**: Sobre promedio
- **Z ≥ 2**: Muy alto

## Estructura del proyecto

```
app_neuro/
├── app.py                      # Aplicación principal
├── requirements.txt            # Dependencias
├── perfil_neuro.xlsx          # Archivo de baremos (no incluido)
└── README.md                   # Este archivo
```

## Notas

- El archivo `perfil_neuro.xlsx` no está incluido en el repositorio por razones de privacidad
- Contacta al propietario del proyecto para obtener el archivo de baremos
- La aplicación utiliza caching para optimizar el rendimiento

## Licencia

[Especifica la licencia si es necesario]

## Contacto

Para preguntas o reportes de errores, abre un issue en el repositorio.
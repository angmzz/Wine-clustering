# Wine Clustering

Este repositorio presenta la implementación de una solución de Aprendizaje Automático No Supervisado, desarrollada como parte de una evaluación práctica de la asignatura **"Machine Learning"**, impartida por el profesor **Mauro M. Mercado F.** durante el segundo semestre academico 2025. El proyecto tiene como objetivo la exploración y aplicación práctica de algoritmos de clustering en conjuntos de datos reales.

El estudio se fundamenta en el análisis de datos accesibles mediante el módulo `sklearn.datasets.load_wine`, un conjunto de datos clásico originario del repositorio UCI Machine Learning. La base de datos compila los resultados de un análisis químico realizado sobre vinos cultivados en una región específica de Italia por tres productores diferentes.

## El Problema
Desde una perspectiva de negocio, el objetivo central reside en la aplicación de algoritmos de clustering para discernir agrupaciones naturales basadas exclusivamente en propiedades físico-químicas, prescindiendo de etiquetas de clasificación preexistentes. Esta capacidad de segmentación automatizada ofrece un valor tangible para la industria vitivinícola, facilitando procesos críticos como la validación de origen y el aseguramiento de la consistencia química entre lotes de producción. Asimismo, permite establecer estrategias de segmentación de precios más precisas y detectar anomalías o posibles adulteraciones en productos que se desvíen significativamente del perfil estándar de su grupo.

## Uso del Repositorio

### 1. Clonar Repositorio

```bash
git clone https://github.com/angmzz/Wine-Clustering.git
cd Wine-Clustering
```

### 2. Crear Entorno Virtual

**Windows:**
```bash
python -m venv venv
```

**macOS/Linux:**
```bash
python3 -m venv venv
```

### 3. Activar Entorno Virtual

**Windows (PowerShell):**
```bash
.\venv\Scripts\Activate
```

**Windows (CMD):**
```bash
.\venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### 4. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 5. Ejecutar Jupyter Lab

```bash
jupyter lab
```
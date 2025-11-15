# Extractor Paginado de MercadoLibre

Este script es una herramienta de línea de comandos (CLI) para buscar cualquier producto en MercadoLibre
Venezuela (listado.mercadolibre.com.ve) y extraer los resultados de las primeras 5 páginas en un archivo
CSV limpio y listo para analizar.

Esto fue un proyecto básico que realicé mientras aprendía las bases del scraping web

![1.jpg]


## Características

Búsqueda: Busca cualquier término de producto ingresado por el usuario (ej. "tarjeta grafica" se convierte
en "tarjeta-grafica").

Extracción Paginada: Extrae automáticamente los datos de las primeras 5 páginas de resultados
(aprox. 240+ productos).

Limpieza de Datos: Sanea los precios de los productos (ej. "1.748" -> 1748.0) para permitir un análisis de
datos real.

Salida a CSV: Guarda los resultados en un archivo .csv nombrado dinámicamente (ej. tarjeta-grafica.csv) para
fácil importación a Excel o Google Sheets.


Implementa una pausa de 3 segundos (time.sleep(3)) entre cada petición de página para evitar bloqueos de IP
y no sobrecargar el servidor.


![2.jpg]


## Requisitos

Las dependencias de Python están listadas en requirements.txt.

	requests

	beautifulsoup4

	lxml


## Uso

Clonar el Repositorio (Opcional):

git clone 
cd 


Crear un Entorno Virtual (Recomendado):

python -m venv .venv
source .venv/bin/activate


Instalar Dependencias:

pip install -r requirements.txt


Ejecutar el Script:

python script.py


Ingresar Búsqueda:
El script te pedirá en la terminal que ingreses tu búsqueda.

Escribe el objeto que deseas buscar:   laptop lenovo


Salida

El script imprimirá en la terminal las URLs de las páginas que está scrapeando y, al finalizar, 
creará un archivo CSV en el mismo directorio.

Entrada: laptop lenovo

Salida: laptop-lenovo.csv

El archivo CSV contendrá las columnas: nombre, precio, moneda, url.

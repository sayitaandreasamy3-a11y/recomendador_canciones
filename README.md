RECOMENDADOR DE CANCIONES
Integrantes:
Andrea Samantha Cruz Arredondo
Adriana Paola López Jiménez
Hugo Salvador Juarez Velázquez

# 1. Resumen
Nuestro proyecto consiste en el desarrollo de un recomendador de canciones utilizando el lenguaje de programación Python. La finalidad de nuestra aplicación es ayudar a nuestros usuarios a encontrar canciones que tengan características musicales similares a otra canción de su elección, facilitando así el descubrimiento de canciones nuevas.
Nuestro programa cuenta con una ventana donde se puede escribir el nombre de una canción, buscarla y seleccionar una de las coincidencias para conocer otras cinco canciones similares. Donde las recomendaciones utilizan características musicales de las canciones, como el ritmo, la energía, el volumen, la velocidad y otras características de audio. También donde se toma en cuenta el género musical para buscar canciones del mismo género.
Para realizar nuestro proyecto utilizamos un conjunto de datos en formato CSV que contiene información de diferentes canciones, como su nombre, artista, género musical, popularidad y distintas características de audio. Esta información permite que el programa realice comparaciones y encuentre canciones que tengan características parecidas.
Donde nuestro proyecto busca demostrar cómo se pueden utilizar los datos, la programación y diferentes herramientas tecnológicas para crear una aplicación que ayude a los usuarios a descubrir música de una manera sencilla.
# 2. Introducción: problema
Actualmente existe una gran cantidad de canciones de diferentes artistas, géneros y estilos musicales. Debido a esta variedad, en ocasiones suele ser complicado encontrar música nueva que tenga características parecidas a las canciones que escuchamos usualmente.
A partir de esta necesidad surge la idea de desarrollar un recomendador de canciones que permita encontrar opciones musicales tomando como referencia una canción seleccionada por el usuario.
El problema que busca atender nuestro proyecto es la dificultad de encontrar canciones similares de una manera sencilla y organizada. Para ello, se utiliza información musical que permite comparar las características de diferentes canciones y encontrar aquellas que presentan mayor semejanza.


# 3. Objetivos
Objetivo general
Desarrollar un programa en Python que permita buscar canciones y recomendar otras que tengan características musicales similares, mediante el uso de un conjunto de datos y métodos de comparación que faciliten el descubrimiento de nueva música.
Objetivos particulares
-Crear una página sencilla y fácil de usar, donde cualquier persona puede buscar canciones sin tener que escribir comandos en la computadora.
-Crear un archivo con una base de datos que contenga información de las canciones, sus artistas, géneros y características musicales.
-Revisar y organizar los datos para eliminar información incompleta o repetida y poder trabajar mejor con las canciones y así el usuario encuentre canciones escribiendo su nombre o solamente una parte de él.
-Comparar las características musicales de las canciones para identificar cuáles se parecen más entre sí.
-Utilizar un método de comparación que nos ayude a ordenar las canciones según qué tan parecidas son.
-Que muestre cinco canciones que tengan características similares a la que el usuario haya elegido.
-Finalmente que reúna la búsqueda y las recomendaciones en una misma ventana para que quien lo utilice pueda descubrir música nueva de una manera más fácil.
# 4. Solución y evidencia
Para resolver el problema desarrollamos una aplicación de escritorio utilizando Python. En donde el programa permite que el usuario busque una canción por su nombre y obtenga recomendaciones de otras canciones que tengan características musicales parecidas.
El funcionamiento comienza cuando se carga el conjunto de datos. Posteriormente, el programa organiza la información, prepara las características musicales y crea una interfaz gráfica para que el usuario pueda realizar sus búsquedas.
Una vez que el usuario escribe el nombre de una canción, el sistema busca coincidencias dentro del archivo. Cuando se selecciona una de ellas, el programa compara sus características musicales con las de otras canciones del mismo género y muestra las cinco que obtuvieron los resultados de similitud.
De esta manera, el programa primero permite encontrar una canción dentro del conjunto de datos y después utiliza esa canción como referencia para generar las recomendaciones.


Herramientas y bibliotecas utilizadas
Python
Es el lenguaje que se utilizó para crear el programa. Con él se escribieron las instrucciones para buscar canciones, compararlas y mostrar recomendaciones.
Tkinter
Se utilizó para crear la ventana del programa. Gracias a esta herramienta se pueden agregar botones, cuadros para escribir, listas de canciones y otros elementos que permiten utilizar la aplicación.
Pandas
Se utiliza para abrir y organizar el archivo que contiene las canciones. También permite seleccionar la información necesaria y quitar los datos que están incompletos o repetidos.
Scikit-learn
Es una biblioteca que ayuda a realizar los cálculos necesarios para comparar las canciones. Donde en nuestro utilizamos dos herramientas: MinMaxScaler, que ayuda a poner las características musicales en una misma escala, y cosine_similarity, que permite calcular qué tan parecidas son dos canciones.
Pathlib
Se utiliza para encontrar el archivo donde está guardada la información de las canciones. En este caso, ayuda al programa a localizar dataset.csv dentro de la carpeta data.
Uso de Claude durante el desarrollo del proyecto
Durante la creación y el desarrollo de nuestra aplicacion recomendadora de canciones también se utilizó Claude, una herramienta de inteligencia artificial que sirvió como apoyo durante el proceso de programación.
Se recurrió a esta herramienta para apoyar el desarrollo de la aplicación y la construcción de sus diferentes partes, buscando que el programa pudiera cumplir con su objetivo principal: permitir la búsqueda de canciones y mostrar recomendaciones musicales.
Su utilización formó parte del proceso de elaboración del proyecto, como una herramienta adicional de apoyo para trabajar en el desarrollo de la aplicación.
El resultado fue un programa que integra una interfaz gráfica, la búsqueda de canciones y un sistema de recomendaciones basado en las características musicales de cada canción.
Conjunto de datos utilizado
Para que el recomendador funcione, se utiliza un archivo llamado dataset.csv, que contiene información de diferentes canciones.
El archivo incluye datos como el nombre de la canción, el artista, el género musical y su popularidad. También contiene nueve características musicales que sirven para comparar las canciones:
•	danceability: qué tan bailable es una canción.
•	energy: cuánta energía tiene.
•	loudness: qué tan fuerte es su sonido.
•	speechiness: qué tanta presencia tiene las palabras habladas.
•	acousticness: qué tan acústica es.
•	instrumentalness: qué tanto contenido instrumental tiene.
•	liveness: qué tanta relación tiene con una presentación en vivo.
•	valence: qué tan alegre o positiva es su música.
•	tempo: qué tan rápido es su ritmo.
Nuestro archivo contiene track_id, que identifica cada canción. Estos datos permiten que el programa encuentre canciones parecidas tomando en cuenta sus características musicales y no solamente su nombre o artista.
Donde después se limpiaron los datos con Pandas, eliminando canciones repetidas o con información incompleta. Después, se prepararon las nueve características musicales con MinMaxScaler para que pudieran compararse en una misma escala. Para encontrar canciones parecidas se utilizó cosine_similarity, que permite comparar sus características.
Y finalmente nuestra aplicación cuenta con una interfaz gráfica creada con Tkinter,  que en nuestro proyecto se utilizó para crear la ventana del recomendador, donde el usuario puede escribir el nombre de una canción, realizar búsquedas y consultar los resultados sin necesidad de escribir instrucciones en el código.
Al buscar una canción, los resultados aparecen ordenados por popularidad y se muestran hasta 100 coincidencias. Después, al seleccionar una canción, el programa busca otras cinco del mismo género que tengan características musicales similares y muestra su porcentaje de similitud.
Con las pruebas realizadas se comprobó que el programa puede cargar los datos, buscar canciones y generar recomendaciones correctamente. Así, se obtuvo una aplicación sencilla que ayuda a encontrar música parecida a partir de una canción seleccionada.
Repositorio de GitHub: [Agregar aquí el enlace del repositorio].

# 5. Conclusiones
Mediante el desarrollo de nuestro proyecto logramos crear un recomendador de canciones en Python que te permite buscar una canción y encontrar otras que tengan características musicales similares. Durante su elaboración se aprendimos a utilizar diferentes herramientas para organizar información, preparar datos y realizar comparaciones.
Una de las cosas más importantes que aprendimos fue la limpieza de los datos, ya que permitió eliminar canciones repetidas o con información incompleta. También donde comprendimos la importancia de utilizar Tkinter para crear una interfaz gráfica que facilita el uso del programa, permitiendo realizar búsquedas y consultar recomendaciones desde una misma ventana. Las pruebas realizadas permitieron comprobar que nuestra aplicación carga los datos, encuentra canciones y muestra recomendaciones de manera correcta.
También una de las posibles mejoras para nuestra aplicación podría ser ampliar la cantidad de canciones, permitir recomendaciones de diferentes géneros y agregar más opciones de búsqueda. En general, nuestro proyecto permitió aplicar los conocimientos de programación y análisis de datos para crear una herramienta funcional que facilita descubrir música nueva.
# 6. Reproducibilidad
-Estructura de carpetas:
Para que el programa funcione correctamente, es necesario mantener los archivos organizados de la siguiente manera:
•	recomendador_canciones
 app_recomendador.py
 requirements.txt
.gitignore
README.md
data
 dataset.csv
-Cada archivo tiene una función dentro del proyecto:
•	app_recomendador.py: contiene el código principal del recomendador de canciones.
•	requirements.txt: contiene las bibliotecas externas que se necesitan instalar.
•	.gitignore: indica qué archivos temporales o carpetas no deben incluirse en el repositorio.
•	data/dataset.csv: contiene la información de las canciones que utiliza el programa.
Es importante conservar el archivo dataset.csv dentro de la carpeta data, ya que el programa busca el archivo específicamente en esa ubicación.
-Para ejecutar el proyecto se necesita: 
•	Tener Python instalado en la computadora. El proyecto se probó utilizando Python 3.13.
•	Contar con las bibliotecas Pandas y Scikit-learn.
•	Tener disponible Tkinter para mostrar la interfaz gráfica.
•	Contar con el archivo dataset.csv.
•	Tener los archivos organizados de acuerdo con la estructura indicada anteriormente.
 -Instalación del proyecto:
Para instalar el proyecto, primero se deben descargar los archivos del repositorio de GitHub y abrir la carpeta principal en Visual Studio Code. Después, se debe abrir una terminal y verificar que se encuentre ubicada dentro de la carpeta donde está guardado el archivo app_recomendador.py.
Una vez hecho esto, se deben instalar las bibliotecas necesarias para que el programa funcione. Para hacerlo, se ejecuta el siguiente comando:
pip install -r requirements.txt
El archivo requirements.txt contiene las bibliotecas que utiliza el proyecto:
•	pandas: permite leer y organizar los datos de las canciones.
•	scikit-learn: permite preparar las características musicales y comparar las canciones.
Al ejecutar el comando, se instalarán automáticamente estas bibliotecas.
-Ejecución del programa:
Después de instalar las bibliotecas, se puede iniciar el recomendador desde la terminal con el siguiente comando:
python app_recomendador.py
Al ejecutarlo, se abrirá la ventana principal del programa y se cargará la información del archivo dataset.csv y preparará las características musicales. Cuando termine este proceso, aparecerá un mensaje indicando que las canciones están listas para buscarse. Una vez que los datos estén listos, el usuario podrá escribir el nombre de una canción en el buscador, presionar el botón Buscar y seleccionar una de las coincidencias.
Finalmente, el programa mostrará cinco canciones que tienen características musicales similares a la canción seleccionada.

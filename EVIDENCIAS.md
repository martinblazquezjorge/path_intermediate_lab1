# Evidencias de mi práctica

## Identificación

Nombre/equipo: Maite Urda/. Fecha y Python usado: 30/11/2026 / Python 3.12.10

## Comprobaciones reales

### Tarea 1 · Modelar Incident y Prediction

| Comando o escenario | Resultado obtenido | Archivo o prueba que lo demuestra |
|---|---|---|
| Incident y Prediction son dataclasses congeladas| dataclasses.FrozenInstanceError |Doc_evidencias.doc|
|---|---|---|
| Rechaza ID vacío y descripción menor de diez caracteres| DomainValidationError| Doc_evidencias.doc|
|---|---|---|
| Rechaza importe negativo| DomainValidationError|Doc_evidencias.doc|
|---|---|---|
| Rechaza confianza fuera de [0,1] y prioridad desconocida| DomainValidationError|Doc_evidencias.doc|
|---|---|---|
| Pasas los Test|2 passed|Doc_evidencias.doc|

### Tarea 2 ·Cargar CSV sin contaminar el dominio

| Comando o escenario | Resultado obtenido | Archivo o prueba que lo demuestra |
|---|---|---|
| Carga tres Incident tipados desde incidents.csv| Una lista de objetos Incident con los datos del fichero | Doc_evidencias.doc|
|---|---|---|
| Valida urgent y convierte false a False sin bool(cadena)|ValueError cuando el valor de urgent no ses True o False y una variable de tipo booleano | Doc_evidencias.doc|
|---|---|---|
| Carga pares de entrenamiento y conserva las validaciones de dominio| Una lista de tuplas con los datos del fichero training.csv lista para entrenar al modelo.|Doc_evidencias.doc|
|---|---|---|
| Ejecución de los Test|2 passed|Doc_evidencias.doc|

### Tarea 3 · Integrar el clasificador proporcionado

| Comando o escenario | Resultado obtenido | Archivo o prueba que lo demuestra |
|---|---|---|
| Usa fit y predict con sus contratos sin reimplementar Naive Bayes| Obtenemos un modelo entrenado preparado para predecir| Doc_evidencias.doc|
|---|---|---|
| Conserva categoría no vacía y confianza válida|Obtengo una categoría no vacía y una confianza entre 0 y 1 | Doc_evidencias.doc|
|---|---|---|
| Ejecución de los Test|1 passed|Doc_evidencias.doc|

### Tarea 4 ·Aplicar una política explícita de prioridad

| Comando o escenario | Resultado obtenido | Archivo o prueba que lo demuestra |
|---|---|---|
| Urgencia o importe ≥10.000| Obtenemos el valor esperado HIGH| Doc_evidencias.doc|
|---|---|---|
| Entre 1.000 y menos de 10.000 sin urgencia| Obtenemos MEDIUM y por debajo LOW| Doc_evidencias.doc|
|---|---|---|
| Demuestra 999,99 / 1.000 / 9.999,99 / 10.000 y urgente con importe bajo| Obtnemos resultados de LOW/ MEDIUM/MEDIUM/HIG/HIG| Doc_evidencias.doc|
|---|---|---|
| Ejecución de los Test|4 passed|Doc_evidencias.doc|

### Tarea 5 ·Orquestar y exportar predicciones

| Comando o escenario | Resultado obtenido | Archivo o prueba que lo demuestra |
|---|---|---|
| Recibe dependencias y delega categoría y prioridad|La clase IncidentClassificationService recibe la politica y el clasificador a utilizar y classify utiliza esos protocolos para realizar la clasificación.| Doc_evidencias.doc|
|---|---|---|
| Conserva identificador, orden y número de entradas|Observamos que el identificador se mantiene y el orden y núero de incidencias se mantiene, apareciendo estas útimas clasificadas.| Doc_evidencias.doc|
|---|---|---|
| Cada predicción incluye una explicación coherente con sus campos|Todas las predicciones incluye una explicación haciendo alusiós a los valores de sus campos | Doc_evidencias.doc|
|---|---|---|
| Ejecución de los Test|2 passed|Doc_evidencias.doc|

### Tarea 6 ·Entregar un CLI probado de extremo a extremo

| Comando o escenario | Resultado obtenido | Archivo o prueba que lo demuestra |
|---|---|---|
| CLI procesa los tres registros desde las rutas indicadas| CLI se ejecuta sin errores y nos da el mensaje de que se han procesado 3 incidencias sintéticas y que se ha creado el .json en el directorio indicado| Doc_evidencias.doc|
|---|---|---|
| JSON UTF-8 válido con todos los campos y carpeta de salida creada.|.json ha sido creado y tiene el formato esperado para cada incidencia. | Doc_evidencias.doc|
|---|---|---|
| Ejecución de los Test|1 passed|Doc_evidencias.doc|

## Casos positivos y negativos

Las evidencias de los casos planteados se pueden encontrar en el fichero Doc_evidencias.doc, que se anexa al final de este documento.

1. Negativo → inc1 = Incident('FRC-N', 'Descripción suficientemente larga', 10000, False); inc1.amount_eur =300  → No me deja actualizar un atributo del objeto → Al ser una clase de tipo dataclass,con el parámetro frozen a true, se define una clase que cuando se instancia crea objetos invariables, es decir que no se pueden modificar sus atributos una vez creado.

 2. Positivo → Se ejecutan todos los test y todos pasan la validación → Se ejecutan los test para cada una de las tareas y todos pasan la validación

 3. Positivo →  Se ejecuta el siguiente comando para comprobar límites: python -c "
from frc_incidents.service import *
inc1 = Incident('FRC-N', 'Descripción suficientemente larga',999.99 , False)
inc2 = Incident('FRC-N', 'Descripción suficientemente larga',1000 , False)
inc3 = Incident('FRC-N', 'Descripción suficientemente larga',9999.99, False)
inc4 = Incident('FRC-N', 'Descripción suficientemente larga',10000 , False)
inc5 = Incident('FRC-N', 'Descripción suficientemente larga',1 , True)
prior1=PriorityPolicy().calculate(inc1)
print(prior1)
prior2=PriorityPolicy().calculate(inc2)
print(prior2)
prior3=PriorityPolicy().calculate(inc3)
print(prior3)
prior4=PriorityPolicy().calculate(inc4)
print(prior4)
prior5=PriorityPolicy().calculate(inc5)
print(prior5) →  Se observa que todas las prioridades asignadas son correctas conforme al algoritmo especificado →  La funcion calculate se basa principalmente en los atributos amount_eur y urgent y el algoritmo aplicado es el ya definido en la práctica.

1. Negativo → python -c "
from frc_incidents.domain import *
from frc_incidents.repositories import  _as_bool
inc1 = Incident('FRC-N', 'Descripción suficientemente larga',10000, 'Falso')
es_boolean= _as_bool(inc1.urgent)
print(type(es_boolean)) → Se obtiene ValueError: urgent debe ser true o false → Al recibir el valor Falso y no corresponderse con True o False, no saber convertirlo a boolean y devuelve una excpeción que para el proceso.

## Decisiones y limitaciones

Dentro de las limitaciones, en mi caso, durante todo el laboratorio me ha costado un poco seguir el vocabulario y tener claro que había que hacer, sobre todo en aquellas tareas que no había que implementar ni modificar nada y solo había que entender el código y probrar. 
El tiempo asignados a las tareas del laboratorio, en este primer laboratorio, donde no se explican los componentes y se utiliza una codificación más compleja para una persona que conoce las bases del python, pero que no trabaja habitualmente con el, es bastante excaso. Solo en este documento me he tirado todo el día, mas de 8 horas, lanzando pruebas que ya había lanzado y no guardado y recuperando evidencias.

## Ayuda consultada y comprensión

A lo largo de todo el laboratorio he consultado varias veces algunas sentencias de python con herramientas IA, realmente la funcionalidad de IA que te sale en el buscador de google, nada muy sofisticado. Esto es debido a que mi nivel de python es de principiante y había sentencias que no había visto y no sabía que significaban, como por ejemplo "def predict(self, text: str) -> tuple[str, float]: ..." que solo tenía la definción, o por ejemplo la funcion  __post_init__ que no sabía que era, así como lo que es una clase dataclass y funciones de otras clases importadas que no conocía.
Ahora sé que una clase invariante o congelada, es aquella en la que una vez instancias objetos de ella, no puedes modificar el valor de sus atributos.
Siguiendo la rúbrica:

1. categoría frente a prioridad y una invariante.
Categoría es un atributo de la clase prediction que contiene la tipología de tipo de riesgo de la operación, que es asignada por el clasificador de indidencias antes de crear el obtjeto prediction. 
Prioridad también es un atributo de la clase prediction, que se calcula en el metodo *calculate* de la clase PriorityPolicy, que asigna una prioridad en función del importe y la urgencia de la transacción. Esta clase es una clase de tipo invariante o congelada, que tal y como explico arriba, sus atributos no pueden ser modificados una vez que dicha clase es instanciada para crear un nuevo objeto.

2. Registra comandos, resultados reales y ayuda consultada
La ayuda consultada ya lo he comentado anteriormente y los comandos utilizados y resultados reales se pueden ver de sobra en los apartados anteriores.

3. Declara datos sintéticos, limitación y decisión humana
Los datos sintéticos utilizados son los ejemplos modificados que venían en la guía y los ficheros del directorio data que ya había en el proyecto.

## Autoevaluación

Una fila por subcriterio de RUBRICA.md: puntos solicitados y evidencia localizable. No confundir el resultado esperado con un resultado ejecutado.
|---|---|---|
| Subcriterio | Puntos concedidos | Evidencia: archivo, prueba o ejecución| Mejora necesaria|
|---|---|---|
| Incident y Prediction son dataclasses congeladas | 4 | Doc_evidencias.doc| N/A|
|---|---|---|
| Rechaza ID vacío y descripción menor de diez caracteres | 4 | Doc_evidencias.doc| N/A|
|---|---|---|
| Rechaza importe negativo | 4 | Doc_evidencias.doc| N/A|
|---|---|---|
| Rechaza confianza fuera de [0,1] y prioridad desconocida | 3 | Doc_evidencias.doc| N/A|
|---|---|---|
| Carga tres Incident tipados desde incidents.csv | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Valida urgent y convierte false a False sin bool(cadena) | 5| Doc_evidencias.doc| N/A|
|---|---|---|
| Carga pares de entrenamiento y conserva las validaciones de dominio | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Usa fit y predict con sus contratos sin reimplementar Naive Bayes | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Conserva categoría no vacía y confianza válida | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Urgencia o importe ≥10.000 da HIGH.| 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Entre 1.000 y menos de 10.000 sin urgencia da MEDIUM; por debajo da LOW | 5 | Doc_evidencias.doc| N/A|
|---|---|---| 
| Demuestra 999,99 / 1.000 / 9.999,99 / 10.000 y urgente con importe bajo | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Recibe dependencias y delega categoría y prioridad | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Conserva identificador, orden y número de entradas | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Cada predicción incluye una explicación coherente con sus campos | 5 | Doc_evidencias.doc| N/A|
|---|---|---| 
| CLI procesa los tres registros desde las rutas indicadas | 5 | Doc_evidencias.doc| N/A|
|---|---|---| 
| JSON UTF-8 válido con todos los campos y carpeta de salida creada | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| La suite proporcionada pasa sin desactivar aserciones | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Aporta evidencia de límites y del rechazo de urgent inválido | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Explica categoría frente a prioridad y una invariante | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Registra comandos, resultados reales y ayuda consultada | 5 | Doc_evidencias.doc| N/A|
|---|---|---|
| Declara datos sintéticos, limitación y decisión humana | 5 | Doc_evidencias.doc| N/A|
|---|---|---|

## Documento de evidencias
[text](../Doc_Evidencias.docx)
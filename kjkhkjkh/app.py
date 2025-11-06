import os
import logging
import json
import random
from flask import Flask, render_template

# Configure logging for debugging
logging.basicConfig(level=logging.DEBUG)

# Create the Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key-change-in-production")

# Lesson data for reading comprehension with randomized texts (10 lessons, 3 variants each)
COMPRENSION_LESSONS = {
    1: {
        "id": 1,
        "title": "Comprensión de Lectura 1",
        "subtitle": "Nivel Básico - Ciencia",
        "variants": [
            {
                "text": """La fotosíntesis es el proceso mediante el cual las plantas convierten la luz solar en energía química. Este proceso fundamental ocurre en los cloroplastos, orgánulos especializados que contienen clorofila, el pigmento verde que absorbe la luz. Durante la fotosíntesis, las plantas toman dióxido de carbono del aire y agua del suelo para producir glucosa y oxígeno. La ecuación química simplificada es: 6CO2 + 6H2O + energía lumínica → C6H12O6 + 6O2. Este proceso no solo proporciona energía a la planta, sino que también produce el oxígeno que respiramos los animales. La fotosíntesis se divide en dos fases principales: las reacciones dependientes de la luz, que ocurren en los tilacoides, y el ciclo de Calvin, que se lleva a cabo en el estroma del cloroplasto. Sin la fotosíntesis, la vida en la Tierra tal como la conocemos no sería posible.""",
                "questions": [
                    {
                        "question": "¿Dónde ocurre principalmente la fotosíntesis en las plantas?",
                        "options": ["En las raíces", "En los cloroplastos", "En el núcleo celular", "En la membrana celular"],
                        "correct_answer": 1,
                        "explanation": "La fotosíntesis ocurre en los cloroplastos, que son orgánulos especializados que contienen clorofila para absorber la luz solar."
                    },
                    {
                        "question": "¿Cuáles son los productos principales de la fotosíntesis?",
                        "options": ["Dióxido de carbono y agua", "Glucosa y oxígeno", "Clorofila y energía", "Agua y luz solar"],
                        "correct_answer": 1,
                        "explanation": "Los productos principales de la fotosíntesis son la glucosa (que almacena energía) y el oxígeno (que liberan las plantas al ambiente)."
                    },
                    {
                        "question": "¿Cuáles son las dos fases principales de la fotosíntesis mencionadas en el texto?",
                        "options": ["Absorción y liberación", "Día y noche", "Reacciones dependientes de la luz y ciclo de Calvin", "Entrada y salida de gases"],
                        "correct_answer": 2,
                        "explanation": "Las dos fases principales son las reacciones dependientes de la luz (en los tilacoides) y el ciclo de Calvin (en el estroma)."
                    }
                ]
            },
            {
                "text": """La respiración celular es el proceso por el cual las células descomponen la glucosa para obtener energía utilizable en forma de ATP. Este proceso es fundamental para la supervivencia de todos los organismos vivos. La respiración celular ocurre en tres etapas principales: la glucólisis, que se lleva a cabo en el citoplasma; el ciclo de Krebs, que ocurre en la matriz mitocondrial; y la cadena de transporte de electrones, que se realiza en las crestas mitocondriales. Durante la glucólisis, una molécula de glucosa se divide en dos moléculas de piruvato, generando ATP y NADH. El ciclo de Krebs procesa el piruvato para producir más NADH, FADH2 y CO2. Finalmente, la cadena de transporte de electrones utiliza el NADH y FADH2 para generar grandes cantidades de ATP. En presencia de oxígeno, la respiración celular es muy eficiente, produciendo hasta 38 moléculas de ATP por cada molécula de glucosa.""",
                "questions": [
                    {
                        "question": "¿Cuál es la función principal de la respiración celular?",
                        "options": ["Producir oxígeno", "Descomponer glucosa para obtener ATP", "Crear clorofila", "Absorber luz solar"],
                        "correct_answer": 1,
                        "explanation": "La respiración celular descompone la glucosa para obtener energía utilizable en forma de ATP para las células."
                    },
                    {
                        "question": "¿Dónde ocurre la glucólisis?",
                        "options": ["En las mitocondrias", "En el citoplasma", "En los cloroplastos", "En el núcleo"],
                        "correct_answer": 1,
                        "explanation": "La glucólisis es la primera etapa de la respiración celular y se lleva a cabo en el citoplasma de la célula."
                    },
                    {
                        "question": "¿Cuántas moléculas de ATP puede producir la respiración celular por cada molécula de glucosa?",
                        "options": ["12 moléculas", "24 moléculas", "38 moléculas", "42 moléculas"],
                        "correct_answer": 2,
                        "explanation": "En condiciones aeróbicas, la respiración celular puede producir hasta 38 moléculas de ATP por cada molécula de glucosa."
                    }
                ]
            },
            {
                "text": """El ADN (ácido desoxirribonucleico) es la molécula que contiene las instrucciones genéticas de todos los seres vivos. Su estructura de doble hélice fue descubierta por Watson y Crick en 1953, basándose en los trabajos de Rosalind Franklin. El ADN está compuesto por cuatro bases nitrogenadas: adenina (A), timina (T), guanina (G) y citosina (C). Estas bases se emparejan de manera específica: la adenina siempre se une con la timina, y la guanina con la citosina. Esta complementariedad de bases es crucial para la replicación del ADN y la síntesis de proteínas. Los genes son segmentos específicos de ADN que codifican para proteínas particulares. Durante la transcripción, la información del ADN se copia al ARN mensajero, que luego se traduce en proteínas en los ribosomas. Este proceso de flujo de información genética, conocido como el dogma central de la biología molecular, es fundamental para el funcionamiento de todas las células.""",
                "questions": [
                    {
                        "question": "¿Quiénes descubrieron la estructura de doble hélice del ADN?",
                        "options": ["Darwin y Mendel", "Watson y Crick", "Fleming y Pasteur", "Curie y Einstein"],
                        "correct_answer": 1,
                        "explanation": "James Watson y Francis Crick descubrieron la estructura de doble hélice del ADN en 1953."
                    },
                    {
                        "question": "¿Con qué base se empareja la adenina en el ADN?",
                        "options": ["Guanina", "Timina", "Citosina", "Uracilo"],
                        "correct_answer": 1,
                        "explanation": "En el ADN, la adenina siempre se empareja con la timina a través de puentes de hidrógeno."
                    },
                    {
                        "question": "¿Qué es un gen según el texto?",
                        "options": ["Una proteína específica", "Un segmento de ADN que codifica proteínas", "Un tipo de célula", "Un organismo microscópico"],
                        "correct_answer": 1,
                        "explanation": "Un gen es un segmento específico de ADN que contiene la información para codificar una proteína particular."
                    }
                ]
            }
        ]
    },
    2: {
        "id": 2,
        "title": "Comprensión de Lectura 2",
        "subtitle": "Nivel Básico - Historia",
        "variants": [
            {
                "text": """La Revolución Industrial fue un período de transformación económica y social que comenzó en Inglaterra a mediados del siglo XVIII y se extendió por Europa y América del Norte durante los siglos XVIII y XIX. Este cambio radical marcó la transición de una economía agrícola y artesanal a una economía mecanizada y manufacturera. La invención de la máquina de vapor por James Watt en 1769 fue crucial para este desarrollo, ya que proporcionó una fuente de energía confiable que no dependía de la fuerza humana, animal o natural como el agua y el viento. Las fábricas comenzaron a concentrar la producción en edificios especializados, reemplazando el sistema doméstico de manufactura. Esto llevó a la urbanización masiva, ya que las personas se trasladaron del campo a las ciudades en busca de trabajo. La Revolución Industrial también trajo cambios sociales significativos, incluyendo el surgimiento de la clase trabajadora industrial y nuevas condiciones laborales que eventualmente llevaron al desarrollo de movimientos sindicales.""",
                "questions": [
                    {
                        "question": "¿Cuándo y dónde comenzó la Revolución Industrial?",
                        "options": ["Francia, siglo XVII", "Inglaterra, mediados del siglo XVIII", "Alemania, siglo XIX", "Estados Unidos, finales del siglo XVIII"],
                        "correct_answer": 1,
                        "explanation": "La Revolución Industrial comenzó en Inglaterra a mediados del siglo XVIII, específicamente alrededor de 1760-1780."
                    },
                    {
                        "question": "¿Qué invención fue crucial para el desarrollo de la Revolución Industrial?",
                        "options": ["La imprenta", "La máquina de vapor", "El telégrafo", "La brújula"],
                        "correct_answer": 1,
                        "explanation": "La máquina de vapor inventada por James Watt en 1769 fue crucial porque proporcionó energía confiable e independiente de fuerzas naturales."
                    },
                    {
                        "question": "¿Qué cambio social importante trajo la Revolución Industrial?",
                        "options": ["La abolición de la esclavitud", "El surgimiento de la clase trabajadora industrial", "La democratización política", "La educación universal"],
                        "correct_answer": 1,
                        "explanation": "La Revolución Industrial llevó al surgimiento de una nueva clase trabajadora industrial y cambios en las condiciones laborales."
                    }
                ]
            },
            {
                "text": """El Renacimiento fue un movimiento cultural y artístico que surgió en Italia durante el siglo XIV y se extendió por Europa hasta el siglo XVI. Este período marcó la transición de la Edad Media a la Edad Moderna, caracterizándose por un renovado interés en la cultura clásica grecorromana, el humanismo y el desarrollo de las artes y ciencias. Figuras destacadas como Leonardo da Vinci, Miguel Ángel y Rafael revolucionaron el arte con técnicas innovadoras como la perspectiva lineal y el claroscuro. En literatura, autores como Dante, Petrarca y Boccaccio sentaron las bases de la literatura moderna. El Renacimiento también vio avances significativos en ciencia y tecnología, con personajes como Copérnico, quien propuso el modelo heliocéntrico del sistema solar, desafiando las creencias medievales. La invención de la imprenta por Gutenberg alrededor de 1440 facilitó la difusión del conocimiento y las ideas humanistas. Este período se caracterizó por el mecenazgo, donde familias adineradas como los Médici apoyaron económicamente a artistas y eruditos.""",
                "questions": [
                    {
                        "question": "¿En qué siglo y lugar surgió el Renacimiento?",
                        "options": ["Siglo XIII en Francia", "Siglo XIV en Italia", "Siglo XV en España", "Siglo XVI en Alemania"],
                        "correct_answer": 1,
                        "explanation": "El Renacimiento surgió en Italia durante el siglo XIV y se extendió por Europa hasta el siglo XVI."
                    },
                    {
                        "question": "¿Qué técnica artística fue innovadora durante el Renacimiento?",
                        "options": ["El pointillismo", "La perspectiva lineal", "El arte abstracto", "El impresionismo"],
                        "correct_answer": 1,
                        "explanation": "La perspectiva lineal fue una de las técnicas innovadoras desarrolladas durante el Renacimiento junto con el claroscuro."
                    },
                    {
                        "question": "¿Qué invención facilitó la difusión del conocimiento durante el Renacimiento?",
                        "options": ["El telescopio", "La imprenta", "La brújula", "El reloj mecánico"],
                        "correct_answer": 1,
                        "explanation": "La invención de la imprenta por Gutenberg alrededor de 1440 facilitó enormemente la difusión del conocimiento y las ideas humanistas."
                    }
                ]
            },
            {
                "text": """La caída del Imperio Romano de Occidente en el año 476 d.C. marcó el final de una era y el comienzo de lo que tradicionalmente se conoce como la Edad Media. El último emperador romano de Occidente, Rómulo Augusto, fue depuesto por Odoacro, un líder germánico. Esta caída no fue un evento súbito, sino el resultado de un largo proceso de declive que incluyó crisis económicas, presión de pueblos bárbaros, divisiones internas y la pérdida de control militar. Los problemas económicos incluyeron devaluación de la moneda, altos impuestos y disminución del comercio. Las invasiones bárbaras, especialmente de visigodos, vándalos y hunos, ejercieron presión constante en las fronteras del imperio. Internamente, el imperio sufrió guerras civiles frecuentes y crisis de liderazgo. Paradójicamente, el Imperio Romano de Oriente, también conocido como Imperio Bizantino, continuó existiendo durante casi mil años más, hasta 1453, conservando muchas tradiciones romanas y llegando a ser un importante centro de cultura y comercio.""",
                "questions": [
                    {
                        "question": "¿En qué año cayó el Imperio Romano de Occidente?",
                        "options": ["456 d.C.", "476 d.C.", "496 d.C.", "516 d.C."],
                        "correct_answer": 1,
                        "explanation": "El Imperio Romano de Occidente cayó en el año 476 d.C. cuando Rómulo Augusto fue depuesto por Odoacro."
                    },
                    {
                        "question": "¿Quién fue el último emperador romano de Occidente?",
                        "options": ["Julio César", "Rómulo Augusto", "Constantino", "Odoacro"],
                        "correct_answer": 1,
                        "explanation": "Rómulo Augusto fue el último emperador romano de Occidente antes de ser depuesto en 476 d.C."
                    },
                    {
                        "question": "¿Hasta cuándo existió el Imperio Romano de Oriente?",
                        "options": ["1204", "1453", "1492", "1517"],
                        "correct_answer": 1,
                        "explanation": "El Imperio Romano de Oriente o Bizantino continuó existiendo hasta 1453, casi mil años después de la caída de Occidente."
                    }
                ]
            }
        ]
    },
    3: {
        "id": 3,
        "title": "Comprensión de Lectura 3",
        "subtitle": "Nivel Intermedio - Tecnología",
        "variants": [
            {
                "text": """La inteligencia artificial ha revolucionado múltiples industrias en las últimas décadas. El aprendizaje automático, una rama de la IA, permite a las computadoras aprender de datos sin ser programadas explícitamente. Las redes neuronales artificiales, inspiradas en el cerebro humano, son fundamentales para el deep learning. Estas redes procesan información a través de capas de nodos interconectados, identificando patrones complejos en grandes conjuntos de datos. Aplicaciones como el reconocimiento de voz, la visión por computadora y los sistemas de recomendación dependen de estos algoritmos. Sin embargo, surgen desafíos éticos importantes: sesgos en los datos de entrenamiento pueden perpetuar discriminación, y la falta de transparencia en las decisiones de la IA plantea preocupaciones sobre responsabilidad y confianza.""",
                "questions": [
                    {
                        "question": "¿Qué permite el aprendizaje automático a las computadoras?",
                        "options": ["Programarse a sí mismas", "Aprender de datos sin programación explícita", "Crear redes sociales", "Reemplazar programadores"],
                        "correct_answer": 1,
                        "explanation": "El aprendizaje automático permite que las computadoras aprendan de datos sin necesidad de ser programadas explícitamente para cada tarea."
                    },
                    {
                        "question": "¿En qué se inspiran las redes neuronales artificiales?",
                        "options": ["En la naturaleza", "En el cerebro humano", "En las redes de computadoras", "En patrones matemáticos"],
                        "correct_answer": 1,
                        "explanation": "Las redes neuronales artificiales están inspiradas en la estructura y funcionamiento del cerebro humano."
                    },
                    {
                        "question": "¿Qué desafío ético menciona el texto sobre la IA?",
                        "options": ["Alto costo", "Sesgos en datos de entrenamiento", "Consumo energético", "Velocidad de procesamiento"],
                        "correct_answer": 1,
                        "explanation": "El texto menciona que los sesgos en los datos de entrenamiento pueden perpetuar discriminación como un desafío ético."
                    }
                ]
            }
        ]
    },
    4: {
        "id": 4,
        "title": "Comprensión de Lectura 4",
        "subtitle": "Nivel Intermedio - Ecología",
        "variants": [
            {
                "text": """Los ecosistemas son sistemas complejos donde organismos interactúan entre sí y con su ambiente físico. La biodiversidad, variedad de vida en todas sus formas, es crucial para la resiliencia ecosistémica. Las cadenas alimentarias muestran el flujo de energía: los productores (plantas) capturan energía solar, los consumidores primarios (herbívoros) comen plantas, y los consumidores secundarios (carnívoros) se alimentan de herbívoros. Los descomponedores cierran el ciclo reciclando nutrientes. La pérdida de una especie puede desestabilizar todo el sistema mediante efectos en cascada. El cambio climático, la deforestación y la contaminación amenazan la biodiversidad global. La conservación requiere proteger hábitats, crear corredores ecológicos y reducir impactos humanos.""",
                "questions": [
                    {
                        "question": "¿Qué papel juegan los productores en las cadenas alimentarias?",
                        "options": ["Descomponer materia", "Capturar energía solar", "Cazar otros animales", "Reciclar nutrientes"],
                        "correct_answer": 1,
                        "explanation": "Los productores, principalmente plantas, capturan energía solar mediante la fotosíntesis."
                    },
                    {
                        "question": "¿Qué son los descomponedores según el texto?",
                        "options": ["Carnívoros grandes", "Organismos que reciclan nutrientes", "Plantas especiales", "Parásitos"],
                        "correct_answer": 1,
                        "explanation": "Los descomponedores cierran el ciclo de nutrientes reciclándolos al ecosistema."
                    },
                    {
                        "question": "¿Qué requiere la conservación de ecosistemas?",
                        "options": ["Solo crear parques", "Proteger hábitats y crear corredores ecológicos", "Eliminar depredadores", "Introducir especies exóticas"],
                        "correct_answer": 1,
                        "explanation": "La conservación requiere múltiples estrategias incluyendo protección de hábitats y creación de corredores ecológicos."
                    }
                ]
            }
        ]
    },
    5: {
        "id": 5,
        "title": "Comprensión de Lectura 5",
        "subtitle": "Nivel Intermedio-Avanzado - Economía",
        "variants": [
            {
                "text": """La economía global funciona como un sistema interconectado donde las decisiones en un país afectan a otros. La oferta y demanda determinan precios: cuando la demanda supera la oferta, los precios suben; cuando hay exceso de oferta, bajan. Los bancos centrales controlan la inflación mediante tasas de interés: subirlas enfría la economía reduciendo el gasto, bajarlas la estimula. El comercio internacional permite especialización: los países producen bienes donde tienen ventaja comparativa e importan el resto. Sin embargo, la globalización tiene costos: competencia puede destruir industrias locales, y crisis financieras se propagan rápidamente entre mercados conectados. Las políticas económicas deben balancear crecimiento, empleo y estabilidad.""",
                "questions": [
                    {
                        "question": "¿Qué ocurre con los precios cuando la demanda supera la oferta?",
                        "options": ["Bajan", "Se mantienen igual", "Suben", "Desaparecen"],
                        "correct_answer": 2,
                        "explanation": "Cuando la demanda supera la oferta, los precios tienden a subir debido a la mayor competencia por recursos limitados."
                    },
                    {
                        "question": "¿Cómo controlan los bancos centrales la inflación?",
                        "options": ["Imprimiendo dinero", "Mediante tasas de interés", "Prohibiendo importaciones", "Fijando precios"],
                        "correct_answer": 1,
                        "explanation": "Los bancos centrales controlan la inflación ajustando las tasas de interés para enfriar o estimular la economía."
                    },
                    {
                        "question": "¿Qué permite el comercio internacional según el texto?",
                        "options": ["Eliminar competencia", "Especialización por ventaja comparativa", "Autosuficiencia total", "Evitar crisis"],
                        "correct_answer": 1,
                        "explanation": "El comercio internacional permite que los países se especialicen en producir bienes donde tienen ventaja comparativa."
                    }
                ]
            }
        ]
    },
    6: {
        "id": 6,
        "title": "Comprensión de Lectura 6",
        "subtitle": "Nivel Avanzado - Física Cuántica",
        "variants": [
            {
                "text": """La mecánica cuántica desafía nuestra intuición sobre la realidad. A escala subatómica, las partículas exhiben dualidad onda-partícula: pueden comportarse como ondas o partículas dependiendo de cómo se observen. El principio de incertidumbre de Heisenberg establece que no podemos conocer simultáneamente con precisión la posición y el momento de una partícula. El entrelazamiento cuántico vincula partículas de modo que medir una afecta instantáneamente a la otra, sin importar la distancia. Einstein lo llamó "acción fantasmal a distancia". Estas propiedades contradicen la física clásica pero han sido verificadas experimentalmente. Las aplicaciones incluyen computación cuántica, que promete resolver problemas imposibles para computadoras clásicas, y criptografía cuántica para comunicaciones ultraseguras.""",
                "questions": [
                    {
                        "question": "¿Qué es la dualidad onda-partícula?",
                        "options": ["Dos tipos de partículas", "Partículas que se comportan como ondas o partículas", "Una teoría obsoleta", "Un tipo de radiación"],
                        "correct_answer": 1,
                        "explanation": "La dualidad onda-partícula significa que las partículas subatómicas pueden comportarse como ondas o partículas según cómo se observen."
                    },
                    {
                        "question": "¿Qué establece el principio de incertidumbre de Heisenberg?",
                        "options": ["Todo es incierto", "No podemos medir nada", "No podemos conocer simultáneamente posición y momento con precisión", "Las mediciones son siempre exactas"],
                        "correct_answer": 2,
                        "explanation": "El principio de incertidumbre establece que no podemos conocer simultáneamente con precisión la posición y el momento de una partícula."
                    },
                    {
                        "question": "¿Cómo llamó Einstein al entrelazamiento cuántico?",
                        "options": ["Física imposible", "Acción fantasmal a distancia", "Magia cuántica", "Error experimental"],
                        "correct_answer": 1,
                        "explanation": "Einstein llamó al entrelazamiento cuántico 'acción fantasmal a distancia' porque le parecía contradictorio."
                    }
                ]
            }
        ]
    },
    7: {
        "id": 7,
        "title": "Comprensión de Lectura 7",
        "subtitle": "Nivel Avanzado - Neurociencia",
        "variants": [
            {
                "text": """El cerebro humano contiene aproximadamente 86 mil millones de neuronas interconectadas formando redes complejas. La neuroplasticidad permite que el cerebro se reorganice creando nuevas conexiones sinápticas en respuesta a aprendizaje y experiencias. Los neurotransmisores como dopamina, serotonina y norepinefrina regulan estado de ánimo, motivación y cognición. La memoria se consolida durante el sueño, especialmente en fase REM, cuando el hipocampo transfiere información a la corteza para almacenamiento a largo plazo. Estudios de neuroimagen revelan que diferentes regiones cerebrales se especializan en funciones específicas, pero trabajan coordinadamente. Las emociones involucran la amígdala, mientras que la corteza prefrontal regula decisiones y control ejecutivo. Comprender estos mecanismos abre posibilidades para tratar trastornos neurológicos y psiquiátricos.""",
                "questions": [
                    {
                        "question": "¿Aproximadamente cuántas neuronas tiene el cerebro humano?",
                        "options": ["86 millones", "86 mil millones", "100 millones", "100 mil millones"],
                        "correct_answer": 1,
                        "explanation": "El cerebro humano contiene aproximadamente 86 mil millones de neuronas."
                    },
                    {
                        "question": "¿Durante qué fase del sueño se consolida principalmente la memoria?",
                        "options": ["Sueño profundo", "Fase REM", "Al despertar", "No se consolida durante el sueño"],
                        "correct_answer": 1,
                        "explanation": "La memoria se consolida especialmente durante la fase REM del sueño."
                    },
                    {
                        "question": "¿Qué región cerebral regula decisiones y control ejecutivo?",
                        "options": ["La amígdala", "El hipocampo", "La corteza prefrontal", "El cerebelo"],
                        "correct_answer": 2,
                        "explanation": "La corteza prefrontal es responsable de regular decisiones y el control ejecutivo."
                    }
                ]
            }
        ]
    },
    8: {
        "id": 8,
        "title": "Comprensión de Lectura 8",
        "subtitle": "Nivel Avanzado - Filosofía",
        "variants": [
            {
                "text": """La filosofía occidental moderna surge con el racionalismo de Descartes, quien propuso "Cogito, ergo sum" (Pienso, luego existo) como fundamento indubitable del conocimiento. El empirismo británico, representado por Locke, Berkeley y Hume, argumentó que todo conocimiento deriva de la experiencia sensorial. Kant intentó sintetizar ambas corrientes proponiendo que la mente estructura activamente la experiencia mediante categorías a priori. El existencialismo del siglo XX, con Sartre y Camus, enfatizó la libertad humana y la responsabilidad de crear significado en un universo absurdo. La fenomenología de Husserl buscó describir las estructuras de la conciencia tal como se experimentan. Estos debates filosóficos fundamentales sobre conocimiento, realidad y existencia continúan influyendo en el pensamiento contemporáneo.""",
                "questions": [
                    {
                        "question": "¿Qué propuso Descartes como fundamento del conocimiento?",
                        "options": ["La experiencia sensorial", "Cogito, ergo sum", "Las ideas innatas", "La revelación divina"],
                        "correct_answer": 1,
                        "explanation": "Descartes propuso 'Cogito, ergo sum' (Pienso, luego existo) como fundamento indubitable del conocimiento."
                    },
                    {
                        "question": "¿Qué argumentó el empirismo británico?",
                        "options": ["La razón es la única fuente de conocimiento", "Todo conocimiento deriva de la experiencia sensorial", "No hay conocimiento posible", "El conocimiento es innato"],
                        "correct_answer": 1,
                        "explanation": "El empirismo británico argumentó que todo conocimiento deriva de la experiencia sensorial."
                    },
                    {
                        "question": "¿Qué enfatizó el existencialismo del siglo XX?",
                        "options": ["La lógica pura", "La libertad humana y crear significado", "La tradición religiosa", "El determinismo científico"],
                        "correct_answer": 1,
                        "explanation": "El existencialismo enfatizó la libertad humana y la responsabilidad de crear significado en un universo absurdo."
                    }
                ]
            }
        ]
    },
    9: {
        "id": 9,
        "title": "Comprensión de Lectura 9",
        "subtitle": "Nivel Muy Avanzado - Astrofísica",
        "variants": [
            {
                "text": """La cosmología moderna describe un universo que comenzó con el Big Bang hace 13.8 mil millones de años. La expansión acelerada del universo, descubierta en 1998, sugiere la existencia de energía oscura que constituye aproximadamente 68% del contenido energético universal. La materia oscura, que no emite luz pero sí ejerce gravedad, forma el 27%, dejando solo 5% como materia ordinaria. Los agujeros negros, regiones donde la gravedad es tan intensa que ni la luz escapa, se forman cuando estrellas masivas colapsan. En su centro existe una singularidad donde las leyes físicas conocidas colapsan. Las ondas gravitacionales, predichas por Einstein y detectadas en 2015, son perturbaciones en el espacio-tiempo causadas por eventos cósmicos violentos. Estos descubrimientos revolucionan nuestra comprensión del cosmos.""",
                "questions": [
                    {
                        "question": "¿Qué porcentaje del universo constituye la energía oscura?",
                        "options": ["5%", "27%", "68%", "95%"],
                        "correct_answer": 2,
                        "explanation": "La energía oscura constituye aproximadamente 68% del contenido energético del universo."
                    },
                    {
                        "question": "¿Cuándo fueron detectadas las ondas gravitacionales?",
                        "options": ["1998", "2005", "2015", "2020"],
                        "correct_answer": 2,
                        "explanation": "Las ondas gravitacionales fueron detectadas por primera vez en 2015."
                    },
                    {
                        "question": "¿Qué existe en el centro de un agujero negro?",
                        "options": ["Una estrella", "Un planeta", "Una singularidad", "Vacío absoluto"],
                        "correct_answer": 2,
                        "explanation": "En el centro de un agujero negro existe una singularidad donde las leyes físicas conocidas colapsan."
                    }
                ]
            }
        ]
    },
    10: {
        "id": 10,
        "title": "Comprensión de Lectura 10",
        "subtitle": "Nivel Experto - Genética Molecular",
        "variants": [
            {
                "text": """La edición genética mediante CRISPR-Cas9 ha revolucionado la biotecnología permitiendo modificar secuencias de ADN con precisión sin precedentes. Este sistema, derivado de un mecanismo de defensa bacteriano, utiliza ARN guía para dirigir la enzima Cas9 a secuencias específicas donde realiza cortes. La reparación celular subsecuente puede inactivar genes o insertar nuevas secuencias. Aplicaciones terapéuticas incluyen corregir mutaciones causantes de enfermedades genéticas como anemia falciforme y distrofia muscular. La edición germinal, modificando embriones, genera controversia ética por sus implicaciones heredables. La epigenética revela que factores ambientales pueden modificar la expresión génica sin alterar la secuencia de ADN, mediante metilación y modificaciones de histonas. Estos mecanismos explican cómo gemelos idénticos pueden desarrollar fenotipos diferentes. El futuro de la medicina personalizada depende de integrar genómica, epigenómica y datos clínicos.""",
                "questions": [
                    {
                        "question": "¿De dónde deriva el sistema CRISPR-Cas9?",
                        "options": ["De virus", "De un mecanismo de defensa bacteriano", "De células humanas", "De plantas"],
                        "correct_answer": 1,
                        "explanation": "CRISPR-Cas9 deriva de un mecanismo de defensa bacteriano contra virus."
                    },
                    {
                        "question": "¿Por qué genera controversia la edición germinal?",
                        "options": ["Es muy costosa", "Sus modificaciones son heredables", "No funciona", "Es dolorosa"],
                        "correct_answer": 1,
                        "explanation": "La edición germinal genera controversia porque las modificaciones son heredables y afectan a futuras generaciones."
                    },
                    {
                        "question": "¿Qué explica la epigenética sobre gemelos idénticos?",
                        "options": ["Por qué son iguales", "Por qué pueden desarrollar fenotipos diferentes", "Por qué comparten ADN", "Por qué nacen juntos"],
                        "correct_answer": 1,
                        "explanation": "La epigenética explica cómo factores ambientales pueden hacer que gemelos idénticos desarrollen fenotipos diferentes sin cambiar su ADN."
                    }
                ]
            }
        ]
    }
}

# Speed reading lessons
VELOCIDAD_LESSONS = {
    1: {
        "id": 1,
        "title": "Velocidad de Lectura 1",
        "subtitle": "100 palabras por minuto",
        "speed_wpm": 100,
        "variants": [
            {
                "text": """Los animales domésticos son parte importante de nuestras vidas. Los perros son conocidos por su lealtad y compañía. Los gatos son independientes pero cariñosos. Ambos necesitan cuidados, alimentación adecuada y visitas regulares al veterinario. Tener una mascota implica responsabilidad, pero también trae alegría y beneficios para la salud mental."""
            }
        ]
    },
    2: {
        "id": 2,
        "title": "Velocidad de Lectura 2",
        "subtitle": "120 palabras por minuto",
        "speed_wpm": 120,
        "variants": [
            {
                "text": """El fútbol es el deporte más popular del mundo. Se juega en equipos de once jugadores que intentan marcar goles en la portería contraria. Requiere habilidad, estrategia y trabajo en equipo. Los grandes torneos como la Copa Mundial reúnen a millones de aficionados. Muchos niños sueñan con ser futbolistas profesionales. El deporte promueve valores como la disciplina, el respeto y la perseverancia."""
            }
        ]
    },
    3: {
        "id": 3,
        "title": "Velocidad de Lectura 3",
        "subtitle": "150 palabras por minuto",
        "speed_wpm": 150,
        "variants": [
            {
                "text": """Viajar abre la mente a nuevas culturas y experiencias. Conocer diferentes países permite aprender idiomas, probar comidas exóticas y hacer amigos de todo el mundo. Cada destino ofrece paisajes únicos, desde playas paradisíacas hasta montañas imponentes. La planificación es importante: elegir fechas, reservar alojamiento y preparar un itinerario. Los viajes no solo son diversión, sino oportunidades de crecimiento personal. Las experiencias vividas durante los viajes crean recuerdos inolvidables."""
            }
        ]
    },
    4: {
        "id": 4,
        "title": "Velocidad de Lectura 4",
        "subtitle": "180 palabras por minuto",
        "speed_wpm": 180,
        "variants": [
            {
                "text": """La cocina es un arte que combina creatividad y técnica. Preparar alimentos nutritivos requiere conocer ingredientes, métodos de cocción y presentación. Las recetas tradicionales transmiten cultura de generación en generación. Cocinar en casa permite controlar la calidad de los alimentos y ahorrar dinero. Además, compartir una comida casera fortalece los lazos familiares. Experimentar con sabores y especias hace de la cocina una actividad divertida. Los grandes chefs inspiran a personas de todo el mundo a explorar nuevas técnicas culinarias."""
            }
        ]
    },
    5: {
        "id": 5,
        "title": "Velocidad de Lectura 5",
        "subtitle": "200 palabras por minuto",
        "speed_wpm": 200,
        "variants": [
            {
                "text": """La música es un lenguaje universal que trasciende fronteras culturales. Desde la música clásica hasta el rock contemporáneo, cada género tiene su audiencia y características únicas. Los instrumentos musicales producen sonidos mediante vibración, creando melodías que evocan emociones. Aprender a tocar un instrumento desarrolla disciplina, coordinación y creatividad. La música también tiene efectos terapéuticos, reduciendo el estrés y mejorando el estado de ánimo. Los conciertos en vivo ofrecen experiencias inolvidables donde artistas y público se conectan. La tecnología moderna facilita la producción y distribución musical, permitiendo que artistas independientes alcancen audiencias globales."""
            }
        ]
    },
    6: {
        "id": 6,
        "title": "Velocidad de Lectura 6",
        "subtitle": "230 palabras por minuto",
        "speed_wpm": 230,
        "variants": [
            {
                "text": """La tecnología ha transformado radicalmente nuestra forma de vivir y trabajar. Los smartphones conectan a miles de millones de personas, permitiendo comunicación instantánea a través de continentes. Internet democratiza el acceso a la información, haciendo que el conocimiento esté al alcance de todos. Las redes sociales cambian cómo nos relacionamos, creando comunidades virtuales basadas en intereses compartidos. La inteligencia artificial automatiza tareas repetitivas y ayuda en diagnósticos médicos complejos. Los vehículos eléctricos prometen un futuro más sostenible reduciendo emisiones contaminantes. La realidad virtual abre nuevas posibilidades en educación y entretenimiento. Sin embargo, estos avances también plantean desafíos como la privacidad de datos y la adicción digital."""
            }
        ]
    },
    7: {
        "id": 7,
        "title": "Velocidad de Lectura 7",
        "subtitle": "260 palabras por minuto",
        "speed_wpm": 260,
        "variants": [
            {
                "text": """El arte ha sido fundamental en la expresión humana desde tiempos prehistóricos. Las pinturas rupestres demuestran que nuestros ancestros ya sentían la necesidad de crear y comunicar visualmente. El Renacimiento marcó un período de florecimiento artístico con maestros como Leonardo da Vinci y Miguel Ángel. El impresionismo revolucionó la pintura al capturar la luz y el momento. El arte moderno desafía convenciones, explorando el surrealismo, el cubismo y la abstracción. Las instalaciones contemporáneas integran tecnología y conceptos filosóficos complejos. El arte digital abre nuevas fronteras creativas mediante herramientas computacionales. Los museos preservan obras maestras para futuras generaciones. El arte callejero democratiza la expresión artística, llevándola a espacios públicos. Coleccionar arte es tanto inversión como pasión personal."""
            }
        ]
    },
    8: {
        "id": 8,
        "title": "Velocidad de Lectura 8",
        "subtitle": "300 palabras por minuto",
        "speed_wpm": 300,
        "variants": [
            {
                "text": """La historia está llena de eventos que han moldeado el mundo actual. Las antiguas civilizaciones egipcia, griega y romana establecieron fundamentos de gobierno, arquitectura y filosofía que perduran. La Edad Media vio el surgimiento del feudalismo y las cruzadas religiosas. El Renacimiento reavivó el interés en el conocimiento clásico y el pensamiento humanista. La Revolución Industrial transformó sociedades agrícolas en economías manufactureras. Las guerras mundiales del siglo XX cambiaron geopolíticas globales y aceleraron avances tecnológicos. La Guerra Fría dividió el mundo en bloques ideológicos durante décadas. La caída del Muro de Berlín simbolizó el fin de esa era. La globalización conecta economías y culturas como nunca antes. Estudiar historia nos ayuda a entender el presente y evitar errores pasados. Los historiadores interpretan evidencias para reconstruir narrativas del pasado."""
            }
        ]
    },
    9: {
        "id": 9,
        "title": "Velocidad de Lectura 9",
        "subtitle": "350 palabras por minuto",
        "speed_wpm": 350,
        "variants": [
            {
                "text": """La ciencia es el método sistemático de adquirir conocimiento sobre el mundo natural. El método científico implica observación, formulación de hipótesis, experimentación y análisis de resultados. La física estudia las leyes fundamentales del universo, desde partículas subatómicas hasta galaxias masivas. La química investiga la composición, estructura y propiedades de la materia. La biología explora los organismos vivos y sus procesos vitales. Las matemáticas proporcionan el lenguaje para expresar relaciones cuantitativas. La astronomía amplía nuestro entendimiento del cosmos y nuestro lugar en él. Los avances científicos han erradicado enfermedades, extendido la esperanza de vida y mejorado la calidad de vida. La teoría de la relatividad de Einstein revolucionó nuestra comprensión del espacio-tiempo. La mecánica cuántica revela el comportamiento extraño del mundo subatómico. La ciencia enfrenta grandes desafíos como el cambio climático y la sostenibilidad energética. La investigación científica requiere rigor, creatividad y colaboración internacional."""
            }
        ]
    },
    10: {
        "id": 10,
        "title": "Velocidad de Lectura 10",
        "subtitle": "400 palabras por minuto",
        "speed_wpm": 400,
        "variants": [
            {
                "text": """La filosofía examina cuestiones fundamentales sobre existencia, conocimiento, valores y razón. Los filósofos presocráticos buscaron explicaciones naturales para fenómenos antes atribuidos a dioses. Sócrates revolucionó el pensamiento occidental mediante el diálogo y el cuestionamiento constante. Platón propuso un mundo de formas ideales más real que el mundo sensible. Aristóteles sistematizó el conocimiento en lógica, ética, política y metafísica. Los estoicos enseñaron aceptación del destino y control de las emociones. El racionalismo de Descartes comenzó con la duda metódica. El empirismo de Locke afirmó que el conocimiento deriva de la experiencia. Kant intentó sintetizar racionalismo y empirismo mediante categorías a priori. Nietzsche proclamó la muerte de Dios y el surgimiento del superhombre. El existencialismo de Sartre enfatiza la libertad y responsabilidad individual. La filosofía analítica contemporánea se centra en el lenguaje y la lógica. Las tradiciones orientales como el budismo y el taoísmo ofrecen perspectivas alternativas sobre la realidad y el ser."""
            }
        ]
    }
}

# Mixed lessons combining speed reading with summary analysis and comprehension questions
MIXTAS_LESSONS = {
    1: {
        "id": 1,
        "title": "Lección Mixta 1",
        "subtitle": "Exploración Espacial",
        "texts": [
            {
                "type": "speed",
                "wpm": 150,
                "text": "La exploración espacial ha transformado radicalmente nuestra comprensión del universo. Desde que Yuri Gagarin se convirtió en el primer humano en orbitar la Tierra en 1961, la humanidad ha logrado hazañas extraordinarias. Las misiones Apolo llevaron astronautas a la Luna, donde dejaron huellas que permanecerán durante millones de años en ausencia de erosión atmosférica. Los rovers marcianos como Curiosity y Perseverance han analizado el suelo marciano, descubriendo minerales y compuestos orgánicos que sugieren que Marte pudo haber albergado vida microbiana en el pasado. Las sondas Voyager, lanzadas en 1977, ahora viajan por el espacio interestelar llevando un disco de oro con saludos de la humanidad. Los telescopios espaciales como el Hubble y el James Webb nos permiten observar galaxias lejanas, revelando los secretos del origen del cosmos."
            },
            {
                "type": "comprehension",
                "text": "La Estación Espacial Internacional (EEI) es un laboratorio orbital habitado permanentemente desde el año 2000. Orbita la Tierra a una altitud de aproximadamente 400 kilómetros, completando una vuelta cada 90 minutos. La estación es un proyecto colaborativo que involucra a Estados Unidos, Rusia, Europa, Japón y Canadá. Los astronautas realizan experimentos científicos en microgravedad que son imposibles en la Tierra, estudiando desde el comportamiento de materiales hasta los efectos del espacio en el cuerpo humano. La EEI también sirve como plataforma de pruebas para tecnologías que serán necesarias en futuras misiones tripuladas a Marte. Los resultados de estos experimentos tienen aplicaciones prácticas en medicina, agricultura y manufactura.",
                "questions": [
                    {
                        "question": "¿A qué altitud orbita la Estación Espacial Internacional?",
                        "options": ["200 kilómetros", "400 kilómetros", "600 kilómetros", "800 kilómetros"],
                        "correct_answer": 1,
                        "explanation": "La EEI orbita a aproximadamente 400 kilómetros de altitud sobre la superficie terrestre."
                    },
                    {
                        "question": "¿Desde qué año está habitada permanentemente la EEI?",
                        "options": ["1998", "2000", "2002", "2005"],
                        "correct_answer": 1,
                        "explanation": "La Estación Espacial Internacional ha estado habitada permanentemente desde el año 2000."
                    },
                    {
                        "question": "¿Qué tipo de experimentos se realizan principalmente en la EEI?",
                        "options": ["Experimentos en gravedad normal", "Experimentos en microgravedad", "Experimentos con alta presión", "Experimentos con radiación"],
                        "correct_answer": 1,
                        "explanation": "Los astronautas realizan principalmente experimentos científicos en condiciones de microgravedad."
                    }
                ]
            },
            {
                "type": "speed",
                "wpm": 160,
                "text": "Los cohetes espaciales modernos funcionan mediante el principio de acción y reacción de Newton. Al expulsar gases a alta velocidad en una dirección, el cohete se impulsa en la dirección opuesta. Los motores de combustión química, como los que usan hidrógeno y oxígeno líquidos, generan el empuje necesario para vencer la gravedad terrestre. SpaceX ha revolucionado la industria con cohetes reutilizables que aterrizan verticalmente después del lanzamiento, reduciendo drásticamente los costos. Los propulsores iónicos, aunque generan menos empuje, son extremadamente eficientes para viajes de larga duración en el espacio profundo. La NASA está desarrollando motores nucleares térmicos que podrían reducir el tiempo de viaje a Marte de nueve meses a solo tres meses."
            },
            {
                "type": "comprehension",
                "text": "El telescopio espacial James Webb, lanzado en 2021, es el observatorio espacial más poderoso jamás construido. Situado a 1.5 millones de kilómetros de la Tierra en el punto de Lagrange L2, observa el universo en el infrarrojo, permitiéndole ver a través del polvo cósmico y detectar las primeras galaxias formadas hace más de 13 mil millones de años. Su espejo principal, de 6.5 metros de diámetro, está compuesto por 18 segmentos hexagonales de berilio recubiertos de oro. A diferencia del Hubble que orbita la Tierra, el Webb se mantiene en posición mediante pequeños ajustes de propulsores. Sus observaciones están revelando exoplanetas, nebulosas de formación estelar y los confines más remotos del cosmos observable.",
                "questions": [
                    {
                        "question": "¿A qué distancia de la Tierra se encuentra el telescopio James Webb?",
                        "options": ["400 kilómetros", "150,000 kilómetros", "1.5 millones de kilómetros", "15 millones de kilómetros"],
                        "correct_answer": 2,
                        "explanation": "El James Webb está situado a 1.5 millones de kilómetros de la Tierra en el punto de Lagrange L2."
                    },
                    {
                        "question": "¿De qué material están hechos los segmentos del espejo principal?",
                        "options": ["Aluminio", "Berilio recubierto de oro", "Vidrio especial", "Titanio"],
                        "correct_answer": 1,
                        "explanation": "Los 18 segmentos hexagonales del espejo están hechos de berilio recubierto de oro."
                    },
                    {
                        "question": "¿En qué tipo de luz observa principalmente el James Webb?",
                        "options": ["Luz visible", "Ultravioleta", "Infrarrojo", "Rayos X"],
                        "correct_answer": 2,
                        "explanation": "El James Webb observa el universo principalmente en el infrarrojo."
                    }
                ]
            },
            {
                "type": "speed",
                "wpm": 170,
                "text": "La búsqueda de vida extraterrestre se ha intensificado en las últimas décadas. El programa SETI (Search for Extraterrestrial Intelligence) utiliza radiotelescopios gigantes para detectar señales artificiales provenientes de civilizaciones alienígenas. Las lunas Europa de Júpiter y Encélado de Saturno poseen océanos subterráneos que podrían albergar vida microbiana. Los científicos buscan biosignaturas en las atmósferas de exoplanetas: la presencia simultánea de oxígeno, metano y agua podría indicar actividad biológica. El descubrimiento de extremófilos en la Tierra, organismos que sobreviven en condiciones extremas de temperatura, presión y acidez, ha ampliado nuestra comprensión de dónde podría existir vida en el universo."
            },
            {
                "type": "comprehension",
                "text": "Los agujeros negros son regiones del espacio donde la gravedad es tan intensa que ni siquiera la luz puede escapar. Se forman cuando estrellas masivas, al menos 20 veces la masa del Sol, colapsan al final de su vida. En el centro existe una singularidad donde las leyes físicas conocidas dejan de aplicarse. El horizonte de eventos marca el punto de no retorno: cualquier cosa que lo cruza queda atrapada eternamente. En 2019, el Event Horizon Telescope capturó la primera imagen de un agujero negro supermasivo en la galaxia M87, con una masa de 6.5 mil millones de soles. Los agujeros negros supermasivos existen en el centro de la mayoría de las galaxias, incluida nuestra Vía Láctea.",
                "questions": [
                    {
                        "question": "¿Cuántas veces más masiva que el Sol debe ser una estrella para formar un agujero negro?",
                        "options": ["5 veces", "10 veces", "20 veces", "50 veces"],
                        "correct_answer": 2,
                        "explanation": "Una estrella debe tener al menos 20 veces la masa del Sol para colapsar en un agujero negro."
                    },
                    {
                        "question": "¿En qué año se capturó la primera imagen de un agujero negro?",
                        "options": ["2015", "2017", "2019", "2021"],
                        "correct_answer": 2,
                        "explanation": "En 2019, el Event Horizon Telescope capturó la primera imagen de un agujero negro."
                    },
                    {
                        "question": "¿Qué es el horizonte de eventos?",
                        "options": ["El centro del agujero negro", "El punto de no retorno", "Una estrella cercana", "Un tipo de telescopio"],
                        "correct_answer": 1,
                        "explanation": "El horizonte de eventos es el punto de no retorno alrededor de un agujero negro."
                    }
                ]
            }
        ]
    },
    2: {
        "id": 2,
        "title": "Lección Mixta 2",
        "subtitle": "Energías Renovables",
        "texts": [
            {
                "type": "speed",
                "wpm": 160,
                "text": "Las energías renovables están transformando el panorama energético mundial. La energía solar fotovoltaica ha experimentado una reducción de costos del 90% en la última década, convirtiéndose en la fuente de electricidad más barata en muchos países. Los paneles solares modernos pueden convertir hasta el 22% de la luz solar en electricidad, y nuevas tecnologías prometen alcanzar eficiencias superiores al 30%. La energía eólica, tanto terrestre como marina, aprovecha corrientes de aire para generar electricidad limpia. Los parques eólicos marinos tienen la ventaja de vientos más fuertes y constantes, además de ocupar espacio que no compite con otros usos del suelo. El hidrógeno verde, producido mediante electrólisis del agua con electricidad renovable, se perfila como combustible del futuro para sectores difíciles de descarbonizar como la aviación y la industria pesada."
            },
            {
                "type": "comprehension",
                "text": "Las baterías de almacenamiento energético son cruciales para la transición hacia energías renovables. Como el sol no brilla de noche y el viento no sopla constantemente, necesitamos sistemas que almacenen energía cuando hay exceso de producción y la liberen cuando hay demanda. Las baterías de ión-litio, similares a las de los vehículos eléctricos, dominan actualmente el mercado de almacenamiento a gran escala. Sin embargo, tecnologías emergentes como las baterías de flujo, que pueden almacenar energía en tanques de electrolito líquido, ofrecen mayor duración y capacidad de escalamiento. El almacenamiento por bombeo hidráulico, que utiliza el exceso de electricidad para bombear agua a reservorios elevados, representa el 95% del almacenamiento energético mundial. Estas tecnologías son fundamentales para garantizar un suministro eléctrico estable y confiable basado 100% en renovables.",
                "questions": [
                    {
                        "question": "¿Por qué son importantes las baterías de almacenamiento para las energías renovables?",
                        "options": ["Para reducir costos", "Porque el sol y el viento no son constantes", "Para aumentar eficiencia", "Para exportar energía"],
                        "correct_answer": 1,
                        "explanation": "Las baterías son esenciales porque almacenan energía cuando hay exceso de producción para usarla cuando la demanda es alta."
                    },
                    {
                        "question": "¿Qué tipo de almacenamiento representa el 95% del almacenamiento energético mundial?",
                        "options": ["Baterías de ión-litio", "Almacenamiento por bombeo hidráulico", "Baterías de flujo", "Supercapacitores"],
                        "correct_answer": 1,
                        "explanation": "El almacenamiento por bombeo hidráulico representa el 95% del almacenamiento energético mundial."
                    },
                    {
                        "question": "¿Qué ventaja tienen las baterías de flujo?",
                        "options": ["Son más baratas", "Mayor duración y capacidad de escalamiento", "No necesitan mantenimiento", "Son más pequeñas"],
                        "correct_answer": 1,
                        "explanation": "Las baterías de flujo ofrecen mayor duración y capacidad de escalamiento comparadas con otras tecnologías."
                    }
                ]
            }
        ]
    },
    3: {
        "id": 3,
        "title": "Lección Mixta 3",
        "subtitle": "Neurociencia del Aprendizaje",
        "texts": [
            {
                "type": "speed",
                "wpm": 170,
                "text": "La neurociencia moderna ha revelado mecanismos fascinantes sobre cómo el cerebro aprende y retiene información. La neuroplasticidad, capacidad del cerebro para reorganizarse creando nuevas conexiones neuronales, persiste durante toda la vida, aunque disminuye con la edad. Cuando aprendemos algo nuevo, se forman sinapsis entre neuronas, y con la práctica repetida estas conexiones se fortalecen mediante un proceso llamado potenciación a largo plazo. El hipocampo juega un papel crucial en la formación de nuevas memorias, actuando como estación de transferencia antes de que la información se consolide en la corteza cerebral. Durante el sueño, especialmente en fase REM, el cerebro procesa y organiza las experiencias del día, fortaleciendo las conexiones importantes mientras debilita las irrelevantes. La repetición espaciada aprovecha la curva del olvido de Ebbinghaus para optimizar la retención."
            },
            {
                "type": "comprehension",
                "text": "Los neurotransmisores químicos regulan el aprendizaje y la memoria de formas específicas. La dopamina, asociada con la recompensa y la motivación, se libera cuando experimentamos algo placentero o alcanzamos una meta, reforzando el comportamiento que condujo a ese resultado. La acetilcolina es esencial para la atención y la formación de nuevas memorias, y su deficiencia está relacionada con enfermedades como el Alzheimer. El glutamato es el principal neurotransmisor excitatorio del cerebro, fundamental para la potenciación a largo plazo que subyace al aprendizaje. La norepinefrina aumenta la alerta y ayuda a consolidar memorias emocionales intensas, razón por la cual recordamos vívidamente eventos emocionalmente cargados. El equilibrio entre estos químicos determina nuestra capacidad de aprender, recordar y mantener la atención en tareas complejas.",
                "questions": [
                    {
                        "question": "¿Qué neurotransmisor está asociado con la recompensa y la motivación?",
                        "options": ["Acetilcolina", "Dopamina", "Glutamato", "Serotonina"],
                        "correct_answer": 1,
                        "explanation": "La dopamina se libera cuando experimentamos recompensas y está asociada con la motivación."
                    },
                    {
                        "question": "¿Cuál es el principal neurotransmisor excitatorio del cerebro?",
                        "options": ["GABA", "Dopamina", "Glutamato", "Acetilcolina"],
                        "correct_answer": 2,
                        "explanation": "El glutamato es el principal neurotransmisor excitatorio y es fundamental para el aprendizaje."
                    },
                    {
                        "question": "¿Qué neurotransmisor es esencial para la atención y su deficiencia se relaciona con el Alzheimer?",
                        "options": ["Acetilcolina", "Dopamina", "Norepinefrina", "Serotonina"],
                        "correct_answer": 0,
                        "explanation": "La acetilcolina es esencial para la atención y la formación de memorias, y su deficiencia está relacionada con el Alzheimer."
                    }
                ]
            }
        ]
    },
    4: {
        "id": 4,
        "title": "Lección Mixta 4",
        "subtitle": "Cambio Climático",
        "texts": [
            {
                "type": "speed",
                "wpm": 165,
                "text": "El cambio climático representa uno de los mayores desafíos que enfrenta la humanidad en el siglo XXI. Las concentraciones atmosféricas de dióxido de carbono han alcanzado niveles sin precedentes en los últimos 800,000 años, superando las 415 partes por millón. Este aumento se debe principalmente a la quema de combustibles fósiles, la deforestación y las actividades industriales. Los gases de efecto invernadero atrapan el calor en la atmósfera, elevando gradualmente las temperaturas globales. Los últimos diez años han sido los más cálidos registrados, y el ritmo del calentamiento se está acelerando. Las consecuencias incluyen el derretimiento de glaciares y casquetes polares, aumento del nivel del mar, eventos climáticos extremos más frecuentes e intensos, y alteraciones en los ecosistemas que amenazan la biodiversidad planetaria."
            },
            {
                "type": "comprehension",
                "text": "Los océanos absorben aproximadamente el 30% del dióxido de carbono atmosférico y más del 90% del exceso de calor generado por el efecto invernadero. Esta absorción tiene consecuencias significativas. El CO2 disuelto en el agua de mar forma ácido carbónico, reduciendo el pH oceánico en un proceso llamado acidificación oceánica. Desde la Revolución Industrial, el pH de los océanos ha disminuido en 0.1 unidades, lo que representa un aumento del 30% en la acidez. Esta acidificación dificulta que organismos como corales, moluscos y algunos tipos de plancton formen sus estructuras de carbonato de calcio, amenazando ecosistemas marinos enteros. El aumento de temperatura oceánica causa blanqueamiento de corales, altera corrientes marinas y reduce la capacidad del océano para absorber más CO2, creando un ciclo de retroalimentación positiva que acelera el calentamiento.",
                "questions": [
                    {
                        "question": "¿Qué porcentaje del dióxido de carbono atmosférico absorben los océanos?",
                        "options": ["10%", "30%", "50%", "70%"],
                        "correct_answer": 1,
                        "explanation": "Los océanos absorben aproximadamente el 30% del dióxido de carbono atmosférico."
                    },
                    {
                        "question": "¿En cuánto ha disminuido el pH de los océanos desde la Revolución Industrial?",
                        "options": ["0.05 unidades", "0.1 unidades", "0.2 unidades", "0.5 unidades"],
                        "correct_answer": 1,
                        "explanation": "El pH de los océanos ha disminuido en 0.1 unidades desde la Revolución Industrial."
                    },
                    {
                        "question": "¿Qué dificulta la acidificación oceánica para ciertos organismos?",
                        "options": ["La respiración", "La formación de estructuras de carbonato de calcio", "La reproducción", "La fotosíntesis"],
                        "correct_answer": 1,
                        "explanation": "La acidificación dificulta que organismos formen estructuras de carbonato de calcio necesarias para sus esqueletos y conchas."
                    }
                ]
            }
        ]
    },
    5: {
        "id": 5,
        "title": "Lección Mixta 5",
        "subtitle": "Tecnología 5G",
        "texts": [
            {
                "type": "speed",
                "wpm": 175,
                "text": "La tecnología 5G representa un salto cualitativo en las comunicaciones móviles que va mucho más allá de simplemente navegar más rápido en el celular. Con velocidades teóricas de hasta 20 gigabits por segundo, 5G es hasta 100 veces más rápido que 4G. Más importante aún, reduce la latencia a menos de un milisegundo, lo que permite comunicación prácticamente en tiempo real. Esta baja latencia es crucial para aplicaciones como vehículos autónomos, cirugías remotas y realidad virtual inmersiva. 5G también puede conectar hasta un millón de dispositivos por kilómetro cuadrado, facilitando el Internet de las Cosas a escala masiva. Las ciudades inteligentes utilizarán 5G para coordinar semáforos, gestionar energía y optimizar servicios públicos. La manufactura se beneficiará con fábricas completamente automatizadas donde robots y sistemas se comunican instantáneamente."
            },
            {
                "type": "comprehension",
                "text": "La arquitectura de 5G difiere significativamente de generaciones anteriores. Utiliza ondas milimétricas de alta frecuencia (24-100 GHz) que pueden transportar más datos pero tienen menor alcance y penetración en edificios. Para compensar, se despliegan pequeñas antenas cada pocos cientos de metros en lugar de grandes torres celulares distantes. 5G también implementa 'network slicing', dividiendo la red física en múltiples redes virtuales optimizadas para diferentes usos: una porción con ultra baja latencia para aplicaciones críticas, otra con gran ancho de banda para streaming de video, y otra para dispositivos IoT de bajo consumo. La computación de borde (edge computing) procesa datos cerca del usuario en lugar de enviarlos a centros de datos distantes, reduciendo aún más la latencia. Estas innovaciones permitirán aplicaciones antes imposibles y transformarán industrias enteras.",
                "questions": [
                    {
                        "question": "¿Qué rango de frecuencias utilizan las ondas milimétricas de 5G?",
                        "options": ["1-10 GHz", "10-20 GHz", "24-100 GHz", "100-200 GHz"],
                        "correct_answer": 2,
                        "explanation": "Las ondas milimétricas de 5G operan en el rango de 24-100 GHz de alta frecuencia."
                    },
                    {
                        "question": "¿Qué es 'network slicing' en 5G?",
                        "options": ["Dividir la señal en partes", "Dividir la red física en múltiples redes virtuales", "Cortar conexiones lentas", "Reducir el ancho de banda"],
                        "correct_answer": 1,
                        "explanation": "Network slicing divide la red física en múltiples redes virtuales optimizadas para diferentes usos específicos."
                    },
                    {
                        "question": "¿Dónde procesa datos la computación de borde (edge computing)?",
                        "options": ["En la nube", "En centros de datos distantes", "Cerca del usuario", "En el dispositivo móvil"],
                        "correct_answer": 2,
                        "explanation": "La computación de borde procesa datos cerca del usuario para reducir la latencia."
                    }
                ]
            }
        ]
    },
    6: {
        "id": 6,
        "title": "Lección Mixta 6",
        "subtitle": "Inteligencia Artificial",
        "texts": [
            {
                "type": "speed",
                "wpm": 180,
                "text": "La inteligencia artificial está transformando industrias enteras mediante algoritmos que aprenden de datos. El aprendizaje profundo (deep learning) utiliza redes neuronales artificiales con múltiples capas para identificar patrones complejos en imágenes, voz y texto. Estas redes se inspiran en el funcionamiento del cerebro humano, aunque de forma muy simplificada. Las redes convolucionales son especialmente efectivas para visión por computadora, permitiendo que sistemas identifiquen objetos, rostros y escenas con precisión sobrehumana. Las redes recurrentes procesan secuencias de datos como lenguaje y series temporales. Los transformers, arquitectura detrás de modelos como GPT, revolucionaron el procesamiento de lenguaje natural mediante mecanismos de atención que capturan relaciones entre palabras distantes. La IA generativa puede crear imágenes, música y texto realistas a partir de descripciones."
            },
            {
                "type": "comprehension",
                "text": "El aprendizaje por refuerzo es una rama de la IA donde agentes aprenden a tomar decisiones mediante ensayo y error, recibiendo recompensas o penalizaciones según sus acciones. Este enfoque ha logrado victorias impresionantes: DeepMind's AlphaGo derrotó al campeón mundial de Go en 2016, un juego considerado más complejo que el ajedrez. AlphaZero aprendió a dominar ajedrez, shogi y Go sin conocimiento previo, solo jugando contra sí mismo. En aplicaciones prácticas, el aprendizaje por refuerzo optimiza el consumo energético en centros de datos de Google, reduciendo costos de enfriamiento en un 40%. Se utiliza en robótica para que robots aprendan a caminar y manipular objetos. Sin embargo, entrenar estos sistemas requiere miles de millones de simulaciones y enorme poder computacional. Los investigadores trabajan en hacer el aprendizaje más eficiente y transferible a nuevas situaciones.",
                "questions": [
                    {
                        "question": "¿Qué sistema de DeepMind derrotó al campeón mundial de Go?",
                        "options": ["DeepBlue", "AlphaGo", "Watson", "AlphaZero"],
                        "correct_answer": 1,
                        "explanation": "AlphaGo de DeepMind derrotó al campeón mundial de Go en 2016."
                    },
                    {
                        "question": "¿En cuánto redujo el aprendizaje por refuerzo los costos de enfriamiento en centros de datos de Google?",
                        "options": ["20%", "30%", "40%", "50%"],
                        "correct_answer": 2,
                        "explanation": "El aprendizaje por refuerzo redujo los costos de enfriamiento en centros de datos de Google en un 40%."
                    },
                    {
                        "question": "¿Cómo aprenden los agentes en el aprendizaje por refuerzo?",
                        "options": ["Leyendo manuales", "Mediante ensayo y error con recompensas y penalizaciones", "Copiando humanos", "Siguiendo reglas programadas"],
                        "correct_answer": 1,
                        "explanation": "Los agentes aprenden mediante ensayo y error, recibiendo recompensas o penalizaciones según sus acciones."
                    }
                ]
            }
        ]
    },
    7: {
        "id": 7,
        "title": "Lección Mixta 7",
        "subtitle": "Biotecnología Moderna",
        "texts": [
            {
                "type": "speed",
                "wpm": 185,
                "text": "La biotecnología moderna combina biología molecular, ingeniería genética y tecnología de la información para desarrollar soluciones innovadoras. La edición genética CRISPR-Cas9 permite modificar ADN con precisión sin precedentes, cortando secuencias específicas y reemplazándolas por otras. Esta tecnología deriva de un sistema de defensa bacteriano contra virus. Las aplicaciones terapéuticas incluyen corregir mutaciones causantes de enfermedades hereditarias como anemia falciforme y distrofia muscular. En agricultura, CRISPR crea cultivos más resistentes a plagas, sequías y enfermedades sin introducir genes extraños. La biología sintética diseña circuitos genéticos que programan células para producir medicamentos, biocombustibles y materiales biodegradables. Bacterias modificadas producen insulina humana, salvando millones de vidas. Las células madre pluripotentes pueden diferenciarse en cualquier tipo celular, prometiendo regenerar tejidos dañados."
            },
            {
                "type": "comprehension",
                "text": "La medicina de precisión personaliza tratamientos basándose en el perfil genético, estilo de vida y ambiente del paciente. La secuenciación del genoma humano, que costaba miles de millones de dólares en 2003, ahora cuesta menos de mil dólares y toma solo horas. Esta información revela predisposiciones genéticas a enfermedades, permitiendo intervenciones preventivas. En oncología, analizar las mutaciones específicas de un tumor permite seleccionar terapias dirigidas más efectivas y con menos efectos secundarios que la quimioterapia tradicional. La farmacogenómica estudia cómo los genes afectan la respuesta a medicamentos, evitando prescripciones ineficaces o peligrosas. Los gemelos digitales, modelos computacionales de pacientes individuales, simulan cómo responderán a diferentes tratamientos antes de administrarlos. Estas tecnologías prometen transformar la medicina de un enfoque 'talla única' a tratamientos verdaderamente individualizados.",
                "questions": [
                    {
                        "question": "¿Cuánto costaba secuenciar un genoma humano en 2003 comparado con ahora?",
                        "options": ["Miles de dólares entonces, cientos ahora", "Miles de millones entonces, menos de mil ahora", "Millones entonces, miles ahora", "No ha cambiado"],
                        "correct_answer": 1,
                        "explanation": "En 2003 costaba miles de millones de dólares, ahora cuesta menos de mil dólares."
                    },
                    {
                        "question": "¿Qué estudia la farmacogenómica?",
                        "options": ["Nuevos medicamentos", "Cómo los genes afectan la respuesta a medicamentos", "Efectos secundarios", "Costos de medicamentos"],
                        "correct_answer": 1,
                        "explanation": "La farmacogenómica estudia cómo los genes de una persona afectan su respuesta a diferentes medicamentos."
                    },
                    {
                        "question": "¿Qué son los gemelos digitales en medicina?",
                        "options": ["Clones humanos", "Modelos computacionales de pacientes individuales", "Bases de datos genéticas", "Robots médicos"],
                        "correct_answer": 1,
                        "explanation": "Los gemelos digitales son modelos computacionales de pacientes que simulan respuestas a tratamientos."
                    }
                ]
            }
        ]
    },
    8: {
        "id": 8,
        "title": "Lección Mixta 8",
        "subtitle": "Ciberseguridad",
        "texts": [
            {
                "type": "speed",
                "wpm": 190,
                "text": "La ciberseguridad protege sistemas, redes y datos de ataques digitales maliciosos. El panorama de amenazas evoluciona constantemente con nuevas técnicas de ataque. El ransomware cifra archivos de víctimas exigiendo rescate para restaurar el acceso, causando pérdidas de miles de millones anuales. Los ataques de phishing engañan a usuarios para que revelen credenciales o instalen malware mediante correos o sitios web falsos convincentes. Las botnets, redes de dispositivos infectados controlados remotamente, lanzan ataques distribuidos de denegación de servicio (DDoS) que saturan servidores legítimos. Las vulnerabilidades de día cero explotan fallos de software antes de que sean conocidos y parcheados. Los ataques a la cadena de suministro comprometen software legítimo para distribuir malware a miles de organizaciones simultáneamente. La ingeniería social manipula psicología humana para eludir controles técnicos."
            },
            {
                "type": "comprehension",
                "text": "La criptografía moderna protege información mediante algoritmos matemáticos complejos. El cifrado simétrico usa la misma clave para cifrar y descifrar datos, siendo rápido pero requiriendo compartir secretos de forma segura. El cifrado asimétrico utiliza pares de claves pública-privada: la clave pública cifra, la privada descifra. Esto permite comunicación segura sin intercambio previo de secretos. HTTPS usa este sistema para proteger navegación web. Las funciones hash criptográficas convierten datos de cualquier tamaño en resúmenes de longitud fija, útiles para verificar integridad y almacenar contraseñas. La autenticación multifactor combina algo que sabes (contraseña), algo que tienes (teléfono) y algo que eres (huella) para seguridad robusta. Las VPN cifran todo el tráfico de internet creando túneles seguros. La computación cuántica amenaza criptografía actual, motivando desarrollo de algoritmos resistentes a computadoras cuánticas.",
                "questions": [
                    {
                        "question": "¿Qué tipo de cifrado usa la misma clave para cifrar y descifrar?",
                        "options": ["Cifrado asimétrico", "Cifrado simétrico", "Cifrado hash", "Cifrado cuántico"],
                        "correct_answer": 1,
                        "explanation": "El cifrado simétrico usa la misma clave para cifrar y descifrar datos."
                    },
                    {
                        "question": "¿Qué combina la autenticación multifactor?",
                        "options": ["Solo contraseñas", "Algo que sabes, tienes y eres", "Múltiples contraseñas", "Varios dispositivos"],
                        "correct_answer": 1,
                        "explanation": "La autenticación multifactor combina algo que sabes, algo que tienes y algo que eres para mayor seguridad."
                    },
                    {
                        "question": "¿Qué protocolo usa cifrado asimétrico para proteger la navegación web?",
                        "options": ["FTP", "HTTP", "HTTPS", "SMTP"],
                        "correct_answer": 2,
                        "explanation": "HTTPS usa cifrado asimétrico para proteger la comunicación en la navegación web."
                    }
                ]
            }
        ]
    },
    9: {
        "id": 9,
        "title": "Lección Mixta 9",
        "subtitle": "Economía Digital",
        "texts": [
            {
                "type": "speed",
                "wpm": 195,
                "text": "La economía digital transforma modelos de negocio tradicionales mediante tecnologías de información. Las plataformas digitales conectan compradores y vendedores creando mercados eficientes con efectos de red: cada usuario adicional aumenta el valor para todos. Amazon, Uber y Airbnb ejemplifican este modelo, intermediando transacciones a escala global. El comercio electrónico elimina barreras geográficas permitiendo que pequeños negocios alcancen mercados internacionales. La economía colaborativa permite compartir recursos infrautilizados como vehículos y viviendas. Los datos se han convertido en activo económico valioso: empresas los recopilan, analizan y monetizan para publicidad dirigida y mejora de productos. La automatización impulsada por IA aumenta productividad pero genera preocupaciones sobre desplazamiento laboral. Las criptomonedas y blockchain prometen descentralizar finanzas eliminando intermediarios tradicionales."
            },
            {
                "type": "comprehension",
                "text": "El trabajo remoto, acelerado por la pandemia COVID-19, redefine relaciones laborales. Las tecnologías de videoconferencia y colaboración en la nube permiten equipos distribuidos globalmente. Esto ofrece ventajas: acceso a talento mundial, reducción de costos de oficina y mejor equilibrio vida-trabajo. Sin embargo, presenta desafíos: coordinación entre zonas horarias, mantenimiento de cultura corporativa y riesgos de aislamiento social. La economía gig, donde trabajadores independientes realizan tareas temporales vía plataformas digitales, ofrece flexibilidad pero carece de beneficios laborales tradicionales como seguro médico y pensiones. Los gobiernos debaten cómo regular estas nuevas formas de trabajo para proteger trabajadores sin sofocar innovación. La brecha digital excluye a quienes carecen de acceso a internet y habilidades digitales, exacerbando desigualdades existentes. Invertir en infraestructura digital y educación es crucial para inclusión económica.",
                "questions": [
                    {
                        "question": "¿Qué evento aceleró significativamente el trabajo remoto?",
                        "options": ["La crisis financiera de 2008", "La pandemia COVID-19", "La invención de Zoom", "La crisis energética"],
                        "correct_answer": 1,
                        "explanation": "La pandemia COVID-19 aceleró masivamente la adopción del trabajo remoto en todo el mundo."
                    },
                    {
                        "question": "¿Qué caracteriza a la economía gig?",
                        "options": ["Empleos permanentes", "Trabajadores independientes con tareas temporales vía plataformas", "Trabajo en fábricas", "Empleos gubernamentales"],
                        "correct_answer": 1,
                        "explanation": "La economía gig se caracteriza por trabajadores independientes que realizan tareas temporales a través de plataformas digitales."
                    },
                    {
                        "question": "¿Qué problema exacerba la brecha digital?",
                        "options": ["La innovación tecnológica", "Las desigualdades existentes", "El crecimiento económico", "La globalización"],
                        "correct_answer": 1,
                        "explanation": "La brecha digital excluye a personas sin acceso a internet y habilidades digitales, exacerbando desigualdades existentes."
                    }
                ]
            }
        ]
    },
    10: {
        "id": 10,
        "title": "Lección Mixta 10",
        "subtitle": "Psicología del Comportamiento",
        "texts": [
            {
                "type": "speed",
                "wpm": 200,
                "text": "La psicología del comportamiento estudia cómo factores internos y externos influyen en nuestras acciones. Los sesgos cognitivos son atajos mentales sistemáticos que a veces conducen a juicios irracionales. El sesgo de confirmación nos hace buscar información que confirme creencias preexistentes ignorando evidencia contradictoria. El efecto de anclaje hace que la primera información recibida influya desproporcionadamente en decisiones posteriores. La aversión a la pérdida significa que el dolor de perder es psicológicamente más intenso que el placer de ganar una cantidad equivalente. El efecto de dotación nos hace valorar más lo que ya poseemos. Estos sesgos evolucionaron como mecanismos adaptativos pero pueden ser explotados en marketing y política. Reconocerlos ayuda a tomar decisiones más racionales. La economía del comportamiento aplica estos conocimientos para diseñar políticas públicas más efectivas."
            },
            {
                "type": "comprehension",
                "text": "Los hábitos son comportamientos automáticos desencadenados por señales contextuales, ejecutados sin deliberación consciente. Investigaciones muestran que aproximadamente el 40% de nuestras acciones diarias son hábitos, no decisiones conscientes. Los hábitos se forman mediante un bucle: señal, rutina y recompensa. La señal desencadena el comportamiento automático, la rutina es el comportamiento mismo, y la recompensa refuerza el circuito neural. Para cambiar hábitos, es más efectivo mantener la señal y recompensa mientras se modifica la rutina. El ambiente físico influye poderosamente: diseñar entornos que faciliten comportamientos deseados y dificulten los indeseados es más efectivo que depender solo de fuerza de voluntad. Las aplicaciones de seguimiento de hábitos funcionan haciendo visible el progreso, aprovechando nuestra motivación por rachas de cumplimiento. Formar hábitos nuevos requiere aproximadamente 66 días de repetición consistente según estudios.",
                "questions": [
                    {
                        "question": "¿Qué porcentaje aproximado de nuestras acciones diarias son hábitos?",
                        "options": ["20%", "40%", "60%", "80%"],
                        "correct_answer": 1,
                        "explanation": "Aproximadamente el 40% de nuestras acciones diarias son hábitos, no decisiones conscientes."
                    },
                    {
                        "question": "¿Cuáles son las tres partes del bucle de hábitos?",
                        "options": ["Inicio, medio, fin", "Señal, rutina, recompensa", "Pensamiento, acción, resultado", "Motivación, ejecución, reflexión"],
                        "correct_answer": 1,
                        "explanation": "El bucle de hábitos consiste en señal (desencadenante), rutina (comportamiento) y recompensa (refuerzo)."
                    },
                    {
                        "question": "¿Cuántos días aproximadamente se necesitan para formar un hábito nuevo?",
                        "options": ["21 días", "30 días", "66 días", "90 días"],
                        "correct_answer": 2,
                        "explanation": "Estudios sugieren que formar hábitos nuevos requiere aproximadamente 66 días de repetición consistente."
                    }
                ]
            }
        ]
    }
}


def get_random_lesson_variant(lessons_dict, lesson_id):
    """Get a random text variant for a lesson"""
    if lesson_id in lessons_dict:
        lesson = lessons_dict[lesson_id]
        if 'variants' in lesson:
            variant = random.choice(lesson['variants'])
            # Create lesson data with the selected variant
            lesson_data = {
                'id': lesson['id'],
                'title': lesson['title'],
                'subtitle': lesson['subtitle'],
                'text': variant['text']
            }

            # Add questions if they exist (for comprehension lessons)
            if 'questions' in variant:
                lesson_data['questions'] = variant['questions']

            # Add speed data if it exists (for speed reading lessons)
            if 'speed_wpm' in lesson:
                lesson_data['words_per_minute'] = lesson['speed_wpm']
                # Calculate word count from text
                words = variant['text'].strip().split()
                lesson_data['word_count'] = len(words)

            return lesson_data
    return None

@app.route('/')
def index():
    """Main page with navigation options"""
    return render_template('index.html')

@app.route('/lecciones')
def lecciones():
    """Lessons overview page"""
    # Get basic lesson info without variants for display
    comprension_lessons = []
    for i in range(1, 11):  # Now we have 10 comprehension lessons
        if i in COMPRENSION_LESSONS:
            lesson = COMPRENSION_LESSONS[i]
            comprension_lessons.append({
                'id': lesson['id'],
                'title': lesson['title'],
                'subtitle': lesson['subtitle']
            })

    velocidad_lessons = []
    for i in range(1, 11):  # 10 speed reading lessons (assuming we want 10, though only 1 is defined)
        if i in VELOCIDAD_LESSONS:
            lesson = VELOCIDAD_LESSONS[i]
            velocidad_lessons.append({
                'id': lesson['id'],
                'title': lesson['title'],
                'subtitle': lesson['subtitle'],
                'speed_wpm': lesson['speed_wpm']
            })

    mixtas_lessons = []
    for i in range(1, 11):  # Now we have 10 mixed lessons
        if i in MIXTAS_LESSONS:
            lesson = MIXTAS_LESSONS[i]
            mixtas_lessons.append({
                'id': lesson['id'],
                'title': lesson['title'],
                'subtitle': lesson['subtitle']
            })

    return render_template('lecciones.html', 
                         comprension_lessons=comprension_lessons, 
                         velocidad_lessons=velocidad_lessons,
                         mixtas_lessons=mixtas_lessons)

@app.route('/comprension/<int:lesson_id>')
def comprension_lesson(lesson_id):
    """Individual comprehension lesson with randomized text"""
    lesson = get_random_lesson_variant(COMPRENSION_LESSONS, lesson_id)
    if lesson:
        # Convert lesson data to JSON for JavaScript
        lesson_json = json.dumps(lesson)
        return render_template('comprension_lesson.html', lesson=lesson, lesson_json=lesson_json)
    return "Lección no encontrada", 404

@app.route('/velocidad/<int:lesson_id>')
def velocidad_lesson(lesson_id):
    """Individual speed reading lesson with randomized text"""
    lesson = get_random_lesson_variant(VELOCIDAD_LESSONS, lesson_id)
    if lesson:
        # Convert lesson data to JSON for JavaScript
        lesson_json = json.dumps(lesson)
        return render_template('velocidad_lesson.html', lesson=lesson, lesson_json=lesson_json)
    return "Lección no encontrada", 404

@app.route('/mixta/<int:lesson_id>')
def mixta_lesson(lesson_id):
    """Individual mixed lesson combining speed reading and comprehension (4 texts alternating)"""
    if lesson_id in MIXTAS_LESSONS:
        lesson = MIXTAS_LESSONS[lesson_id]
        lesson_json = json.dumps(lesson)
        return render_template('mixta_lesson.html', lesson=lesson, lesson_json=lesson_json)
    return "Lección no encontrada", 404

@app.route('/bibliografias')
def bibliografias():
    """Bibliography and resources page"""
    return render_template('bibliografias.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
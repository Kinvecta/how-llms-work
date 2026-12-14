# Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers

**Edición en español (México)** · un curso gratuito en video de Kinvecta · [English README](../README.md)

> [!NOTE]
> **Ya hay videos en español del tráiler y de los episodios 1 al 6.** Los episodios 7 al 10 ya tienen su edición en español (página, notebook, hoja de ejercicios, resumen, informe de investigación y playground); sus videos en español llegan pronto, y mientras tanto la tabla enlaza los videos en inglés. Los episodios 11 al 13 existen por ahora solo en inglés: abajo tienes sus enlaces. Los notebooks y los informes de investigación de los episodios 1 al 6, y las diapositivas de todos los episodios, están en inglés; las páginas y las transcripciones de los episodios 1 al 10 y el [glosario](glosario.md) sí están en español. Para enterarte de lo que sigue, suscríbete o síguenos en YouTube: [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug).

## ¿Qué es este curso?

*Cómo funcionan los modelos de lenguaje grandes: de las matemáticas a los transformers* es un curso gratuito en video que abre la caja negra y construye un modelo de lenguaje grande (LLM) desde las matemáticas, una idea a la vez. Son 35 episodios en seis partes: desde "¿qué es un LLM?", pasando por vectores, probabilidad y cálculo, hasta las redes neuronales, la atención, un GPT diminuto y cómo se entrenan, se escalan y se evalúan los modelos reales.

- **Primero, en palabras sencillas**, con una imagen que ya conoces; después un **Laboratorio de matemáticas** con la deducción completa para quien la quiera.
- **Un notebook, o cuaderno, complementario por episodio** que reproduce cada número que ves en pantalla, con un `assert` en cada uno, y que corre en Colab sin instalar nada.
- **Un informe de investigación con fuentes** para cada afirmación, y un [glosario](glosario.md) con los términos clave, cada uno fijado una sola vez para toda la serie.
- **Una oración que nos acompaña** en todo el curso: "The cat sat on the mat because it was tired." ("El gato se sentó en el tapete porque estaba cansado."). En los ejemplos de juguete en español usamos gato, tapete y cansado; cuando el video muestra lo que mide un modelo real (GPT-2 small), las palabras se quedan en inglés, entre comillas y con su explicación en español.

## ¿Para quién es?

Para cualquier persona que quiera entender los LLM más allá de las palabras de moda. Con el álgebra de la preparatoria alcanza para empezar: los vectores, las matrices, la probabilidad, los logaritmos y las derivadas se construyen cada uno en su propio episodio, antes de que algo los use. No necesitas GPU ni cuenta de paga; todos los notebooks corren en una CPU.

## Empieza aquí

1. **Mira.** Empieza con el [tráiler](https://youtu.be/k53jY7kW7eA) (3:55) y sigue con el [episodio 1](https://youtu.be/bCpj4ApGjfk) (14:01). Después ve en orden.
2. **Corre** (1 minuto, sin instalar). Abre el [notebook del episodio 1](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb) en [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb) y mira cómo GPT-2 small reproduce cada número del video.
3. **Lee.** Cada página de episodio trae los capítulos, los términos clave, los ejemplos resueltos a mano y preguntas con respuestas. Empieza por la [página del episodio 1](Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/).

## Los videos en español

| # | Episodio | Duración | Video | Página del episodio | Notebook |
|:--:|---|:--:|---|---|---|
| 0 | Tráiler de la serie animada | 3:55 | [Ver en YouTube](https://youtu.be/k53jY7kW7eA) | | |
| 1 | Qué es realmente un LLM | 14:01 | [Ver en YouTube](https://youtu.be/bCpj4ApGjfk) | [Página](Episodio%2001%20-%20Qu%C3%A9%20es%20realmente%20un%20LLM/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb) · [archivo](../Episode%2001%20-%20What%20an%20LLM%20Really%20Is/notebook.ipynb) |
| 2 | Vectores: cómo decide un modelo que dos palabras se parecen | 14:55 | [Ver en YouTube](https://youtu.be/-x8oTuH07MQ) | [Página](Episodio%2002%20-%20Vectores%20-%20c%C3%B3mo%20decide%20un%20modelo%20que%20dos%20palabras%20se%20parecen/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb) · [archivo](../Episode%2002%20-%20Numbers%20as%20Geometry%20Vectors/notebook.ipynb) |
| 3 | Matrices como máquinas | 18:21 | [Ver en YouTube](https://youtu.be/xzxNgb1iA9s) | [Página](Episodio%2003%20-%20Matrices%20como%20m%C3%A1quinas/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb) · [archivo](../Episode%2003%20-%20Matrices%20as%20Machines/notebook.ipynb) |
| 4 | Probabilidad, entropía y perplejidad, resueltas a mano | 21:44 | [Ver en YouTube](https://youtu.be/eG2uJ_21SJU) | [Página](Episodio%2004%20-%20Probabilidad%2C%20entrop%C3%ADa%20y%20perplejidad%2C%20resueltas%20a%20mano/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/notebook.ipynb) · [archivo](../Episode%2004%20-%20Probability%20Entropy%20and%20Perplexity/notebook.ipynb) |
| 5 | Derivadas y la regla de la cadena, a mano | 14:43 | [Ver en YouTube](https://youtu.be/_1gPsO11-Ek) | [Página](Episodio%2005%20-%20Derivadas%20y%20la%20regla%20de%20la%20cadena%2C%20a%20mano/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) · [archivo](../Episode%2005%20-%20Derivatives%20and%20the%20Chain%20Rule/notebook.ipynb) |
| 6 | El gradiente y el paso, a mano | 13:31 | [Ver en YouTube](https://youtu.be/SQzDj2jtptc) | [Página](Episodio%2006%20-%20El%20gradiente%20y%20el%20paso%2C%20a%20mano/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb) · [archivo](../Episode%2006%20-%20The%20Gradient%20and%20the%20Step/notebook.ipynb) |
| 7 | La pérdida, a mano | 11:21 (video en inglés) | [Ver en YouTube (en inglés)](https://youtu.be/ia7aFhn_20k) | [Página](Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/notebook.ipynb) |
| 8 | Máxima verosimilitud | 10:36 (video en inglés) | [Ver en YouTube (en inglés)](https://youtu.be/u1bSbpKfF6g) | [Página](Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2008%20-%20M%C3%A1xima%20verosimilitud/notebook.ipynb) |
| 9 | Descenso de gradiente, 1 de 2 | 16:44 (video en inglés) | [Ver en YouTube (en inglés)](https://youtu.be/9H0EDfR4wFo) | [Página](Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2009%20-%20Descenso%20de%20gradiente%2C%201%20de%202/notebook.ipynb) |
| 10 | Descenso de gradiente, 2 de 2 | 17:47 (video en inglés) | [Ver en YouTube (en inglés)](https://youtu.be/775cpR2pelw) | [Página](Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/es/Episodio%2010%20-%20Descenso%20de%20gradiente%2C%202%20de%202/notebook.ipynb) |

Todos están en el mismo canal de Kinvecta, en la [lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug). Cada página de episodio trae también la transcripción en español y enlaces a las diapositivas y al informe de investigación, que están en inglés.

## Los episodios 11 al 13: por ahora solo en inglés

Estos episodios ya están publicados, pero todavía no tienen versión en español: los videos, las páginas y los notebooks están en inglés. (Los episodios 7 al 10 ya están arriba, en su edición en español.) Debajo de cada título en inglés va su traducción, solo como referencia. Cuando salga la versión en español de un episodio, esta tabla se actualiza.

| # | Episodio (en inglés) | Duración | Video (inglés) | Página (inglés) | Notebook (inglés) |
|:--:|---|:--:|---|---|---|
| 11 | Where Gradient Descent Gets Stuck<br><sub>Dónde se atora el descenso de gradiente</sub> | 21:52 | [Watch](https://youtu.be/eEh0VeqEbX4) | [Page](../Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2011%20-%20Where%20Gradient%20Descent%20Gets%20Stuck/notebook.ipynb) |
| 12 | Momentum, by Hand<br><sub>Momentum, a mano</sub> | 20:04 | [Watch](https://youtu.be/NdmZ15SWEsU) | [Page](../Episode%2012%20-%20Momentum%2C%20by%20Hand/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2012%20-%20Momentum%2C%20by%20Hand/notebook.ipynb) |
| 13 | Generalization: Overfitting, Validation, Regularization<br><sub>Generalización: sobreajuste, validación y regularización</sub> | 20:33 | [Watch](https://youtu.be/PQ_nZeg30SM) | [Page](../Episode%2013%20-%20Generalization/) | [Colab](https://colab.research.google.com/github/Kinvecta/how-llms-work/blob/main/Episode%2013%20-%20Generalization/notebook.ipynb) |

Del episodio 14 en adelante todavía no hay videos. Los notebooks de los episodios 14 al 20 ya están en la carpeta [notebooks](../notebooks/), en inglés. El plan completo del curso está en el [programa (en inglés)](../course/).

## Cómo correr un notebook

Cada notebook corre en **Google Colab** sin instalar nada:

1. En la tabla de arriba, toca el enlace **Colab** del episodio que quieras.
2. En el menú elige *Runtime → Run all*. Si tu Colab está en español, se llama *Entorno de ejecución → Ejecutar todo*.
3. Espera a que termine. Los notebooks de los episodios 2 al 6 solo usan `numpy` y `matplotlib` y corren en segundos. El del episodio 1 descarga GPT-2 small (unos 500 MB) una sola vez y tarda más o menos un minuto en una CPU.

Si prefieres correrlo en tu computadora (Python 3.12 o más reciente, igual que Colab):

```bash
git clone https://github.com/Kinvecta/how-llms-work.git
cd how-llms-work
python3 -m venv .venv && source .venv/bin/activate
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
python tools/check_notebooks.py "Episode 02 - Numbers as Geometry Vectors/notebook.ipynb"
# PASS  Episode 02 - Numbers as Geometry Vectors/notebook.ipynb
```

`check_notebooks.py` corre cada notebook de arriba abajo. Cada número que aparece en un episodio se comprueba con un `assert`, así que un PASS significa que el código sigue reproduciendo el video.

**Los notebooks están en inglés.** Los comentarios y los textos están en inglés, y usan las palabras de juguete originales, pero los números son exactamente los mismos que en los videos en español. Esta es la equivalencia:

| En el video | En el notebook |
|---|---|
| gato | cat |
| tapete | mat |
| cansado | tired |
| piso | floor |
| sofá | sofa |
| otro | other |

Los notebooks, las hojas de ejercicios, los resúmenes y los informes de investigación de los episodios 7 al 10 ya están en español; los de los episodios 1 al 6 vienen en camino. Las diapositivas siguen en inglés.

## Glosario

El [glosario en español](glosario.md) reúne los términos y los símbolos de los episodios 1 al 6, cada uno con el episodio donde aparece por primera vez. El [glosario en inglés](../docs/glossary.md) cubre los episodios 1 al 13.

## Algunas aclaraciones

- **La voz y la música.** En los episodios, la narración usa un clon de IA de la voz de Mark, creado con ElevenLabs; los visuales y los efectos de sonido de las animaciones se hicieron con código, y la música de la entrada viene de la canción del tráiler, generada con IA (Suno). En el tráiler, la canción se generó con Suno a partir de una letra original y la narración usa voces generadas con IA (ElevenLabs).
- **Ejemplos del modelo, en inglés.** Lo que dice o calcula GPT-2 small (por ejemplo, "floor", "bed", "mat" en el episodio 1) se deja en inglés, porque es la salida real de un modelo con tokenizador en inglés. Nunca inventamos salidas del modelo en español.
- **Números de episodios.** Los videos en español se grabaron cuando el plan del curso tenía otra numeración, así que algunas menciones a episodios futuros usan los números viejos. Las páginas de este repositorio ya usan la numeración actual del [programa](../course/) (35 episodios). Si un video y una página no coinciden, vale la página:

  | Video | Lo que dice el video | Numeración actual |
  |---|---|---|
  | Tráiler | "Treinta episodios" | 35 episodios |
  | Episodio 1 | postentrenamiento con un modelo de recompensa: "el episodio 26" | episodio 31 |
  | Episodio 1 | memorización: "el episodio 29" | episodio 34 |
  | Episodio 2 | atención: "el episodio 17" | episodio 22 |
  | Episodio 3 | el doblez (la no linealidad) después de la capa: "el episodio 11" | episodio 16 |
  | Episodio 6 | retropropagación (backpropagation): "el episodio 14" | episodio 17 |
- **Licencia.** Consulta [LICENSE](../LICENSE) y [LICENSE-CONTENT.md](../LICENSE-CONTENT.md) (en inglés).

## Más

- [README en inglés](../README.md): el curso completo, con los 35 episodios planeados
- [Lista de reproducción en español](https://www.youtube.com/playlist?list=PLOXBTvfhZ8Ug)
- [Glosario en español](glosario.md)
- [Cómo contribuir](../CONTRIBUTING.md) (en inglés)

Si el curso te sirve, suscríbete o síguenos en YouTube.

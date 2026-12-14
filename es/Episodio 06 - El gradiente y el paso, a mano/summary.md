# Episodio 6 en una página: El gradiente y el paso, a mano

[Página del episodio](README.md) · [Video](https://youtu.be/SQzDj2jtptc) · [Hoja de ejercicios](worksheet.md)

## La gran idea

El gradiente junta en una flecha la pendiente de cada número que el modelo puede girar, y apunta a la subida más empinada. Un paso en contra baja la función, pero solo si es pequeño frente a la curvatura.

## Las reglas

- Derivada parcial ∂f/∂z₁: cómo cambia f cuando solo se mueve z₁, lo demás congelado.
- Gradiente ∇f: el vector de las derivadas parciales.
- Pendiente en una dirección unitaria a: ∇f · a = ‖∇f‖ cos φ, máxima a lo largo de ∇f.
- Paso de gradiente: z ← z − η∇f.

## El ejemplo resuelto

El tazón f(z₁, z₂) = z₁² + 2z₂², con inicio en (1, 1):

- Altura 1 + 2 = 3. Gradiente ∇f = (2z₁, 4z₂) = (2, 4), con longitud √20 ≈ 4.47.
- Pendientes: 2 a lo largo de (1, 0), 4 a lo largo de (0, 1) y 4.47 a lo largo del gradiente, la más empinada.
- η = 0.1: cae en (0.8, 0.6), altura 1.36. Baja.
- η = 1: cae en (−1, −3), altura 19. Sube.
- La curva detrás: f(η) = 3 − 20η + 36η². Queda por debajo de 3 solo si η < 0.556. El mejor paso es 0.278, que llega a unos 0.222.
- Con el softmax, el gradiente es probabilidad menos objetivo: tapete −0.70, piso +0.20, sofá +0.15, otro +0.35, suman cero.

## El error que debes evitar

Creer que un paso más grande aprende más rápido: pasando el límite de la curvatura, sube. Y el gradiente no apunta al fondo: desde (1, 1), −∇f no le atina al fondo, (0, 0), por 18.4°, porque las curvas de nivel son elipses estiradas, no círculos.

## Términos clave

Derivada parcial · derivada direccional · gradiente · curvatura · paso de gradiente · tamaño del paso (η). Definiciones: [glosario, episodio 6](../glosario.md#episodio-6).

## A dónde ir después

[Episodio 7: La pérdida, a mano](../Episodio%2007%20-%20La%20p%C3%A9rdida%2C%20a%20mano/). La sorpresa de tapete es un término; el entrenamiento promedia miles en un solo número, la pérdida.

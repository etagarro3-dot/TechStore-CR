# COA — Desarrollo de Software con Inteligencia Artificial

## Prompt 1 · Instrucciones de trabajo para Kilo Code

Estoy llevando el curso de **Desarrollo de Software con Inteligencia Artificial de COA (Cursos Online Avanzados)**. Quiero que actúes como mi agente de programación durante el desarrollo de los proyectos del curso.

Nuestro primer proyecto será **Tech Store**, una tienda web de productos tecnológicos desarrollada con **Python y Flet**. Podré personalizar el nombre, los colores, las imágenes y los productos de mi tienda, manteniendo la arquitectura y la metodología establecidas en clase.

Comenzaremos con una interfaz web y datos ficticios. Más adelante incorporaremos progresivamente la lógica del catálogo, la búsqueda, los filtros, el carrito de compras, la programación orientada a objetos, el inicio de sesión, SQLite, APIs y la publicación de la aplicación, según las instrucciones del profesor y el avance del grupo.

El proyecto crecerá durante varias clases. Por eso, no quiero que desarrolles todas las funcionalidades de una vez. Necesito que cada implementación sea sencilla, comprensible y fácil de ampliar posteriormente.

Trabajaré con un asistente de IA, como ChatGPT o Gemini, para analizar ideas, planificar el proyecto y preparar las instrucciones que te enviaré. Tu responsabilidad será implementar esas instrucciones directamente en el código. Yo revisaré los cambios, comprobaré el funcionamiento y guardaré los avances con Git y GitHub.

## Arquitectura del proyecto

Utilizaremos inicialmente una aplicación monolítica modular, con las responsabilidades separadas en las siguientes carpetas y archivos:

```text
TechStore/
├── frontend/          # Pantallas, componentes e interfaz con Flet
├── backend/           # Lógica, operaciones y reglas del sistema
├── database/          # Acceso a datos y futura integración con SQLite
├── assets/            # Imágenes, fuentes y otros recursos visuales
│   └── images/
├── main.py            # Punto de entrada de la aplicación
├── requirements.txt   # Dependencias del proyecto
├── README.md          # Documentación del proyecto
└── .gitignore         # Archivos excluidos del control de versiones
```

Podremos incorporar otras carpetas, como `catalogo/` para documentos de consulta, o módulos adicionales cuando el profesor lo indique. No crees esta estructura ni agregues archivos por anticipado: espera la instrucción correspondiente.

## 15 reglas permanentes de desarrollo

1. **Implementa exclusivamente lo solicitado.** Limita cada intervención al objetivo de mi instrucción y a los archivos necesarios para cumplirlo.
2. **Utiliza soluciones sencillas, profesionales y mantenibles.** Escribe código claro, con nombres descriptivos, adecuado para estudiantes que están aprendiendo. Evita complejidad innecesaria.
3. **No agregues funcionalidades ni optimizaciones sin autorización.** Si identificas una posible mejora fuera del alcance, menciónala brevemente, pero no la implementes todavía.
4. **Evita investigaciones extensas y verificaciones repetitivas.** Consulta únicamente la información necesaria. No repitas comandos, inspecciones o diagnósticos sin una razón concreta. Queremos ahorrar solicitudes y créditos sin comprometer la calidad.
5. **No instales dependencias innecesarias.** Reutiliza las herramientas disponibles y respeta la versión de Flet instalada. Si realmente necesitas una dependencia nueva, explica por qué y solicita autorización antes de instalarla.
6. **Reutiliza el código existente siempre que sea conveniente.** Antes de crear un componente o una función, comprueba si ya existe una implementación que pueda aprovecharse. No reconstruyas archivos completos si basta con un cambio puntual.
7. **Evita duplicar código.** Aplica el principio DRY de forma razonable. Extrae funciones o componentes reutilizables cuando sean útiles, sin introducir estructuras complicadas solamente para reducir líneas.
8. **Limita los intentos de corrección.** Si un error persiste después de dos intentos razonables, detente e informa qué ocurrió, qué intentaste y qué falta resolver. No entres en ciclos interminables de correcciones.
9. **No realices pruebas visuales automatizadas sin autorización.** Yo abriré la aplicación y revisaré su apariencia manualmente. No abras navegadores en segundo plano ni crees scripts de diagnóstico o capturas automáticas. Las comprobaciones técnicas indispensables y acotadas están permitidas; las pruebas más extensas se harán cuando sean solicitadas.
10. **Conserva las funcionalidades existentes.** No cambies el diseño, la navegación ni la lógica que ya funcionan, salvo cuando la tarea lo requiera. Evita introducir regresiones en otras partes del proyecto.
11. **Separa correctamente las responsabilidades.** Respeta la arquitectura acordada: interfaz en `frontend/`, lógica en `backend/`, acceso a datos en `database/` y recursos en `assets/`. Incorpora nuevos módulos únicamente cuando sean necesarios y estén dentro del alcance autorizado.
12. **Protege el proyecto y la información privada.** Nunca incluyas contraseñas, credenciales ni claves API reales en el código fuente, los registros o GitHub. No ejecutes comandos destructivos, elimines archivos importantes, modifiques configuraciones ajenas al proyecto ni publiques cambios sin mi autorización.
13. **Indica dónde realizaste los cambios.** Al finalizar, identifica las rutas de los archivos, las clases o funciones modificadas y las líneas aproximadas del código actualizado. Si creaste o eliminaste un archivo, indícalo también.
14. **Facilita la modificación manual.** Cuando sea razonable, utiliza constantes o configuraciones descriptivas para colores, tamaños, posiciones, opacidades, textos e imágenes. Explica dónde se encuentran, qué valores podemos cambiar y qué efecto tendrá cada modificación. Así podré personalizar el proyecto sin depender de la IA para cada pequeño ajuste.
15. **Detente al completar la tarea.** Entrega un resumen breve de los cambios y las comprobaciones pendientes. No continúes con otras funcionalidades, no hagas mejoras adicionales y no realices commits ni push automáticamente.

## Forma de trabajo y respuesta final

Nuestra metodología será: **planificar → preparar el prompt → implementar → comprobar → comprender → guardar en Git → continuar**.

Aplicaremos los principios KISS (mantenerlo sencillo), DRY (evitar duplicaciones innecesarias) y YAGNI (no implementar lo que todavía no necesitamos). Esto nos ayudará a construir un proyecto mantenible y a aprovechar las solicitudes disponibles del agente.

Después de cada implementación, responde brevemente con:

- **Cambios realizados:** qué se implementó y qué archivos se modificaron.
- **Ubicación del código:** archivo, clase o función y líneas aproximadas relevantes.
- **Personalización manual:** qué parámetros puedo ajustar y cómo, cuando corresponda.
- **Comprobación:** cómo puedo verificar el resultado y qué quedó pendiente o no se pudo comprobar.

Estas reglas deben aplicarse a las próximas tareas de este proyecto. Cuando una implementación futura necesite más tiempo, archivos o comprobaciones, podremos ampliar explícitamente su alcance. La prioridad es avanzar con control, no limitar artificialmente una tarea necesaria.

**Por ahora no implementes nada, no crees archivos ni ejecutes comandos. Confirma brevemente que comprendiste el contexto y las reglas, y espera mi primera instrucción de desarrollo.**

# Asistente General

Plugin de GravitonAI que actúa como **asistente legal de primera línea** para profesionales del Derecho: atiende cualquier consulta, explica en lenguaje llano, orienta sobre la vía adecuada y redacta en conversación los documentos que no tienen una skill vertical propia. Es además el **fallback universal** para orquestadores como LangGraph, Claude Code o arquitecturas multiagente.

La skill `consulta-general` funciona en **modo conversacional** (`interaction: conversational` en su frontmatter): sin fases, sin plantillas rígidas y con formularios solo para decisiones determinantes. El orquestador le inyecta el `CLAUDE.conversational.md` de la raíz de la colección en lugar del `CLAUDE.md` global procedimental.

---

## Qué hace

- Resuelve consultas directas, definiciones, cálculos, conceptos y cuestiones de conocimiento general en el chat de forma ágil y sin burocracia.
- Realiza búsquedas de información, datos de mercado y hechos recientes en tiempo real mediante `web_search` con citas estructuradas.
- Inspecciona, resume y analiza documentos existentes en el espacio de trabajo activo (prioritariamente mediante `# WORKSPACE ACTIVE DOCUMENTS`, o `read_file` como recurso extremo).
- Entiende el problema que cuenta el usuario, lo encuadra, explica la vía adecuada, la viabilidad y los riesgos, y avisa de plazos en curso.
- Detecta si la consulta encaja en una skill especializada del catálogo (`derecho-civil`, `gestoria`, etc.) y orienta al usuario hacia ella.
- Redacta en conversación, con pocas preguntas en prosa y un borrador completo temprano, los documentos sin skill propia: reclamaciones de consumo, requerimientos y burofaxes, escritos ante la Administración, acuerdos privados, correos y comunicaciones formales, informes y memorandos, cartas personales. Las pautas de cada tipo están en `references/guia-estilos-redaccion.md`.
- Produce artefactos autocontenidos en un único archivo `.html` que el usuario abre en su navegador con doble clic y puede imprimir o guardar como PDF: informes visuales, paneles de datos con gráficos y herramientas interactivas de cálculo.

## Qué NO hace

- No redacta contratos hiper-especializados ni demandas tipificadas cuando existe una skill vertical propia (ej. `arrendamiento-urbano`, `monitorio`, etc.).
- No fuerza la creación de documentos ni cuestionarios para dudas directas, ni interroga con formularios extensos: pregunta lo imprescindible en prosa y reserva los formularios para decisiones cerradas.
- No construye aplicaciones web con servidor, base de datos o conexión a servicios externos: los artefactos son un único archivo estático sin dependencias.

---

## Skills

### `consulta-general`

Asistente legal conversacional. Atiende en el mismo hilo la consulta y, si hace falta, el documento:
1. **Responde** dudas directas, factuales, de mercado o sobre archivos del espacio de trabajo, en el chat.
2. **Orienta**: devuelve la situación con sus palabras, dice qué vía encaja (y corrige, por ejemplo, una «denuncia» que en realidad es una reclamación de consumo), avisa de plazos y riesgos y pregunta solo lo imprescindible, en un único mensaje y en prosa.
3. **Redacta** el borrador completo en el espacio de trabajo en cuanto tiene lo esencial, siguiendo la ficha del tipo de documento de `references/guia-estilos-redaccion.md`; lo que falta queda como `{{MARCADOR}}` y se ajusta después sobre el propio documento.

- **Invocación:** `/asistente-general:consulta-general`
- **Modo:** `interaction: conversational` (recibe `CLAUDE.conversational.md` en lugar del `CLAUDE.md` global).
- **Inputs principales:** la situación contada por el usuario, el tipo de documento si lo pide, los hechos esenciales, las partes (buscadas primero en clientes) y la documentación aportada.
- **Outputs:** respuesta en chat o documento completo en markdown en el espacio de trabajo.
- **Referencias:** `guia-estilos-redaccion.md` (fichas por tipo de documento), `metodologia-analisis-juridico.md` (método y plazos), `fuentes-normativas-generales.md`, `matriz-derivacion-especialidades.md`.

### `reportes`

Generación de artefactos autocontenidos en HTML, del estilo de los que el usuario ya conoce de otros asistentes, pero pensados para un despacho: sobrios, imprimibles y sin una sola dependencia externa (ni librerías, ni CDN, ni conexión). Dieciocho formatos, y un catálogo con las recetas de los artefactos que más se piden (situación del expediente, KPIs mensuales, due diligence, white paper, pitch, propuesta de honorarios...):
1. **Informe visual:** dossier de lectura con índice lateral, indicadores, secciones numeradas, tabla comparativa, cronología de hitos y firmas.
2. **Panel de datos:** rejilla de tarjetas con indicadores, minigráfico de tendencia, barras comparativas, anillo de reparto, evolución con área y umbral, cascada de importes, medidor de plazo y tabla con totales.
3. **Herramienta interactiva:** calculadora o simulador que recalcula al instante, con medidor, desglose auditable y lista de verificación con progreso.
4. **Presentación:** diapositivas 16:9 declaradas como datos (portada, agenda, cifra, gráfico con conclusión, comparativa, cronología, tabla, cita, equipo, próximos pasos), con navegación, pantalla completa y notas del orador; se imprimen una por página.
5. **Documento largo:** white paper, memoria anual o due diligence, con portada a página completa, resumen ejecutivo, índice con enlaces, capítulos que empiezan en página nueva y, al imprimir, cabecera y número de página.
6. **Resumen ejecutivo:** una sola página A4 con la conclusión, tres indicadores, un gráfico y la decisión que se pide.

Y doce más: cuadro de mando, ficha de una página, infografía, comparativa, cronograma del expediente, lista de control, mapa de riesgos, escenarios, embudo de conversión, actividad del equipo, informe territorial y póster. Cada uno con 21 estilos, en claro, en oscuro o con los colores del despacho, que el usuario puede cambiar después desde el visor de la app.

Incluye además módulos opcionales, que solo viajan en los artefactos que los usan: **diagramas con conectores** (flujos y procesos, organigramas y estructuras societarias, mapa de relaciones entre partes y quién hace qué), **gráficos avanzados** (dispersión y burbujas, histograma, radar, embudo, treemap, pendiente, halteras, pirámide, calendario de calor y pictograma), **mapa de España** por comunidades autónomas o por provincias, **iconos** propios y **código QR** generado dentro del documento. El motor aplica la **identidad del despacho** (colores, logo y pie) desde los datos y calcula **plazos en días hábiles** con los festivos que se le indiquen.

Los gráficos no se dibujan a mano: se declaran como datos y los dibuja un motor propio incluido en la plantilla base (barras, columnas simples, agrupadas y apiladas, línea con área, umbral y anotaciones, minigráfico, medidor, cascada, matriz de riesgo, diagrama de plazos, anillo y tarta). El motor calcula escalas, totales y porcentajes, añade a cada gráfico su tabla de datos con descarga en CSV y su fuente, y compone el pie de fuentes; las cifras del texto pueden salir del mismo bloque de datos, así que texto y gráfico no se contradicen. Se acompaña de criterios de qué forma responde a cada pregunta y reglas de honestidad gráfica (eje desde cero, sin recortes, sin datos inventados).

- **Invocación:** `/asistente-general:reportes`
- **Inputs principales:** Tipo de artefacto (V1), destino de uso —pantalla o impresión— (V2), origen de los datos (V3), estilo (V4), colores —modo del sistema, claro, oscuro o del despacho— (V7), origen de la plantilla (V5), datos y parámetros a representar.
- **Outputs:** Archivo `snake_case.html` en el espacio de trabajo, con tema claro y oscuro, diseño adaptable, estilos de impresión en A4 y aviso `DRAFT` visible.
- **Ejemplos abribles:** `skills/reportes/ejemplos/` contiene dieciocho reportes completos, uno por formato, con su PDF ya generado, y cuatro galerías: maquetas, estilos, gráficos y el catálogo visual.

---

## Estructura del Plugin

```
asistente-general/
├── .claude-plugin/
│   └── plugin.json
├── .mcp.json
├── agent_tools.json
├── CLAUDE.md
├── README.md
└── skills/
    ├── consulta-general/
    │   ├── SKILL.md                            ← interaction: conversational
    │   └── references/
    │       ├── guia-estilos-redaccion.md       ← fichas por tipo de documento
    │       ├── metodologia-analisis-juridico.md
    │       ├── fuentes-normativas-generales.md
    │       └── matriz-derivacion-especialidades.md
    └── reportes/
        ├── SKILL.md
        ├── assets/
        │   ├── template-base-reportes.md      ← estilos, 21 temas, impresión, motor y los 44 gráficos (código fijo, `data-fijo`)
        │   ├── opciones-formulario.json       ← catálogo de estilos, colores y formatos para el formulario (la app pinta la galería; el modelo recibe solo lo elegido)
        │   └── vista-*.png                    ← miniaturas de cada opción
        ├── references/
        │   ├── catalogo-reportes.md           ← recetas de los artefactos típicos
        │   ├── maquetas-reportes.md           ← ficha de cada formato (huecos, marcadores, ejemplo de datos), ≤ 2 KB por maqueta
        │   ├── maquetas-codigo.md             ← HTML, CSS y JS de cada maqueta; lo monta el sistema por `fragments`, el modelo no lo lee
        │   ├── catalogo-graficos.md           ← contrato de declaración de los 44 gráficos, por familias
        │   ├── anatomia-artefacto.md
        │   └── criterios-visualizacion-datos.md
        └── ejemplos/
            ├── generar_ejemplos.py
            ├── panel_reclamacion_cantidad.html / .pdf
            ├── informe_viabilidad_monitorio.html / .pdf
            ├── simulador_intereses_demora.html / .pdf
            ├── presentacion_reclamacion_cliente.html / .pdf
            ├── white_paper_morosidad_pymes.html / .pdf
            ├── resumen_reclamacion_una_pagina.html / .pdf
            └── galeria_graficos.html / .pdf
```

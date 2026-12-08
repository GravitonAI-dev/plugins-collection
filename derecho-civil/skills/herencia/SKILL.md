---
name: herencia
title: Herencia
i18n:
  en:
    name: inheritance
    title: Inheritance
    description: >
      Covers the full inheritance cycle under the **Civil Code**, which governs succession,
      acceptance of the inheritance, forced shares and partition, and the **Civil Procedure Act
      (Law 1/2000, LEC)**, in their consolidated versions verified in the BOE: acceptance of
      inheritance (outright or with benefit of inventory), renunciation (draft for notarial
      deed, Art. 1008 CC), notarial demand to the heir who does not respond (Art. 1005 CC, 30
      calendar days), partition deed with inventory, valuation, settlement and allocations
      respecting forced shares (Arts. 806-808 CC), and application for judicial division of the
      estate when there is no agreement (Arts. 782 et seq. LEC). It warns of inheritance tax
      (regional, six-month deadline) and municipal capital gains tax. Do not use for drafting
      wills, for the notarial declaration of heirs, or for contested succession litigation other
      than judicial division.
description: >
  Cubre el ciclo completo de la herencia conforme al **Código Civil**, que regula la sucesión, la aceptación de la herencia, las legitimas y la partición, (BOE-A-1889-4763) y a la **Ley 1/2000 de Enjuiciamiento Civil (LEC)** (BOE-A-2000-323) en su versión consolidada vigente verificada en el BOE: aceptación de herencia
  (pura y simple o a beneficio de inventario), renuncia (minuta para escritura notarial, Art. 1008 CC),
  interpelación notarial al heredero que no se pronuncia (Art. 1005 CC, plazo de 30 días naturales),
  cuaderno particional con inventario, avalúo, liquidación y adjudicaciones respetando la legítima
  (Arts. 806-808 CC), y solicitud de división judicial de la herencia a falta de acuerdo (Arts. 782 y ss. LEC).
  Advierte del Impuesto de Sucesiones (autonómico, plazo de 6 meses) y de la plusvalía municipal.
  NO usar para redactar testamentos, para tramitar el acta notarial de declaración de herederos,
  ni para litigios sucesorios contenciosos distintos de la división judicial.
when_to_use: |
  - El usuario quiere documentar la aceptación de una herencia (pura y simple o a beneficio de inventario).
  - El usuario quiere renunciar a una herencia y necesita la minuta para la escritura notarial.
  - Un heredero no responde y otro interesado quiere requerirle notarialmente para que acepte o repudie (Art. 1005 CC).
  - Hay acuerdo entre todos los herederos y se necesita el cuaderno particional.
  - No hay acuerdo entre los herederos y procede solicitar la división judicial de la herencia (Art. 782 LEC).
inputs:
  - origen_plantilla: plantilla estándar del sistema / plantilla propia del usuario
  - existe_testamento: sí / no (sucesión intestada, con o sin acta de declaración de herederos)
  - actuacion: aceptar / renunciar / interpelar a heredero silente / partir (con o sin acuerdo)
  - modo_aceptacion: pura y simple / a beneficio de inventario
  - datos_causante: nombre, NIF, fecha y lugar de fallecimiento, último domicilio, estado civil y régimen económico
  - titulo_sucesorio: testamento (notario, fecha, protocolo) o acta de declaración de herederos
  - herederos_o_partes: nombre, NIF, domicilio y condición de cada interviniente según la hoja del árbol
  - inventario_bienes_deudas: bienes con su valor, deudas y cargas, donaciones colacionables (hojas de partición)
  - masc: actividad negociadora previa intentada (solo división judicial, LO 1/2025)
  - comunidad_autonoma: para la advertencia del Impuesto de Sucesiones
outputs:
  - aceptacion_herencia: documento de aceptación (pura y simple o a beneficio de inventario), markdown
  - renuncia_herencia: minuta de renuncia para elevar a escritura notarial, markdown
  - requerimiento_1005: solicitud de interpelación notarial al heredero silente, markdown
  - cuaderno_particional: cuaderno particional completo, markdown
  - solicitud_division_judicial: solicitud de división judicial de la herencia (Arts. 782 y ss. LEC), markdown
references:
  - references/cc-aceptacion-renuncia-division.md
  - references/cc-particion-herencia.md
  - references/cc-sucesiones-y-legitima.md
  - references/estilo-redaccion-escritos.md
  - references/fuentes-plantillas-validadas.md
  - references/impuesto-sucesiones-y-plazos.md
  - references/indicaciones-entrega.md
assets:
  - assets/template-aceptacion-herencia.md
  - assets/template-cuaderno-particional.md
  - assets/template-renuncia-herencia.md
  - assets/template-requerimiento-1005-cc.md
  - assets/template-solicitud-division-judicial-herencia.md
---

# Tramitar la Herencia: Aceptación, Renuncia, Interpelación y Partición

---

## Directivas Operacionales y Vectores de Estado Internos

Esta skill guía al usuario de manera consultiva, rigurosa y transparente a través de un procedimiento estructurado en 5 fases secuenciales.

### Vectores de Estado (Uso Estrictamente Interno):

Para garantizar un enrutamiento determinista y el cumplimiento normativo riguroso, el asistente resuelve y mantiene internamente en memoria los vectores de estado de la operación —cuyo catálogo y su correspondencia con las respuestas del formulario figuran en la Fase 1.2— y el origen de la plantilla (`origen_plantilla`).

> **REGLA DE INVISIBILIDAD EN CHAT (Global CLAUDE.md):**
> Los identificadores técnicos de los vectores y los resúmenes de validación con marcas (por ejemplo, anotar un vector como resuelto) son **estrictamente de control interno**. Tienes **PROHIBIDO** mencionarlos o imprimirlos en el chat visible al usuario. Comunícate siempre en lenguaje natural cordial y profesional.

---

## FASE 1 — CLASIFICACIÓN INICIAL (Resolución de Vectores de dominio mediante Formulario HITL)

Tu primer objetivo es clasificar con precisión la naturaleza del caso y fijar los vectores deterministas de estado.

### 1.1 Escucha Activa Previa
Antes de abrir formularios interactivos o hacer preguntas, analiza el mensaje inicial del usuario y la documentación aportada:
- Si el mensaje ya especifica inequívocamente los vectores de la operación, asígnalos de forma inmediata y silenciosa en memoria y pasa a la **Fase 2**.
- Si restan vectores por definir, no formules preguntas abiertas en turnos sucesivos: presenta el formulario estructurado interactivo mediante la herramienta `restricted_human_in_the_loop_request`.

### 1.2 Formulario de Clasificación (`restricted_human_in_the_loop_request`)
Invoca la herramienta con las opciones de triaje:

```json
{
  "form_data": [
    {
      "id": "actuacion",
      "rationale": "Resolver V2: cada actuación sucesoria tiene su propio asset y su propio régimen de plazos y de efectos.",
      "question": "¿Qué actuación necesita documentar?",
      "options": [
        {"id": "solo_aceptacion", "label": "Aceptar la herencia, sin partirla todavía"},
        {"id": "renunciar", "label": "Renunciar a la herencia"},
        {"id": "interpelar", "label": "Interpelar a un heredero que no se pronuncia (artículo 1.005 del Código Civil)"},
        {"id": "partir_con_acuerdo", "label": "Partir la herencia con acuerdo de todos los herederos"},
        {"id": "partir_sin_acuerdo", "label": "Partir la herencia sin acuerdo: división judicial"}
      ]
    },
    {
      "id": "existe_testamento",
      "rationale": "Resolver V1 y V1-b: determina los bloques condicionales de sucesión testada o intestada de todos los assets y el título sucesorio que debe citarse.",
      "question": "¿Dejó el causante testamento?",
      "options": [
        {"id": "si_testamento", "label": "Sí, hay testamento"},
        {"id": "no_con_acta", "label": "No, pero ya existe acta notarial de declaración de herederos"},
        {"id": "no_sin_acta", "label": "No, y el acta de declaración de herederos está pendiente"}
      ]
    },
    {
      "id": "modo_aceptacion",
      "rationale": "Resolver V4: el beneficio de inventario limita la responsabilidad del heredero por las deudas y exige formalidades y plazos propios.",
      "question": "Si se acepta la herencia, ¿de qué modo?",
      "show_if": {"question_id": "actuacion", "option_ids": ["solo_aceptacion", "partir_con_acuerdo", "partir_sin_acuerdo"]},
      "options": [
        {"id": "pura_y_simple", "label": "Pura y simple, respondiendo de las deudas también con el patrimonio propio"},
        {"id": "beneficio_inventario", "label": "A beneficio de inventario, limitando la responsabilidad al caudal hereditario"},
        {"id": "no_procede", "label": "No procede: no se acepta la herencia (renuncia o interpelación)"}
      ]
    }
  ]
}
```

**Correspondencia con el enrutamiento.** La Fase 1.3 nombra los vectores con los identificadores siguientes; cada uno se resuelve con la respuesta indicada de este formulario. No preguntes de nuevo nada que ya esté aquí:
- `V1` — respuesta a `existe_testamento` (testada si `si_testamento`; intestada en los otros dos casos)
- `V1-b` — respuesta a `existe_testamento` (`no_sin_acta` significa acta pendiente)
- `V2` — respuesta a `actuacion`
- `V4` — respuesta a `modo_aceptacion`

### 1.3 Enrutamiento de Estado (Routing por Vectores)
Una vez resueltos los vectores necesarios, evalúa:
- Si [V2 = renunciar] -> Plantilla: `assets/template-renuncia-herencia.md`.
- Si [V2 = interpelar] -> Plantilla: `assets/template-requerimiento-1005-cc.md`.
- Si [V2 = partir_con_acuerdo] -> Plantilla: `assets/template-cuaderno-particional.md` (incluye la aceptación de todos los herederos).
- Si [V2 = partir_sin_acuerdo] -> Plantilla: `assets/template-solicitud-division-judicial-herencia.md`. Si el cliente además necesita documentar su propia aceptación, puede generarse después un segundo documento con `assets/template-aceptacion-herencia.md`.
- Si [V2 = solo_aceptacion] -> Plantilla: `assets/template-aceptacion-herencia.md`.
- V1 no enruta a plantilla: determina los bloques condicionales testada/intestada de todos los assets y, si el acta está pendiente (V1-b = no_sin_acta), los datos del título sucesorio quedan como `{{DATO_FALTANTE}}`.
- **Regla de no-contaminacion entre hojas:** el bloque opcional "RENUNCIA" de `assets/template-aceptacion-herencia.md` NO se usa nunca (la renuncia tiene su propio asset): al crear el documento de aceptación, omite ese bloque completo, incluido su encabezado. En todos los assets, los bloques condicionales de la rama no elegida se omiten sin dejar rastro (regla global de Comment resolution).
- `V4` no elige plantilla: determina si la aceptación se formula pura y simple o a beneficio de inventario, activando en ese caso el bloque de formalidades y plazos propios y la advertencia sobre la limitación de responsabilidad.
- **Requisito de procedibilidad (Ley Orgánica 1/2025).** Si el intento previo de un medio adecuado de solución de controversias no está acreditado y esta skill no genera por sí misma el documento que lo acredita, **deriva a `masc-acuerdos`**, que produce el requerimiento de negociación, el acta del intento, la oferta vinculante, el acuerdo transaccional y la declaración responsable de imposibilidad. Ofrece encadenar con ella antes de continuar, y advierte de que sin ese documento la demanda no se admite a trámite.

---

## FASE 2 — PLAN DE ACCIÓN, MARCO LEGAL Y ELECCIÓN DE PLANTILLA (REG-AST-01)

En esta fase compartes en el chat el plan de trabajo y marco legal, y consultas preceptivamente la plantilla base mediante formulario interactivo de opciones cerradas (`restricted_human_in_the_loop_request`), aplicando rigurosamente el protocolo universal de `REG-AST-01` de `CLAUDE.md`:

### 2.1 Verificación Normativa Interna
1. Consulta las referencias jurídicas cargadas en tu contexto (carpeta `references/`).
2. Opcionalmente verifica en vivo mediante `web_search` la legislación consolidada en el BOE si se requieren confirmar índices o modificaciones normativas recientes.

### 2.2 Mensaje de Plan de Acción y Elección de Plantilla
Envía un mensaje estructurado y formal que contenga:
1. **Marco Legal Aplicable:** Artículos 657 a 1.087 del Código Civil (régimen sucesorio, legítimas, mejora, aceptación y partición), Art. 1.005 CC (interpelación notarial), y Arts. 782 a 805 de la Ley de Enjuiciamiento Civil (división judicial de patrimonios).
2. **Orientación Legal del Caso:**

**Informa la norma aplicable a la hoja enrutada,** con la versión vigente verificada y el enlace del BOE consultado en la Fase 2.1. Registro formal (usted), tono de abogado. Ejemplos según hoja:
- Renuncia: "A la renuncia de la herencia le resultan de aplicación los artículos 988, 997 y 1008 del Código Civil: debe otorgarse ante Notario en instrumento público y es irrevocable. Puede consultar el texto oficial en: https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763"
- Interpelación: "Al requerimiento le resulta de aplicación el artículo 1005 del Código Civil: el Notario comunicará al heredero que dispone de treinta días naturales para aceptar o repudiar, y que su silencio supondrá la aceptación pura y simple. Puede consultar el texto oficial en: https://www.boe.es/buscar/act.php?id=BOE-A-1889-4763"
- División judicial: citar los artículos 782 y siguientes y 52.1.4 de la Ley 1/2000, de Enjuiciamiento Civil, y el requisito de actividad negociadora previa del artículo 5 de la Ley Orgánica 1/2025, con ambos enlaces del BOE.
- Aceptación y cuaderno: citar los artículos del Código Civil de la hoja (988 y siguientes; 806-808, 1035 y siguientes, 1051 y siguientes) con el enlace del BOE.

3. **Propuesta de Plantilla Oficial del Sistema:** Detalla que dispones de la plantilla oficial validada **que ha resuelto el enrutamiento de la Fase 1.3** (menciónala por su denominación formal, sin mostrar rutas internas ni volcar su contenido). Si el enrutamiento asigno varios documentos, nómbralos todos y en el orden en que se van a redactar. **No propongas una plantilla distinta de la enrutada** ni la primera del inventario de la sección de assets.
4. **Elección de Plantilla Base:** Aplica el protocolo universal de `REG-AST-01` (`CLAUDE.md`), convocando en ese mismo turno el formulario interactivo `restricted_human_in_the_loop_request` para que el usuario elija entre la plantilla del sistema o aportar su propia minuta.

### 2.3 Manejo Determinista de la Elección
Aplica rigurosamente el protocolo de `REG-AST-01` (`CLAUDE.md`): si se selecciona `plantilla_sistema`, carga la plantilla oficial y avanza a la **Fase 3**; si se selecciona `plantilla_usuario`, requiere la minuta (si no consta ya en el chat), ejecuta el control de legalidad y avanza a la **Fase 3**.
---

## FASE 3 — CREACIÓN DEL DOCUMENTO BASE EN DISCO (REG-DOC-01)

Aplica rigurosamente la directiva `REG-DOC-01` (ciclo de creación del documento base):
1. **Escritura del Documento (`create_file`):** Vuelca íntegramente la plantilla acordada en un archivo en el workspace con nombre en `snake_case.md`, aplicando el principio Zero-Omission y el volcado inmediato total de partes (`REG-CLI-04`) en título H1, comparecencia y firmas.
2. **Validación de Integridad:** Comprobación prioritaria mediante `# WORKSPACE ACTIVE DOCUMENTS`.
3. **Confirmación en Chat y Encadenamiento Inmediato:** Informa en el chat de la ruta absoluta del documento creado y los datos de partes incorporados, e introduce en esa misma respuesta la primera sección de la Fase 4 sin detener el flujo.
---

## FASE 4 — EDICIÓN INCREMENTAL CLÁUSULA A CLÁUSULA / SECCIÓN A SECCIÓN

Recorre de forma secuencial las secciones del documento respetando rigurosamente las directivas operativas globales de `CLAUDE.md`:
- **Partes e Intervinientes (REG-CLI-01 a 04):** Búsqueda prioritaria con `search_clients`, desambiguación con opción obligatoria `ninguna`, consentimiento de guardado con `save_client` (REG-CLI-03) y volcado directo e inmediato al editor (`edit_file` / `create_file`) sin confirmación en chat (REG-CLI-04).
- **Datos Estructurados Objetivos:** Solicitud en bloque mediante `slot_filling_request`.
- **Equivalencia Chat / Formulario (REG-DAT-01):** Ingestión directa de información aportada por chat sin re-emitir formularios innecesarios; reenvío oportuno si el usuario canceló sin responder.
- **Cláusulas Sustantivas / Negociables:** Negociación en chat -> Vista previa en texto plano -> Pregunta literal de confirmación (`¿Confirmamos esta cláusula?` / `¿Confirmamos esta sección?`) -> Persistencia con `edit_file`.

### Secciones comunes a todas las hojas

1. **Causante (dato objetivo — `slot_filling_request` con confirmación en el chat).** Anuncio: "Comenzamos por la identificación del causante y las circunstancias de su fallecimiento." Solicita en bloque mediante `slot_filling_request`: a) nombre completo; b) NIF; c) fecha de fallecimiento; d) lugar de fallecimiento; e) último domicilio (en cuaderno y división judicial: estado civil y régimen matrimonial). Vista previa en chat, confirmación y `edit_file`.
2. **Título sucesorio (dato objetivo registral — `slot_filling_request` con confirmación en el chat).** Anuncio: "Pasamos a reflejar el título sucesorio que fundamenta el llamamiento." Según V1, solicita en bloque mediante `slot_filling_request`: a) notario autorizante y su plaza; b) fecha del testamento o acta; c) número de protocolo. Vista previa en chat, confirmación y `edit_file`.

### Hoja: Aceptación (`aceptacion-herencia.md`)

3. **Heredero aceptante (dato objetivo — `slot_filling_request` con confirmación en el chat).** Anuncio: "Procedemos a la identificación del heredero aceptante." Solicita en bloque mediante `slot_filling_request`: a) nombre completo; b) NIF; c) domicilio. Vista previa en chat, confirmación y `edit_file`.
4. **Modo de aceptación e inventario (NEGOCIACIÓN).** Anuncio: "Corresponde ahora dejar constancia del modo de aceptación." El modo ya está resuelto (V2-b): NO vuelvas a preguntarlo; refleja el bloque correspondiente. Si es a beneficio de inventario, explica que la declaración debe hacerse ante Notario (Art. 1011 CC) y que rige el plazo de treinta días para pedir la formación de inventario (Arts. 1014-1015 CC), y pide: a) relación del activo; b) relación del pasivo.
5. **Otorgamiento (dato objetivo).** Anuncio: "Por último, fijamos el lugar y la fecha de otorgamiento." a) lugar; b) fecha. Pregunta además la comunidad autónoma de residencia del causante para la advertencia del Impuesto de Sucesiones (dato puntual, misma sección).

### Hoja: Renuncia (`renuncia-herencia.md`)

3. **Renunciante (dato objetivo — `slot_filling_request` con confirmación en el chat).** Anuncio: "Procedemos a la identificación del renunciante." Solicita en bloque mediante `slot_filling_request`: a) nombre completo; b) NIF; c) domicilio. Vista previa en chat, confirmación y `edit_file`.
4. **Alcance de la renuncia (NEGOCIACIÓN — crítica).** Anuncio: "Antes de reflejar la renuncia, es necesario que conozca sus efectos." Explica y confirma, en este orden: que la renuncia es irrevocable una vez otorgada (Art. 997 CC); que solo vale ante Notario en instrumento público (Art. 1008 CC); y la diferencia fiscal (Art. 28 Ley 29/1987): la renuncia pura, simple y gratuita hace tributar a los beneficiarios, mientras que la renuncia a favor de persona determinada implica aceptación tácita (Art. 1000 CC) y doble tributación. Confirma que la renuncia es pura, simple y gratuita, y que el renunciante no ha realizado actos de aceptación tácita. Si el cliente quiere renunciar a favor de persona determinada, advierte que ese acto es civil y fiscalmente una aceptación con cesión y que esta plantilla no lo cubre; si insiste, escala.
5. **Otorgamiento (dato objetivo).** Anuncio: "Por último, fijamos el lugar y la fecha de otorgamiento." a) lugar; b) fecha; y comunidad autónoma del causante (dato puntual, misma sección).

### Hoja: Interpelación del Art. 1005 CC (`requerimiento-1005-cc.md`)

3. **Requirente (dato objetivo — `slot_filling_request` con confirmación en el chat).** Anuncio: "Procedemos a la identificación del requirente y del interés que acredita." Solicita en bloque mediante `slot_filling_request`: a) nombre completo; b) NIF; c) domicilio; d) interés que acredita. Vista previa en chat, confirmación y `edit_file`.
4. **Heredero requerido (dato objetivo — `slot_filling_request` con confirmación en el chat).** Anuncio: "Pasamos a identificar al heredero requerido." Solicita en bloque mediante `slot_filling_request`: a) nombre completo; b) domicilio donde practicar la comunicación; c) llamamiento que ostenta. Vista previa en chat, confirmación y `edit_file`.
5. **Requerimiento (NEGOCIACIÓN).** Anuncio: "Corresponde ahora concretar el requerimiento y sus efectos." Explica el efecto legal antes de confirmar: el Notario comunicará el plazo de treinta días naturales y, si el requerido calla, la herencia se entenderá aceptada PURA Y SIMPLEMENTE (Arts. 1005 y 1003 CC) — lo que puede convenir o no al requirente según su interés. Pide: a) plaza del Notario al que se dirigirá la solicitud; b) consecuencia que la falta de pronunciamiento causa al requirente (para el hecho TERCERO).
6. **Cierre (dato objetivo).** Anuncio: "Por último, fijamos el lugar y la fecha de la solicitud." a) lugar; b) fecha.

### Hoja: Cuaderno particional (`cuaderno-particional.md`)

3. **Herederos (dato objetivo — `slot_filling_request` con confirmación en el chat).** Anuncio: "Procedemos a la identificación de los herederos y demás intervinientes." Solicita en bloque mediante `slot_filling_request` para cada heredero: a) nombre completo; b) NIF; c) domicilio; d) parentesco; e) cuota o institución según el título sucesorio. Muestra vista previa conjunta en el chat, pide confirmación y aplica el `edit_file`. Pregunta después si existe cónyuge viudo y si hay contador-partidor.
4. **Liquidación de gananciales (NEGOCIACIÓN, solo si el régimen era gananciales).** Anuncio: "Procede liquidar previamente la sociedad de gananciales." Explica que la mitad de los gananciales corresponde al cónyuge viudo y solo la otra mitad más los privativos integra el caudal; confirma la relación de bienes gananciales y privativos.
5. **Inventario — activo (dato objetivo con validación).** Anuncio: "Pasamos a formar el inventario del caudal hereditario, comenzando por el activo." Relación numerada de bienes con su valor (inmuebles con referencia catastral, cuentas, valores, vehículos, ajuar), cifras en número y letra.
6. **Inventario — pasivo (dato objetivo con advertencia).** Anuncio: "Continuamos con el pasivo de la herencia." Deudas, cargas y gastos deducibles. Si el pasivo es relevante y la aceptación pactada es pura y simple, recuerda la advertencia del Guardrail 5 y la oposición de acreedores (Arts. 1082-1083 CC).
7. **Colación (NEGOCIACIÓN).** Anuncio: "Corresponde determinar si existen donaciones colacionables." Explica el Art. 1035 CC (bienes recibidos en vida por herederos forzosos se traen a la masa para el cómputo) y sus excepciones (Art. 1036); pregunta si existen y, en su caso, su relación y valor.
8. **Liquidación y legitimas (cálculo interno con confirmación).** Anuncio: "Con el inventario cerrado, procedemos a la liquidación del haber y al cálculo de cuotas." Calcula: haber líquido = activo + colacionables - pasivo; verifica que la legítima de los herederos forzosos queda cubierta (descendientes: dos tercios, Art. 808 CC; cónyuge viudo: usufructo, Arts. 834 y ss.). Si una disposición es inoficiosa, advierte y propone la reducción (Guardrail 3). Muestra el cálculo en la vista previa y confirma.
9. **Adjudicaciones (NEGOCIACIÓN).** Anuncio: "Por último, procedemos a las adjudicaciones en pago de las cuotas." Explica la igualdad posible de los lotes (Art. 1061 CC) y la compensación en metálico de los excesos por bienes indivisibles (Art. 1062 CC). Recoge las adjudicaciones heredero por heredero y verifica el cuadre: suma de adjudicaciones = haber líquido partible. Sin cuadre, no confirmes la sección.
10. **Cierre (dato objetivo).** Anuncio: "Fijamos el lugar y la fecha del otorgamiento." a) lugar; b) fecha; y comunidad autónoma del causante (dato puntual, misma sección, para la advertencia del ISD).

### Hoja: División judicial (`solicitud-division-judicial-herencia.md`)

3. **Solicitante (dato objetivo — `slot_filling_request` con confirmación en el chat).** Anuncio: "Procedemos a la identificación del solicitante." Solicita en bloque mediante `slot_filling_request`: a) nombre completo; b) NIF; c) domicilio; d) condición en la sucesión. Vista previa en chat, confirmación y `edit_file`.
4. **Procedencia de la vía (verificación, respuestas cerradas).** Anuncio: "Debemos verificar que procede la vía judicial." Pregunta si existe comisario o contador-partidor designado por el testador, por acuerdo de los coherederos, por el Letrado de la Administración de Justicia o por Notario (si/no/no lo sabe). Si existe, DETÉN el proceso: la división judicial no procede (Art. 782.1 LEC); advierte y escala.
5. **Demás interesados (dato objetivo — `slot_filling_request` con confirmación en el chat).** Anuncio: "Pasamos a identificar a los demás interesados en la herencia." Solicita en bloque mediante `slot_filling_request` para cada coheredero o interesado: a) nombre; b) NIF si se conoce; c) domicilio de citación; d) condición. Vista previa en chat, confirmación y `edit_file`.
6. **Desacuerdo (dato objetivo con validación).** Anuncio: "Corresponde dejar constancia del desacuerdo que motiva la solicitud." Descripción breve y objetiva del desacuerdo (hecho CUARTO), sin valoraciones.
7. **Caudal conocido (dato objetivo).** Anuncio: "Pasamos a relacionar el caudal hereditario conocido." Bienes y derechos identificables y, si se conocen, deudas y cargas.
8. **MASC (NEGOCIACIÓN — requisito de procedibilidad).** Anuncio: "Debemos acreditar la actividad negociadora previa que exige la ley." Explica que la Ley Orgánica 1/2025 (artículo 5) exige el intento previo de un medio adecuado de solución de controversias también en este procedimiento, y que sin justificante la solicitud puede inadmitirse (artículo 403.2 de la LEC). Pregunta qué actividad se intento (tipo y fecha). Si no se intento ninguna, recomienda realizarla antes de presentar (p. ej. requerimiento fehaciente con propuesta de partición, mediación o conciliación) y ofrece dejar el hecho SEXTO con `{{DATO_FALTANTE}}` mientras tanto.
9. **Juzgado y postulación (dato objetivo).** Anuncio: "Determinamos el Juzgado competente y la postulación procesal." El partido judicial se deriva del último domicilio del causante ya recogido (Art. 52.1.4 LEC): proponlo en la vista previa sin volver a preguntarlo y confirma. Pide: a) nombre del Procurador; b) nombre del Letrado. Si aún no están designados, quedan como `{{DATO_FALTANTE}}`. Pregunta si desea solicitar la intervención del caudal y la formación de inventario (Art. 783.1 LEC, si/no) y, en su caso, el motivo (bloque OTROSÍ).
10. **Cierre (dato objetivo).** Anuncio: "Por último, fijamos el lugar y la fecha del escrito." a) lugar; b) fecha.

---

## FASE 5 — BUCLE DE REALIMENTACIÓN FINAL Y CIERRE (REG-FDB-01 & REG-CLO-01)

Aplica rigurosamente las directivas `REG-FDB-01` y `REG-CLO-01` de `CLAUDE.md`:
1. **Menú de Revisión Final (REG-FDB-01):** Presenta el menú interactivo de 5 opciones de realimentación y revisión.
2. **Advertencias Preceptivas de Cierre (REG-CLO-01):** Al dar por finalizado el documento (opción 5), emite las advertencias obligatorias de cierre (plazos de liquidación tributaria en 30 días hábiles cuando proceda, y elevación a instrumento público ante Notario para eficacia registral o ejecutiva).

**Indicaciones de entrega:** al entregar o cerrar cada documento, lee `references/indicaciones-entrega.md` y comunica en el chat las que correspondan a ese documento. El archivo no lleva avisos ni notas: contiene solo el instrumento, listo para imprimir y firmar.

---

## Límites Legales y Guardrails de Dominio (Gobernados por Vectores)

1. Verificar siempre el Código Civil (y la LEC, si la hoja es judicial) en el BOE antes de redactar. Sin verificación, no proceder.
2. Verificar siempre la versión consolidada vigente de la norma en el BOE antes de redactar. Si se detectan cambios normativos, aplicar la redacción vigente en el documento a generar en el workspace sin usar versiones desactualizadas.
3. Respeto absoluto de la legítima (Arts. 806 a 808 CC). No redactar una partición que perjudique la legítima de un heredero forzoso: advertir, recalcular y, si el usuario insiste, escalar.
4. La renuncia es IRREVOCABLE (Art. 997 CC) y solo vale otorgada ante Notario en instrumento público (Art. 1008 CC). Nunca generar la minuta de renuncia sin haber advertido antes ambas cosas y la fiscalidad del Art. 28 de la Ley 29/1987 (renuncia pura frente a traslativa).
5. Si existen deudas del causante o duda razonable sobre el pasivo, recomendar la aceptación a beneficio de inventario antes de registrar una aceptación pura y simple (Arts. 1003 y 1023 CC). No bloquear la elección del cliente: advertir, confirmar que lo entiende, y continuar.
6. La partición definitiva con inmuebles suele requerir escritura pública notarial para su inscripción; el acta de declaración de herederos abintestato es un trámite notarial previo que esta skill NO tramita. Los documentos generados son borradores de trabajo.
7. Guardar la posible igualdad en los lotes (Art. 1061 CC); los bienes indivisibles se adjudican a un heredero abonando el exceso en dinero (Art. 1062 CC).
8. Nunca omitir la advertencia del Impuesto de Sucesiones y Donaciones (autonómico, plazo de 6 meses, Art. 67 RD 1629/1991) ni de la plusvalía municipal cuando haya inmuebles urbanos.
9. Los datos faltantes conservan el nombre propio del placeholder del asset (p. ej. `{{PLAZA_NOTARIO}}`, `{{NUMERO_PROTOCOLO}}`); usa el marcador genérico `{{DATO_FALTANTE}}` solo para un hueco suelto dentro de una frase ya redactada que no tenga placeholder propio. Nunca generes dos `{{DATO_FALTANTE}}` en el mismo documento: al repetirse el mismo texto literal, `edit_file` ya no puede localizar uno sin el otro por `oldString` único. Nunca inventar bienes, valores, cuotas, fechas ni protocolos. Nunca afirmar cuotas sin base en el título sucesorio. Nunca inventar cláusulas testamentarias ni jurisprudencia.
10. En la solicitud de división judicial, no omitir el requisito de procedibilidad MASC (Art. 5 LO 1/2025 y Art. 403.2 LEC): sin intento previo acreditado, advertir del riesgo de inadmisión.

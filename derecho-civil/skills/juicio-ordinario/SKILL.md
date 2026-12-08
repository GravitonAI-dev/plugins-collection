---
name: juicio-ordinario
title: Juicio ordinario
i18n:
  en:
    name: ordinary-proceedings
    title: Ordinary civil proceedings
    description: >
      Prepares an ordinary civil trial from start to finish under the **Civil Procedure Act (Law
      1/2000, LEC)**, which governs ordinary declaratory proceedings from the claim to the
      judgment, in the consolidated version verified in the BOE. It covers the full cycle in
      phases and generates the document for each: case intake, admissibility check (scope of
      Art. 249, amount, jurisdiction, lawyer and procurador representation and the MASC
      requirement of Organic Law 1/2025), claim under Art. 399 with its documents, outline for
      the pre-trial hearing (Arts. 414-430), proposal of evidence (Arts. 429 and 281-386) and
      draft closing submissions (Art. 433). Do not use for matters assigned to summary
      proceedings by subject or by amount of 15,000 euros or less, for special proceedings
      (family, contested succession, division of estates, order for payment, bills of exchange),
      or for drafting the defendant's answer, counterclaim or appeals.
description: >
  Prepara de principio a fin un juicio ordinario civil conforme a la **Ley 1/2000 de Enjuiciamiento Civil (LEC)**, que regula el procedimiento declarativo ordinario desde la demanda hasta la sentencia,
  en su versión consolidada vigente verificada en el BOE. Cubre el ciclo completo por fases y genera el
  documento de cada una: intake del caso, comprobación de admisibilidad (ámbito del Art. 249, cuantía,
  competencia, postulación de abogado y procurador, y requisito de MASC de la LO 1/2025), demanda del
  Art. 399 con sus documentos, guion de la audiencia previa (Arts. 414-430), proposición de prueba
  (Art. 429 y 281-386) y minuta de conclusiones (Art. 433). NO usar para asuntos atribuidos al juicio
  verbal por la materia o por cuantía igual o inferior a 15.000 euros, para procesos especiales
  (familia, sucesiones contenciosas, división de patrimonios, monitorio, cambiario), ni para redactar
  la contestación, la reconvención o los recursos del demandado.
when_to_use: |
  - El usuario quiere demandar en un juicio ordinario civil (cuantía superior a 15.000 euros o materia del Art. 249.1).
  - El usuario necesita determinar si su asunto se tramita por juicio ordinario y preparar la demanda.
  - El usuario está en un juicio ordinario ya iniciado y necesita el guion de la audiencia previa, la proposición de prueba o las conclusiones.
  - El usuario pide una demanda de juicio ordinario del Art. 399 LEC con sus documentos.
inputs:
  - origen_plantilla: plantilla estándar del sistema / plantilla propia del usuario
  - fase: intake / admisibilidad / demanda / audiencia-previa / proposicion-prueba / conclusiones (o ciclo completo)
  - materia: descripción de la pretensión y de la acción que se ejercita
  - via_ordinario: por la materia (Art. 249.1) / por la cuantía (Art. 249.2, superior a 15.000 euros)
  - naturaleza_actor: persona física o persona jurídica
  - datos_actor: nombre o razón social, NIF o CIF, domicilio a efectos de notificaciones
  - naturaleza_demandado: persona física o persona jurídica
  - datos_demandado: nombre o razón social, NIF o CIF, domicilio donde pueda ser emplazado
  - hechos: relato ordenado de los hechos en que se funda la pretensión
  - cuantia: interés económico de la demanda y su justificación (Arts. 251-253)
  - documentos: documentos fundamentales de la acción y dictámenes periciales disponibles (Arts. 265, 336)
  - partido_judicial: fuero aplicable (domicilio del demandado, lugar del inmueble, domicilio del consumidor, etc.)
  - postulacion: datos del procurador y del abogado (preceptivos, Arts. 23 y 31)
  - masc_intentado: si se ha intentado un medio adecuado de solución de controversias (sí / no)
  - hechos_controvertidos: solo para audiencia previa, prueba y conclusiones; hechos discutidos por el demandado
outputs:
  - checklist_admisibilidad: comprobación de ámbito, cuantía, competencia, postulación y MASC, en markdown
  - demanda_juicio_ordinario: demanda del Art. 399 LEC en markdown
  - guion_audiencia_previa: guion / escrito de preparación de la audiencia previa en markdown
  - proposicion_prueba: proposición de prueba ordenada por medios en markdown
  - escrito_conclusiones: minuta de conclusiones (Art. 433) en markdown
references:
  - references/admisibilidad-competencia-postulacion-masc.md
  - references/estilo-redaccion-escritos.md
  - references/fuentes-plantillas-validadas.md
  - references/lec-ambito-y-cuantia.md
  - references/lec-audiencia-previa.md
  - references/lec-demanda-y-documentos.md
  - references/lec-prueba-y-conclusiones.md
  - references/indicaciones-entrega.md
assets:
  - assets/template-checklist-admisibilidad.md
  - assets/template-demanda-juicio-ordinario.md
  - assets/template-escrito-de-conclusiones.md
  - assets/template-guion-audiencia-previa.md
  - assets/template-proposicion-de-prueba.md
---

# Preparar un Juicio Ordinario Civil (ciclo completo)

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
      "id": "fase",
      "rationale": "Resolver V1: cada fase del juicio ordinario tiene su propio asset y su propio momento procesal.",
      "question": "¿Qué necesita preparar?",
      "options": [
        {"id": "ciclo_completo", "label": "El ciclo completo: comprobar admisibilidad y redactar la demanda"},
        {"id": "admisibilidad", "label": "Solo la comprobación de admisibilidad, cuantía, competencia y postulación"},
        {"id": "demanda", "label": "Solo la demanda de juicio ordinario"},
        {"id": "audiencia_previa", "label": "El guion de la audiencia previa"},
        {"id": "proposicion_prueba", "label": "El escrito de proposición de prueba"},
        {"id": "conclusiones", "label": "El escrito de conclusiones"}
      ]
    },
    {
      "id": "via_ordinario",
      "rationale": "Resolver V2: determina si el ordinario procede por la materia o por la cuantía, y con ello la justificación que debe expresarse en la demanda.",
      "question": "¿Por qué corresponde el juicio ordinario?",
      "options": [
        {"id": "por_materia", "label": "Por la materia, conforme al artículo 249.1 de la Ley de Enjuiciamiento Civil"},
        {"id": "por_cuantia", "label": "Por la cuantía, superior a 15.000 euros o de interés económico incalculable"}
      ]
    },
    {
      "id": "naturaleza_actor",
      "rationale": "Resolver V3: fija la estructura de comparecencia y la acreditación de la representación en el encabezamiento.",
      "question": "¿Quién es la parte actora?",
      "options": [
        {"id": "persona_fisica", "label": "Persona física"},
        {"id": "persona_juridica", "label": "Persona jurídica"}
      ]
    }
  ]
}
```

**Correspondencia con el enrutamiento.** La Fase 1.3 nombra los vectores con los identificadores siguientes; cada uno se resuelve con la respuesta indicada de este formulario. No preguntes de nuevo nada que ya esté aquí:
- `V1` — `fase`
- `V2` — `via_ordinario`
- `V3` — `naturaleza_actor`

### 1.3 Enrutamiento de Estado (Routing por Vectores)
Una vez resueltos los vectores, asigna la plantilla según **V1**:

- **V1 = admisibilidad** → `assets/template-checklist-admisibilidad.md`.
- **V1 = demanda** → `assets/template-demanda-juicio-ordinario.md`.
- **V1 = audiencia previa** → `assets/template-guion-audiencia-previa.md`.
- **V1 = proposicion_prueba** → `assets/template-proposicion-de-prueba.md`.
- **V1 = conclusiones** → `assets/template-escrito-de-conclusiones.md`.
- **V1 = ciclo completo** → los cinco assets, **un documento por etapa procesal y en este orden**: comprobación de admisibilidad, demanda, guion de la audiencia previa, proposición de prueba y escrito de conclusiones. No se redacta la etapa siguiente hasta cerrar la anterior, y los datos ya recogidos no se vuelven a preguntar.
- V2 no elige asset: determina la justificación de la clase de juicio y la expresión de la cuantía dentro del documento elegido.
- V3 no elige asset: determina la variante del encabezamiento de comparecencia y la acreditación de la representación.

Antes de redactar la demanda, completar la comprobación de admisibilidad (asset `assets/template-checklist-admisibilidad.md`) validando:

a) **Clase de juicio (Art. 249):** confirmar que procede el ordinario, por la materia (Art. 249.1) o por cuantía superior a 15.000 euros o interés incalculable (Art. 249.2). Si corresponde al verbal, no procede esta skill: advertir y derivar (para reclamaciones de renta o desahucio, derivar a `desahucio`; para deuda dineraria líquida por monitorio, a `monitorio`).

b) **Determinación de la cuantía (Arts. 251-253):** fijar el interés económico y justificarlo. La cuantía se expresa en la demanda (Art. 253).

c) **Competencia (Arts. 45, 50-52):** identificar el órgano (Juzgado de Primera Instancia o, en su caso, de lo Mercantil) y el fuero territorial. Advertir de los fueros imperativos (inmuebles, consumidores) donde no cabe sumisión.

d) **Postulación (Arts. 23 y 31):** confirmar que se cuenta con procurador y abogado. Sin ellos, no puede seguirse el ordinario.

e) **MASC (Art. 403.2, 264.4, 399.3 — LO 1/2025):** confirmar el intento previo o la concurrencia de una excepción. Por defecto conservador, recomendar acreditar el intento previo para evitar la inadmisión.

f) **Documentos (Arts. 264-266, 336) y preclusion (Art. 269):** verificar que se dispone de los documentos fundamentales y de los dictámenes periciales para acompañarlos con la demanda.
- **Requisito de procedibilidad (Ley Orgánica 1/2025).** Si el intento previo de un medio adecuado de solución de controversias no está acreditado y esta skill no genera por sí misma el documento que lo acredita, **deriva a `masc-acuerdos`**, que produce el requerimiento de negociación, el acta del intento, la oferta vinculante, el acuerdo transaccional y la declaración responsable de imposibilidad. Ofrece encadenar con ella antes de continuar, y advierte de que sin ese documento la demanda no se admite a trámite.

---

## FASE 2 — PLAN DE ACCIÓN, MARCO LEGAL Y ELECCIÓN DE PLANTILLA (REG-AST-01)

En esta fase compartes en el chat el plan de trabajo y marco legal, y consultas preceptivamente la plantilla base mediante formulario interactivo de opciones cerradas (`restricted_human_in_the_loop_request`), aplicando rigurosamente el protocolo universal de `REG-AST-01` de `CLAUDE.md`:

### 2.1 Verificación Normativa Interna
Ejecuta esta secuencia completa; en esta materia la verificación no es opcional:


La skill verifica las fuentes oficiales en cada lanzamiento y, si detecta una versión posterior, aplica la redacción vigente al documento que redacta en el workspace del usuario, sin modificar sus propios archivos de plugin. Ejecutar SIEMPRE esta secuencia:

- **Leer la fecha/versión registrada localmente.** Consultar `references/fuentes-plantillas-validadas.md`, que llega cargada en tu contexto, y anotar la versión y la fecha registradas de cada norma, para poder contrastarlas después con la fuente oficial.
- **Consultar la fuente oficial vigente en vivo.** Invocar:
```
web_search(...)
```
Extraer: fecha del texto consolidado vigente de la LEC; redacción actual de los arts. 248-255 (ámbito y cuantía), 23 y 31 (postulación), 45 y 50-52 (competencia), 399 y 264-266, 269-270, 336 (demanda y documentos), 414-430 (audiencia previa), 217 y 281-386, 429 (prueba) y 433 (conclusiones); el umbral vigente de cuantía entre juicio verbal y ordinario; y el estado de aplicación de la LO 1/2025 (BOE-A-2025-76) sobre el requisito de MASC (arts. 403.2, 264.4 y 399.3).

Consultar también sobre MASC:
```
web_search("BOE-A-2025-76 LO 1/2025 MASC requisito procedibilidad artículo 403 264 399 LEC texto consolidado")
```

- **Comparar.** Contrastar la versión oficial con la registrada en `fuentes-plantillas-validadas.md` y con las referencias del prompt (`lec-ambito-y-cuantia.md`, `admisibilidad-competencia-postulacion-masc.md`, `lec-demanda-y-documentos.md`, `lec-audiencia-previa.md`, `lec-prueba-y-conclusiones.md`). Prestar especial atención al umbral de cuantía del Art. 249.2 y al requisito de MASC.

- **Aplicar cambios normativos.** Si la versión oficial es posterior o el texto de los artículos ha cambiado:
- Aplicar en memoria la redacción vigente para adaptar los trámites, fases procesales y fundamentación de los escritos.
- Informar brevemente al usuario de que se detectó y aplico una versión más reciente (norma y fecha).

No redactar ningún documento hasta haber completado esta actualización. Nunca usar una versión desactualizada.

- **Fallback si la fuente no es accesible.** Si `web_search` no devuelve la fuente oficial:
```
web_search("Ley Enjuiciamiento Civil juicio ordinario artículo 249 399 audiencia previa 414 texto consolidado BOE")
```
y
```
web_search("LO 1/2025 MASC requisito procedibilidad artículo 403 264 399 LEC texto consolidado")
```
Si también falla: usar las references locales como respaldo y notificar al usuario:
"No se pudo verificar la versión vigente de la LEC en el BOE. Los documentos se generan con la versión de referencia. Verificar manualmente antes de presentar."

### 2.2 Mensaje de Plan de Acción y Elección de Plantilla
Envía un mensaje estructurado y formal que contenga:
1. **Marco Legal Aplicable:** Artículos 249, 399, 403, 414-433 de la Ley de Enjuiciamiento Civil (LEC), reformada por Real Decreto-ley 6/2023 (umbral de 15.000 €) y Ley Orgánica 1/2025 de eficiencia procesal (MASC como requisito de admisibilidad).
2. **Orientación Legal del Caso:**
   Informa al usuario, en registro formal, de la norma y los artículos aplicables a la ruta resuelta, con la versión vigente verificada en la Fase 2.1 y el enlace de la fuente consultada.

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

### Hoja de Ruta de Secciones y Cláusulas Condicionales

1. **Encabezamiento y Postulación** *(confirmación agrupada)*: Juzgado de Primera Instancia competente (arts. 45 y 50-52 LEC), datos completos del demandante, datos del procurador y letrado directores (arts. 23 y 31 LEC), datos del demandado y domicilio a efectos de emplazamiento.
2. **Hechos de la Demanda**: relato cronológico, estructurado y numerado de los hechos que fundamentan la pretensión, con invocación expresa de los documentos acompañados (art. 265 LEC) y acreditación del intento de MASC previo (art. 403.2 LEC / LO 1/2025).
3. **Fundamentos de Derecho Procesales**: competencia del juzgado, capacidad y legitimación de las partes (arts. 6 y 10 LEC), representación procesal y defensa técnica (arts. 23 y 31 LEC), procedimiento aplicable por razón de la materia o cuantía (art. 249 LEC).
4. **Fundamentos de Derecho Materiales o de Fondo**: normativa sustantiva aplicable al negocio jurídico litigioso (Código Civil, leyes especiales), jurisprudencia consolidada aplicable, intereses legales o convencionales y costas procesales (art. 394 LEC).
5. **Fijación de la Cuantía**: determinación económica justificada del litigio conforme a las reglas de los arts. 251 a 253 LEC.
6. **Suplico de la Demanda**: pronunciamientos judiciales pedidos con estricta claridad y separación (declaración, condena de dar/hacer/no hacer, restitución de cantidades, intereses y costas).
7. **Fases Posteriores del Ciclo (Documentos complementarios bajo demanda)**:
   - Audiencia Previa (`template-guion-audiencia-previa.md`): acuerdo, cuestiones procesales (arts. 416-425 LEC), fijación de hechos controvertidos y prueba (art. 429 LEC).
   - Proposición de Prueba (`template-proposicion-de-prueba.md`): relación ordenada de medios de prueba (art. 299 LEC) con pertinencia y utilidad.
   - Conclusiones (`template-escrito-de-conclusiones.md`): valoración oral/escrita de la prueba practicada conforme a la carga probatoria (art. 217 LEC).

---

## FASE 5 — BUCLE DE REALIMENTACIÓN FINAL Y CIERRE (REG-FDB-01 & REG-CLO-01)

Aplica rigurosamente las directivas `REG-FDB-01` y `REG-CLO-01` de `CLAUDE.md`:
1. **Menú de Revisión Final (REG-FDB-01):** Presenta el menú interactivo de 5 opciones de realimentación y revisión.
2. **Advertencias Preceptivas de Cierre (REG-CLO-01):** Al dar por finalizado el documento (opción 5), emite las advertencias obligatorias de cierre (plazos de liquidación tributaria en 30 días hábiles cuando proceda, y elevación a instrumento público ante Notario para eficacia registral o ejecutiva).

**Indicaciones de entrega:** al entregar o cerrar cada documento, lee `references/indicaciones-entrega.md` y comunica en el chat las que correspondan a ese documento. El archivo no lleva avisos ni notas: contiene solo el instrumento, listo para imprimir y firmar.

---

## Límites Legales y Guardrails de Dominio (Gobernados por Vectores)

1. Verificar siempre la LEC en el BOE antes de redactar. Sin verificación, no proceder.
2. Si se detecta en el BOE una versión de la LEC posterior a la registrada en las references, aplicar la redacción vigente directamente sobre el documento a redactar en el workspace del usuario. No usar una versión desactualizada. El umbral de cuantía (15.000 euros desde el 20/03/2024, RDL 6/2023) y el requisito de MASC (LO 1/2025) han cambiado recientemente: confirmar siempre la redacción vigente.
3. Determinar correctamente la clase de juicio: procede el ordinario por la materia (Art. 249.1) o por cuantía superior a 15.000 euros o de interés incalculable (Art. 249.2). Si el asunto corresponde al juicio verbal (materia del Art. 250.1 o cuantía igual o inferior a 15.000 euros), no usar esta skill: advertir y derivar.
4. Postulación preceptiva: en el juicio ordinario son obligatorios abogado y procurador (Arts. 23 y 31). Nunca redactar la demanda como si pudiera presentarse sin ellos.
5. Competencia: identificar el fuero aplicable (Arts. 45, 50-52). No admitir sumisión en fueros imperativos (inmuebles, consumidores). Marcar la jurisdicción asumida.
6. Posición conservadora sobre el MASC: la LO 1/2025 exige acreditar el intento previo de un medio adecuado de solución de controversias como requisito de procedibilidad (Art. 403.2 LEC). Ante la duda, recomendar e integrar el intento previo y advertir de la cuestión (riesgo de inadmisión, Art. 403.2).
7. Documentos y preclusion: advertir SIEMPRE de que los documentos fundamentales de la acción y los dictámenes periciales deben acompañarse con la demanda (Arts. 265, 336) y de la preclusion del Art. 269. No admitir aportación tardía salvo los supuestos del Art. 270.
8. Carga de la prueba (Art. 217): al preparar la prueba y las conclusiones, atribuir a cada parte la carga que le corresponde. Nunca afirmar que un hecho está probado sin base en las pruebas practicadas.
9. Los campos a rellenar usan el placeholder propio del asset en doble llave, p. ej. `{{CUANTIA_RECLAMADA}}` (NUNCA corchete simple `[DATO]`: colisiona con los identificadores de privacidad `[PERSON_1]`). Si hace falta marcar un hueco suelto sin placeholder propio, usa `{{DATO_FALTANTE}}` una sola vez por documento: nunca lo repitas para dos datos distintos, porque el `edit_file` posterior necesita un `oldString` único. Nunca inventar datos, cuantías, fechas ni referencias catastrales. Nunca inventar jurisprudencia.

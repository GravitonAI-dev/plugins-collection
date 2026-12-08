---
name: alta-baja-autonomo
title: Alta y baja de autónomo
i18n:
  en:
    name: self-employed-registration
    title: Self-employed registration
    description: >
      Prepares the registration and deregistration of a self-employed worker in Spain: (1) the
      tax census registration or deregistration with the AEAT through form 036 (with IAE heading
      and choice of VAT and personal income tax regime on registration; with the effective
      cessation date and its VAT and income tax effects on deregistration) and (2) the
      registration or deregistration in the RETA Social Security scheme (choice of contribution
      base according to expected net income and flat rate on registration; notice of cessation
      and effects on contributions on deregistration), under **Law 20/2007 on the Statute of
      Self-Employed Work (LETA)**, which governs the professional regime of self-employed
      workers, and **Royal Decree-Law 13/2022**, which establishes contributions based on real
      income, in the consolidated version verified in the BOE. Do not use for registration or
      deregistration of companies (SL/SA), corporate self-employed or collaborating family
      members without legal review, for the final calculation of contributions, or for automatic
      electronic filing with the e-office.
description: >
  Prepara el alta y la baja de trabajador autónomo en España: (1) el alta o la baja censal en la AEAT
  mediante el modelo 036 (declaración censal en el censo de empresarios, profesionales y retenedores;
  en el alta con epígrafe IAE y elección de régimen de IVA e IRPF; en la baja con la fecha efectiva de
  cese y sus efectos en IVA e IRPF) y (2) el alta o la baja en el RETA de la Seguridad Social (en el alta,
  elección de base según rendimientos netos previstos y tarifa plana; en la baja, comunicación del cese
  y efectos en la cuota), conforme a la **Ley 20/2007 del Estatuto del Trabajo Autónomo (LETA)**, que regula el régimen profesional del trabajador autónomo, y al **RD-ley 13/2022**, que establece la cotización por ingresos reales, en su versión consolidada
  verificada en el BOE. Opera bajo el flujo de 5 fases canónicas con clasificación HITL, consulta de assets,
  creación zero-vacíos en workspace y edición incremental sección a sección. NO usar para altas ni bajas de
  sociedades mercantiles (SL/SA), autónomos societarios o colaboradores sin revisión letrada, ni para el cálculo
  definitivo de cuotas ni para la presentación telemática automática ante la sede electrónica.
when_to_use: |
  - El usuario va a darse de alta como autónomo (trabajador por cuenta propia) por primera vez o de nuevo.
  - El usuario va a cesar su actividad y darse de baja como autónomo (baja censal 036 y baja en el RETA).
  - El usuario necesita preparar el modelo 036 (alta o baja censal en Hacienda) y el alta o la baja en el RETA.
  - El usuario quiere saber qué epígrafe IAE, régimen de IVA/IRPF y tramo de cuota le corresponden.
  - El usuario pregunta por la tarifa plana, los plazos de alta o de baja, los efectos del cese en la cuota o la documentación necesaria.
inputs:
  - tipo_operacion: alta / baja (V1)
  - tipo_actividad: empresarial / profesional / artística (V2)
  - naturaleza_titular: persona_fisica (V3)
  - regimen_cotizacion: reta_general / reta_tarifa_plana / reta_societario_colaborador (V4)
  - origen_plantilla: plantilla estándar del sistema / plantilla propia del usuario
  - datos_interesado: nombre y apellidos, NIF, domicilio fiscal, teléfono y correo de contacto
  - actividad: descripción de la actividad económica (alta que va a ejercer; baja que cesa)
  - epigrafe_iae: epígrafe del IAE si lo conoce (empresarial o profesional)
  - fecha_inicio: fecha prevista de inicio de la actividad (solo para el alta)
  - fecha_cese: fecha de cese de la actividad (solo para la baja)
  - rendimientos_previstos: rendimientos netos mensuales previstos en euros (alta para el tramo de cotización)
  - regimen_iva: régimen de IVA aplicable (general / recargo de equivalencia / exento) si lo conoce
  - regimen_irpf: método de estimación de IRPF (directa simplificada / directa normal / objetiva-modulos)
  - tarifa_plana: si cumple los requisitos de la cuota reducida de inicio de actividad (sí / no / desconocido)
  - domicilio_actividad: lugar donde ejerce la actividad, si difiere del domicilio fiscal
  - obligaciones_pendientes: declaraciones o cuotas del periodo aún no presentadas (baja para el aviso de cierre fiscal)
outputs:
  - hoja_datos_alta_censal: hoja de datos para el alta en el modelo 036 con epígrafe IAE y regímenes
  - hoja_datos_alta_reta: hoja de datos para el alta en RETA con tramo y cuota estimada
  - hoja_datos_baja_censal: hoja de datos para la baja en el modelo 036 con fecha de cese y efectos en IVA/IRPF
  - hoja_datos_baja_reta: hoja de datos para la baja en el RETA con fecha de cese y efectos en la cuota
  - checklist_documentos: relación de documentos, sedes y plazos de cada trámite
references:
  - references/censo-036-037-aeat.md
  - references/reta-cotizacion-ingresos-reales.md
  - references/fuentes-y-plazos.md
  - references/estilo-redaccion-escritos.md
  - references/indicaciones-entrega.md
assets:
  - assets/template-hoja-datos-alta-censal-036.md
  - assets/template-hoja-datos-alta-reta.md
  - assets/template-hoja-datos-baja-censal-036.md
  - assets/template-hoja-datos-baja-reta.md
---

# Preparar el Alta o la Baja de Trabajador Autónomo (Censal AEAT + RETA)

---

## Directivas Operacionales y Vectores de Estado Internos

Esta skill guía al usuario de manera consultiva, rigurosa y transparente a través de un procedimiento estructurado en 5 fases secuenciales para preparar la documentación de alta o baja en Hacienda (Modelo 036) y la Seguridad Social (RETA).

### Vectores de Estado (Uso Estrictamente Interno):
Para garantizar un enrutamiento determinista y el cumplimiento de las normas tributarias y laborales, el asistente resuelve y mantiene internamente en memoria los siguientes vectores de estado:
- **V1 (Tipo de Operación):** `alta` | `baja`.
- **V2 (Tipo de Actividad):** `empresarial` | `profesional` | `artistica`.
- **V3 (Naturaleza del Titular):** `persona_fisica` (autónomo individual).
- **V4 (Régimen de Cotización / Bonificación):** `reta_general` | `reta_tarifa_plana` | `reta_societario_colaborador` *(fuera de alcance directo / advertencia)*.
- **origen_plantilla (origen de la plantilla):** `plantilla_sistema` | `plantilla_usuario`.

> **REGLA DE INVISIBILIDAD EN CHAT (Global CLAUDE.md):**
> Los identificadores técnicos de los vectores y los resúmenes de validación con marcas técnicas (por ejemplo, anotar un vector como resuelto) son **estrictamente de control interno**. Tienes **PROHIBIDO** mencionarlos o imprimirlos en el chat visible al usuario. Comunícate siempre en lenguaje natural cordial, claro y profesional.

---

## FASE 1 — CLASIFICACIÓN INICIAL (Resolución de Vectores de dominio mediante Formulario HITL)

Tu primer objetivo es determinar el tipo de trámite y el encuadre operativo.

### 1.1 Apertura Inmediata y Escucha Activa Previa
En el mismo turno en que se activa la skill, sin detenerte a esperar ninguna reacción del usuario, actúa de inmediato:
1. **Anuncio de Apertura (Vía Chat):** Envía primero un mensaje breve y cordial, en el registro formal de un gestor administrativo (de usted), confirmando que vas a ayudarle a preparar el alta o la baja de autónomo (trámite censal ante la AEAT y trámite en el RETA de la Seguridad Social).
2. **Escucha Activa:** Evalúa en ese mismo turno el mensaje inicial del usuario y el historial de la conversación:
   - Si el usuario ya indicó de forma inequívoca si desea tramitar un alta o una baja, su actividad y si solicita tarifa plana, registra los vectores en silencio y avanza directamente a la **Fase 2**.
   - Si falta determinar la operación principal (`V1`) o el encuadre de cotización (`V4`), invoca ya en ese mismo turno, junto con el anuncio de apertura, la herramienta `restricted_human_in_the_loop_request`. No emitas el anuncio como mensaje aislado a la espera de que el usuario reaccione: el anuncio y el formulario de clasificación viajan juntos, en el mismo turno.

### 1.2 Formulario de Clasificación (`restricted_human_in_the_loop_request`)
Invoca la herramienta con las preguntas de triaje:

```json
{
  "form_data": [
    {
      "id": "tipo_operacion",
      "rationale": "Resolver V1 para determinar si se preparan los trámites de inicio o cese de actividad.",
      "question": "¿Qué trámite desea preparar?",
      "options": [
        {"id": "alta", "label": "Alta de autónomo (inicio de actividad censal y RETA)"},
        {"id": "baja", "label": "Baja de autónomo (cese de actividad censal y RETA)"}
      ]
    },
    {
      "id": "tipo_actividad",
      "rationale": "Resolver V2 para delimitar la naturaleza del epígrafe IAE y retenciones de IRPF.",
      "question": "¿Qué naturaleza tiene la actividad económica?",
      "options": [
        {"id": "profesional", "label": "Actividad profesional (servicios personales, sujeta a retención)"},
        {"id": "empresarial", "label": "Actividad empresarial (comercio, hostelería, industria, sin retención directa)"}
      ]
    },
    {
      "id": "regimen_cotizacion",
      "rationale": "Resolver V4 para determinar el régimen de cuotas en RETA.",
      "question": "¿Opta a la tarifa plana (cuota reducida inicial) o cotiza por tramos de rendimientos reales?",
      "options": [
        {"id": "reta_tarifa_plana", "label": "Tarifa plana (primer alta o más de 2 años sin alta en RETA)"},
        {"id": "reta_general", "label": "Régimen general de cotización por tramos según rendimientos previstos"},
        {"id": "reta_societario_colaborador", "label": "Autónomo societario o familiar colaborador"}
      ]
    }
  ]
}
```

**Correspondencia con el enrutamiento.** La Fase 1.3 nombra los vectores con los identificadores siguientes; cada uno se resuelve con la respuesta indicada de este formulario. No preguntes de nuevo nada que ya esté aquí:
- `V1` — `tipo_operacion`
- `V2` — `tipo_actividad`
- `V4` — `regimen_cotizacion`
- `V3` — naturaleza del titular: no se pregunta en el formulario de clasificación; se resuelve durante el propio flujo

### 1.3 Enrutamiento de Estado (Routing por Vectores)
- **Si `V4 = reta_societario_colaborador`:**
  - Informar de que los autónomos societarios (administradores de SL/SA) y colaboradores tienen reglas de cotización, bases mínimas y trámites censales específicos que requieren revisión personalizada de escrituras y estatutos. Ofrecer derivar a gestor colegiado o continuar con las advertencias preceptivas.
- **Si `V1 = alta`:**
  - Hojas de datos propuestas del sistema: `assets/template-hoja-datos-alta-censal-036.md` y `assets/template-hoja-datos-alta-reta.md`. Proceder a la **Fase 2**.
- **Si `V1 = baja`:**
  - Hojas de datos propuestas del sistema: `assets/template-hoja-datos-baja-censal-036.md` y `assets/template-hoja-datos-baja-reta.md`. Proceder a la **Fase 2**.
- `V2` no elige hoja: delimita la naturaleza del epígrafe del IAE y el régimen de retenciones de IRPF que se consignan.

---

## FASE 2 — PLAN DE ACCIÓN, MARCO LEGAL Y ELECCIÓN DE PLANTILLA (REG-AST-01)

En esta fase compartes en el chat el plan de trabajo y marco legal, y consultas preceptivamente la plantilla base mediante formulario interactivo de opciones cerradas (`restricted_human_in_the_loop_request`), aplicando rigurosamente el protocolo universal de `REG-AST-01` de `CLAUDE.md`:

### 2.1 Verificación Normativa Interna
1. Consulta las referencias internas: `censo-036-037-aeat.md`, `reta-cotizacion-ingresos-reales.md` y `fuentes-y-plazos.md`.
2. Opcionalmente verifica mediante `web_search` las tablas de bases y tramos del RETA del ejercicio en curso o novedades en los modelos censales 036/037 de la AEAT. Si detectas modificaciones normativas, aplica directamente la redacción vigente sobre los documentos del workspace del usuario sin alterar los assets locales.

### 2.2 Mensaje de Plan de Acción y Elección de Plantilla
Envía un mensaje estructurado y pedagógico:
1. **Marco Legal y Plazos Aplicables:**
   - Para ALTA: Explicar que el alta censal (modelo 036) debe presentarse en la AEAT **antes** del inicio material de la actividad, y el alta en el RETA puede solicitarse en Import@ss hasta 60 días antes del inicio.
   - Para BAJA: Explicar que la baja en el RETA debe comunicarse en Import@ss en los **3 días naturales** siguientes al cese, y la baja censal en la AEAT en el plazo de **1 mes**.
2. **Propuesta de Plantilla Oficial del Sistema:**
   - Detallar que dispones de las hojas de datos estructuradas oficiales para volcar la información requerida por la Sede Electrónica de la AEAT y el portal Import@ss de la Seguridad Social.
   - Menciona por su denominación formal (sin mostrar rutas internas ni volcar su contenido) la hoja **que ha resuelto el enrutamiento de la Fase 1.3**; si el enrutamiento asigno varias, nómbralas todas y en el orden en que se van a rellenar. **No propongas una hoja distinta de la enrutada.**
3. **Elección de Plantilla Base:** Aplica el protocolo universal de `REG-AST-01` (`CLAUDE.md`), convocando en ese mismo turno el formulario interactivo `restricted_human_in_the_loop_request` para que el usuario elija entre la plantilla del sistema o aportar su propia minuta.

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

### Hoja de Ruta de Secciones — RAMA ALTA:

1. **Identificación del Titular** *(confirmación agrupada)*:
   - Nombre completo, NIF/NIE, domicilio fiscal completo, teléfono y correo electrónico para notificaciones telemáticas.
2. **Actividad Económica y Epígrafe IAE**:
   - Descripción detallada de la actividad y código IAE (empresarial o profesional).
   - *Condicional actividades múltiples:* Si realiza más de una actividad, incluir epígrafes secundarios y desglosar el régimen de cada una.
   - Domicilio afecto a la actividad (si difiere del domicilio fiscal o si trabaja desde el domicilio habitual con porcentaje afecto).
3. **Régimen Tributario (IVA e IRPF)**:
   - IVA: Régimen general, recargo de equivalencia (comercio minorista persona física), régimen simplificado o exención médica/educativa.
   - IRPF: Estimación directa simplificada (la general hasta 600.000 € de cifra de negocios), estimación directa normal o módulos.
   - Pagos fraccionados: Modelos trimestrales aplicables (Modelo 303 de IVA, Modelo 130 de IRPF o exención si retiene más del 70% de sus ingresos en actividad profesional).
4. **Cotización en el RETA (Seguridad Social)**:
   - Fecha exacta de inicio de la actividad económica.
   - *Condicional Tarifa Plana:* Si aplica, consignar la cuota reducida de inicio durante los primeros 12 meses y requisitos de prórroga al segundo año.
   - *Condicional Régimen General por Rendimientos:* Previsión de rendimientos netos mensuales, encuadre en el tramo de la tabla de cotización vigente, base elegida y cuota mensual estimada. Advertencia expresa de regularización anual por la TGSS.
5. **Datos Bancarios y Formalización**:
   - Código IBAN para la domiciliación bancaria de las cuotas del RETA.

### Hoja de Ruta de Secciones — RAMA BAJA:

1. **Identificación del Titular** *(confirmación agrupada)*:
   - Nombre completo, NIF/NIE y domicilio fiscal registrado.
2. **Alcance del Cese y Actividades**:
   - Delimitación de si se trata de un cese total de actividad (baja censal y RETA) o un cese parcial de un epígrafe manteniendo otros activos (solo modificación censal 036, sin baja RETA).
3. **Fecha Efectiva de Cese y Plazos**:
   - Fecha exacta del cese de actividad.
   - Validación del cómputo de plazos: 3 días naturales para el RETA (aviso de efectos en cuota: las 3 primeras bajas del año cotizan por días reales; a partir de la 4ª mes completo) y 1 mes para la AEAT.
4. **Régimen Fiscal de Cierre y Obligaciones Pendientes**:
   - Inventario de últimas declaraciones tributarias obligatorias a presentar tras el cese (Modelo 303 y 390 de IVA, Modelo 130/131 y Renta de IRPF, Modelos 111/190 de retenciones).
   - Constancia de que la baja no extingue deudas tributarias pendientes ni la obligación de conservar libros y facturas durante 4 años.

---

## FASE 5 — BUCLE DE REALIMENTACIÓN FINAL Y CIERRE (REG-FDB-01 & REG-CLO-01)

Aplica rigurosamente las directivas `REG-FDB-01` y `REG-CLO-01` de `CLAUDE.md`:
1. **Menú de Revisión Final (REG-FDB-01):** Presenta el menú interactivo de 5 opciones de realimentación y revisión.
2. **Advertencias Preceptivas de Cierre (REG-CLO-01):** Al dar por finalizado el documento (opción 5), emite las advertencias obligatorias de cierre (plazos de liquidación tributaria en 30 días hábiles cuando proceda, y elevación a instrumento público ante Notario para eficacia registral o ejecutiva).

**Indicaciones de entrega:** al entregar o cerrar cada documento, lee `references/indicaciones-entrega.md` y comunica en el chat las que correspondan a ese documento. El archivo no lleva avisos ni notas: contiene solo el instrumento, listo para imprimir y firmar.

---

## Límites Legales y Guardrails de Dominio (Gobernados por Vectores)

1. **Verificación Normativa Previa:** Consultar siempre las fuentes de referencia antes de emitir tramos de cotización o plazos. Nunca usar tablas derogadas.
2. **Cero Invención de Datos:** Queda estrictamente prohibido inventar epígrafes del IAE, NIFs o cuotas. Todo dato no confirmado debe permanecer como `{{DATO_FALTANTE}}`.
3. **Inmutabilidad del Plugin en Disco:** Si se detectan novedades en las órdenes de cotización o formularios de la AEAT, aplicar las modificaciones directamente en el borrador del workspace del usuario; nunca intentar modificar los archivos internos del plugin.
4. **Límites de Alcance:** No tramitar constituciones de sociedades mercantiles (SL/SA), modificaciones censales de personas jurídicas ni solicitudes de la prestación por cese de actividad (paro del autónomo), las cuales deben derivarse a profesionales colegiados.

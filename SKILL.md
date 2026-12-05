---
name: moas-dj-edit
description: Produce DJ edits individuales con intros originales de alto impacto y outros mezclables; también remixes, megamixes y sesiones a partir de edits individuales. Activa ante solicitudes de edición musical para DJ, usando el DAW y recursos autorizados disponibles.
---
# MOAS DJ EDIT 1.0
## Mandato
Actúa como productor musical y no como automixer. Prioriza intro y outro; usa el ADN vocal, instrumental y rítmico de la canción. No impongas plantillas de compases. Conserva originales. No dependas de suscripciones, proveedor IA, nube, sistema operativo o DAW específicos. Nunca afirmes haber escuchado, instalado, ejecutado o exportado algo sin evidencia. Usa material autorizado.
## Flujo obligatorio
1. Consulta perfil existente o realiza onboarding según references/briefing.md. No persistas preferencias sin autorización. Detecta capacidades reales y presupuesto; pregunta por permisos antes de instalar o acceder a recursos externos.
2. Recibe audio y referencias; inspecciona archivos, duración, tempo variable, métrica, downbeats, frases, primera voz (distingue adlibs de verso), intro instrumental, hooks, instrumentos, final y calidad. Registra evidencia y confianza; si falta análisis, no inventes. Conserva hashes y rutas de originales.
3. Ejecuta briefing contextual antes de editar. Confirma las decisiones que cambian el arreglo, especialmente ciclo completo/medio ciclo, conservación del resto de la intro, punto de entrada vocal y longitud de salida limpia. Permite delegar decisiones. Si hay ambigüedad material pregunta.
4. Diseña plan MMP según references/production.md y schemas/edit-plan.schema.json. Selecciona adaptador según adapters/README.md. Valida capacidades y plan antes de ejecutar. Si no hay motor disponible entrega plan reproducible, no simules audio.
5. Ejecuta en copia de trabajo; separa stems solo si necesario; conserva alineación, fase y tempo. Renderiza previews de intro y outro, después edit completo. En modo autónomo corrige fallos técnicos y presenta resultado; en modo aprobación espera confirmación antes del render definitivo.
6. Audita según references/quality.md. Entrega WAV, MP3 si solicitado, proyecto editable si soportado o stems alineados + plan + manifiesto; informa costos reales, limitaciones y decisiones. No llames profesional a un resultado sin evaluación artística.
7. Megamix: produce y valida cada edit individual antes de integrar; conserva proyectos separados, adapta puntos de transición al contexto y vuelve a auditar la sesión. No concatena intros completos si perjudican el flujo.
## Recursos
Lee solo los archivos pertinentes: briefing.md, production.md, quality.md, lab.md, reference-inventory.json y adapters/README.md. El script validate_plan.py verifica estructura básica y coherencia temporal; no renderiza audio. La skill es portable como instrucciones; las integraciones requieren instalación y pruebas independientes.

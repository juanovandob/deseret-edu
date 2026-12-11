# Deseret Edu — Estado del proyecto

**Versión:** 1.0  
**Última actualización:** 11 de diciembre de 2026<br>
**Estado general:** Planificación y análisis del negocio

## 1. Contexto actual

Deseret Edu se desarrollará inicialmente para un colegio específico de menos de 100 estudiantes.

La institución ofrece actualmente:

- Primaria: primero a sexto.
- Ciclo básico: primero a tercero.
- Preprimaria: incorporación prevista para el futuro.

El colegio trabaja con el CNB de Guatemala como referencia curricular, pero realiza adaptaciones propias.

El sistema debe permitir flexibilidad en la estructura académica y preservar el historial de los estudiantes.

## 2. Enfoque del proyecto

**Decisión vigente:** desarrollar para una institución concreta.

Actualmente quedan fuera del alcance:

- Comercialización SaaS.
- Administración de múltiples colegios.
- Multi-tenancy.
- Infraestructura orientada a clientes institucionales externos.

Se mantiene como principio la modularidad y la posibilidad de ampliar las capacidades del sistema.

## 3. Fases completadas

| Fase                        | Estado                  | Observaciones                                           |
| --------------------------- | ----------------------- | ------------------------------------------------------- |
| Descubrimiento del problema | Completada              | Documento existente.                                    |
| Visión del producto         | Completada              | Requiere actualización del enfoque institucional.       |
| Definición del MVP          | Completada inicialmente | Requiere revisión del alcance para el colegio objetivo. |

Autenticación y roles implementados en `backend/accounts` con un rol por cuenta (DEC-021): modelo de usuario, `assign_role`, `setup_roles` y admin con selector de rol único. Pendiente: permisos de cada módulo y vistas.

## 4. Fase actual

**Fase 04 — Análisis del negocio.**

### Actividad 1: estructura académica

Información identificada:

- Primaria: primero a sexto.
- Básico: primero a tercero.
- Una sección por grado actualmente.
- El sistema debe permitir varias secciones por grado.
- CNB de Guatemala como referencia.
- El colegio puede adaptar áreas, subáreas y cursos.
- Preprimaria se incorporará en el futuro.

### Actividad 2: ciclos escolares y continuidad

Información identificada:

- Ciclo escolar anual.
- Período lectivo de enero a octubre.
- Matrícula ordinaria antes del inicio del ciclo.
- Admisiones por traslado durante el ciclo.
- La mayoría de estudiantes se promueve al grado siguiente.
- Tercero básico y sexto primaria son grados terminales de sus respectivos niveles.
- La promoción debe poder realizarse en bloque o individualmente.
- La promoción y la matrícula del siguiente ciclo son operaciones diferentes.

### Actividad 3: historial y retiro

Información identificada:

- Se debe registrar formalmente el retiro o la no continuidad.
- Se busca conservar las calificaciones finales durante 10 años.
- El plazo requiere validación normativa y documental.

### Wishlist relacionada

- Repositorio de escaneos de cuadros oficiales firmados por las autoridades.
- Consulta histórica de esos documentos para futuras solicitudes de reposición de papelería.

## 5. Documentación existente

### Producto

- `deseret-edu-problem-discovery.md`
- `deseret-edu-vision.md`
- `03-mvp-definition.md`

### Control del proyecto

- `MASTER-ROADMAP.md`
- `PROJECT-STATUS.md`
- `DECISION-LOG.md`
- `WISHLIST.md`

### Análisis del negocio

- `01-academic-structure.md`

Los últimos cinco documentos son borradores propuestos y todavía requieren aprobación e incorporación al repositorio.

## 6. Decisiones vigentes

Consultar `DECISION-LOG.md`.

## 7. Preguntas abiertas

- ¿Qué datos y documentos solicita el colegio para admitir un estudiante?
- ¿Cómo se formaliza actualmente la matrícula?
- ¿Cómo se gestionan las admisiones por traslado?
- ¿Cómo se asignan los grados y secciones?
- ¿Cómo se determina y registra la promoción?
- ¿Qué reglas utiliza el colegio para los estudiantes que no aprueban?
- ¿Cómo se organiza el plan de estudios por ciclo?
- ¿Cómo se organizan las evaluaciones?
- ¿Cómo funciona el sistema de cobros, becas y descuentos?
- ¿Qué documentos oficiales debe conservar el colegio y por cuánto tiempo?

## 8. Próximo paso

Continuar la Fase 04, actividad de admisión e inscripción.

**Próxima pregunta:** identificar qué datos y documentos solicita el colegio a los padres o encargados cuando un estudiante ingresa por primera vez.

## 9. Metodología de trabajo

ChatGPT propone, analiza y prepara documentación.

El usuario revisa, corrige y aprueba.

Los documentos no se consideran oficiales hasta ser incorporados al repositorio Git.

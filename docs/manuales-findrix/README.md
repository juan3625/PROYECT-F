# Entrega documental SENA — Findrix

Esta carpeta contiene la actualización de documentación realizada con base en la guía SENA `Manuales técnicos de la aplicación` y las observaciones del instructor.

## Entregables

- `Manual-Usuario-Findrix-SENA.docx`: manual de usuario con la estructura oficial y marcadores U-01 a U-15.
- `Manual-Tecnico-Findrix-SENA.docx`: manual técnico con la estructura oficial y marcadores T-01 a T-17.
- `Tablero-Findrix-SENA.xlsx`: tablero Kanban con Pendiente, En progreso, En revisión y Hecho.
- `Metricas-y-defectos-Findrix-SENA.xlsx`: métricas, reporte de defectos y checklist de cierre.
- `Backup-estructural-Findrix-2026-12-03.sql`: esquema y migraciones disponibles, sin filas reales de producción.
- `diagramas-findrix.mmd`: fuente conjunta de diagramas.
- `01-arquitectura.mmd`, `02-casos-uso.mmd`, `03-secuencia-admin.mmd`: fuentes editables de diagramas.
- `rendered/`: versiones PNG para insertar en los manuales.

## Cómo completar las capturas

1. Abra cada manual en Word.
2. Busque los cuadros amarillos `[CAPTURA U-XX]` o `[CAPTURA T-XX]`.
3. Tome la captura indicada en el texto del cuadro.
4. Pegue la imagen dentro del cuadro o inmediatamente debajo del cuadro.
5. Mantenga el código de evidencia en el pie de imagen.
6. No incluya contraseñas, JWT, Client Secret, claves VAPID ni datos financieros reales.

## Pendientes que no deben inventarse

- Nombre y rol de las personas que elaboran, revisan y aprueban.
- Contacto, horario y tiempos de la mesa de ayuda.
- Frecuencia, responsable, ubicación y RTO/RPO del backup.
- Resultados de casos de prueba todavía no ejecutados.
- Defectos adicionales que no hayan sido reproducidos.
- Validación final de la instructora.

## Alcance del respaldo

El archivo `Backup-estructural-Findrix-2026-12-03.sql` permite reconstruir la estructura conocida de Findrix en una base PostgreSQL vacía. No es un `pg_dump` de `findrix-db` y no contiene usuarios, movimientos, metas, préstamos, tokens ni suscripciones reales. Para una copia completa con datos se debe ejecutar `pg_dump` desde un entorno autorizado con acceso a la base correspondiente.

## Funcionalidad administrativa implementada

- Migración: `findrix_backend/sql/migrations/005_administracion_usuarios.sql`.
- Panel: `/mas/administracion`.
- API: `GET /api/admin/usuarios` y `PATCH /api/admin/usuarios/:id/activo`.
- Rol: `usuario` o `administrador`.
- Reglas: backend valida el rol, las cuentas inactivas no ingresan, no se puede desactivar la propia cuenta ni el último administrador activo.
- Edición de metas: el botón `Editar` y el endpoint `PUT /api/metas-ahorro/:id` están disponibles para usuarios autenticados sobre sus propias metas; la validación de propiedad permanece en el backend.

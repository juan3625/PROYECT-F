# Evidencia de backup y restauración PostgreSQL — Findrix

## 1. Identificación

**Proyecto:** Findrix  
**Base de datos respaldada:** `findrix`  
**Base de datos de prueba:** `findrix_restauracion`  
**Fecha de ejecución:** `[DD/MM/AAAA]`  
**Herramienta utilizada:** pgAdmin  
**Responsable:** `[PENDIENTE: nombre del integrante]`  

> No registrar contraseñas, tokens, claves VAPID, Client Secret ni información financiera sensible.

---

## 2. Objetivo

Comprobar que la base de datos actual de Findrix puede respaldarse y restaurarse correctamente en una base PostgreSQL independiente, sin modificar ni poner en riesgo la base original.

---

## 3. Backup generado — Evidencia T-15

### Procedimiento ejecutado

1. Se seleccionó la base de datos original `findrix` en pgAdmin.
2. Se utilizó la opción **Backup...**.
3. Se seleccionó el formato `Custom or tar`.
4. Se incluyeron las secciones `Pre-data`, `Data` y `Post-data`.
5. El archivo se guardó con el nombre:

```text
findrix_backup_[FECHA].backup
```

### Resultado esperado

El backup debe finalizar correctamente y el archivo debe existir con un tamaño mayor que `0 KB`.

### Captura T-15 — Backup generado

**Insertar aquí la captura que muestre:**

- El archivo `.backup` en la carpeta donde fue guardado.
- El nombre completo del archivo.
- El tamaño del archivo.
- Si es posible, el mensaje de finalización correcta de pgAdmin.
- No mostrar contraseñas ni secretos.

> **[PEGAR AQUÍ LA CAPTURA T-15: BACKUP GENERADO]**

**Descripción de la evidencia:**  
El archivo de respaldo fue generado desde la base `findrix` utilizando pgAdmin y quedó almacenado en `[ubicación no sensible o ruta local]`.

**Resultado:** `[PENDIENTE / Exitoso / Fallido]`

---

## 4. Restauración validada — Evidencia T-16

### Procedimiento ejecutado

1. Se creó una base de datos vacía llamada `findrix_restauracion`.
2. Se seleccionó la opción **Restore...**.
3. Se eligió el archivo `findrix_backup_[FECHA].backup`.
4. Se utilizó el formato `Custom or tar`.
5. Se ejecutó la restauración sin utilizar la base original.

### Tablas que deben comprobarse

- `usuario`
- `categoria`
- `gasto`
- `ingreso`
- `meta_ahorro`
- `prestamo`
- `recuperacion_contrasena`
- `notificacion_suscripcion`

### Consulta opcional de comprobación

Desde el **Query Tool** de la base `findrix_restauracion`, ejecutar:

```sql
SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
ORDER BY table_name;
```

Si se desea comprobar cantidades sin mostrar los datos, ejecutar consultas de conteo como:

```sql
SELECT 'usuario' AS tabla, COUNT(*) AS registros FROM usuario
UNION ALL
SELECT 'categoria', COUNT(*) FROM categoria
UNION ALL
SELECT 'gasto', COUNT(*) FROM gasto
UNION ALL
SELECT 'ingreso', COUNT(*) FROM ingreso
UNION ALL
SELECT 'meta_ahorro', COUNT(*) FROM meta_ahorro
UNION ALL
SELECT 'prestamo', COUNT(*) FROM prestamo
UNION ALL
SELECT 'recuperacion_contrasena', COUNT(*) FROM recuperacion_contrasena
UNION ALL
SELECT 'notificacion_suscripcion', COUNT(*) FROM notificacion_suscripcion;
```

### Captura T-16 — Restauración validada

**Insertar aquí la captura que muestre:**

- La base `findrix_restauracion` en pgAdmin.
- Las tablas restauradas dentro de `Schemas → public → Tables`.
- El resultado exitoso de la restauración o la consulta de comprobación.
- No mostrar valores de columnas, correos, tokens ni información financiera.

> **[PEGAR AQUÍ LA CAPTURA T-16: RESTAURACIÓN VALIDADA]**

**Descripción de la evidencia:**  
El backup se restauró en la base independiente `findrix_restauracion` y se verificó la existencia de las tablas principales de Findrix.

**Resultado:** `[PENDIENTE / Exitoso / Fallido]`

---

## 5. Resultado final

| Verificación | Resultado | Evidencia |
|---|---|---|
| Backup creado | `[PENDIENTE]` | T-15 |
| Archivo con tamaño mayor que 0 KB | `[PENDIENTE]` | T-15 |
| Base de prueba creada | `[PENDIENTE]` | T-16 |
| Restauración ejecutada | `[PENDIENTE]` | T-16 |
| Tablas principales verificadas | `[PENDIENTE]` | T-16 |
| Base original modificada | No debe modificarse | T-16 |

### Conclusión

`[Escribir después de la prueba:]` El backup de Findrix `[se creó / no se pudo crear]` y la restauración en `findrix_restauracion` `[fue validada / quedó pendiente]`.

---

## 6. Datos todavía pendientes de definir

Estos datos no deben inventarse y deben permanecer como `[PENDIENTE]` hasta que el equipo los acuerde:

- Frecuencia del backup.
- Responsable permanente.
- Ubicación oficial de almacenamiento.
- Tiempo de retención.
- RTO — tiempo objetivo de recuperación.
- RPO — pérdida máxima de datos aceptable.

---

## 7. Lista de entrega

- [ ] Archivo `.backup` generado.
- [ ] Captura T-15 tomada.
- [ ] Base `findrix_restauracion` creada.
- [ ] Backup restaurado en la base de prueba.
- [ ] Captura T-16 tomada.
- [ ] Capturas insertadas en `Manual-Tecnico-Findrix-SENA.docx`.
- [ ] Excel actualizado después de comprobar la restauración.
- [ ] No se incluyeron contraseñas ni secretos.

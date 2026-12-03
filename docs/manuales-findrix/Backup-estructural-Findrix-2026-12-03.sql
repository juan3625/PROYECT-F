-- Findrix — respaldo estructural de la aplicación
-- Fecha de generación: 2026-12-03
--
-- ALCANCE:
-- Este archivo contiene únicamente la estructura conocida del repositorio:
-- schema.sql y las migraciones 001 a 005.
-- NO contiene filas reales de usuarios, gastos, ingresos, metas, préstamos,
-- tokens, suscripciones ni datos de la base findrix-db de Render.
-- Por tanto, NO sustituye un pg_dump de una base de datos con datos.
--
-- USO:
-- 1. Crear una base PostgreSQL vacía.
-- 2. Ejecutar este archivo completo desde pgAdmin o psql.
-- 3. Verificar las tablas creadas.
--
-- Las secciones conservan el orden de instalación recomendado.

-- ================================================================
-- FUENTE: findrix_backend/sql/schema.sql
-- ================================================================


-- ================================================================
-- INICIO: schema.sql
-- ================================================================

-- Findrix — Esquema completo de PostgreSQL para la aplicación actualizada
-- Instalación limpia: ejecutar este archivo y luego las migraciones numeradas.
-- Las contraseñas siempre se almacenan como hash bcrypt; nunca en texto plano.

CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS usuario (
  id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  nombre              TEXT NOT NULL,
  correo              TEXT NOT NULL UNIQUE,
  contrasena          TEXT,
  google_sub          TEXT UNIQUE,
  correo_verificado   BOOLEAN NOT NULL DEFAULT false,
  rol                 TEXT NOT NULL DEFAULT 'usuario',
  activo              BOOLEAN NOT NULL DEFAULT true,
  actualizado_en      TIMESTAMPTZ NOT NULL DEFAULT now(),
  creado_en           TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT chk_usuario_metodo_acceso
    CHECK (contrasena IS NOT NULL OR google_sub IS NOT NULL)
);

-- Categorías propias de cada usuario.
CREATE TABLE IF NOT EXISTS categoria (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id  UUID NOT NULL REFERENCES usuario(id) ON DELETE CASCADE,
  nombre      TEXT NOT NULL,
  tipo        TEXT NOT NULL CHECK (tipo IN ('gasto', 'ingreso')),
  icono       TEXT NOT NULL,
  color       TEXT NOT NULL,
  creado_en   TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_categoria_usuario
  ON categoria(usuario_id);

CREATE TABLE IF NOT EXISTS gasto (
  id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id          UUID NOT NULL REFERENCES usuario(id) ON DELETE CASCADE,
  categoria_id        UUID NOT NULL REFERENCES categoria(id),
  monto               NUMERIC(14, 2) NOT NULL CHECK (monto > 0),
  descripcion         TEXT NOT NULL,
  fecha               DATE NOT NULL,
  es_pago_pendiente   BOOLEAN NOT NULL DEFAULT false,
  estado              TEXT NOT NULL CHECK (estado IN ('pendiente', 'pagado')),
  prioridad           TEXT NOT NULL CHECK (prioridad IN ('alta', 'media', 'baja')),
  fecha_vencimiento   DATE,
  creado_en           TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT chk_gasto_vencimiento_coherente
    CHECK (
      (es_pago_pendiente = true AND fecha_vencimiento IS NOT NULL)
      OR
      (es_pago_pendiente = false AND fecha_vencimiento IS NULL)
    )
);

CREATE INDEX IF NOT EXISTS idx_gasto_usuario
  ON gasto(usuario_id);

CREATE INDEX IF NOT EXISTS idx_gasto_fecha
  ON gasto(usuario_id, fecha DESC);

CREATE INDEX IF NOT EXISTS idx_gasto_pendiente_vencimiento
  ON gasto(usuario_id, fecha_vencimiento)
  WHERE es_pago_pendiente = true AND estado = 'pendiente';

CREATE TABLE IF NOT EXISTS ingreso (
  id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id    UUID NOT NULL REFERENCES usuario(id) ON DELETE CASCADE,
  categoria_id  UUID NOT NULL REFERENCES categoria(id),
  monto         NUMERIC(14, 2) NOT NULL CHECK (monto > 0),
  descripcion   TEXT NOT NULL,
  fecha         DATE NOT NULL,
  creado_en     TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_ingreso_usuario
  ON ingreso(usuario_id);

CREATE INDEX IF NOT EXISTS idx_ingreso_fecha
  ON ingreso(usuario_id, fecha DESC);

CREATE TABLE IF NOT EXISTS meta_ahorro (
  id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id    UUID NOT NULL REFERENCES usuario(id) ON DELETE CASCADE,
  nombre        TEXT NOT NULL,
  monto_actual  NUMERIC(14, 2) NOT NULL DEFAULT 0 CHECK (monto_actual >= 0),
  monto_meta    NUMERIC(14, 2) NOT NULL CHECK (monto_meta > 0),
  fecha_meta    DATE,
  icono         TEXT NOT NULL,
  creado_en     TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT chk_meta_monto_actual_no_supera_meta
    CHECK (monto_actual <= monto_meta)
);

CREATE INDEX IF NOT EXISTS idx_meta_ahorro_usuario
  ON meta_ahorro(usuario_id);

CREATE TABLE IF NOT EXISTS prestamo (
  id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id    UUID NOT NULL REFERENCES usuario(id) ON DELETE CASCADE,
  nombre        TEXT NOT NULL,
  monto_actual  NUMERIC(14, 2) NOT NULL DEFAULT 0 CHECK (monto_actual >= 0),
  monto_total   NUMERIC(14, 2) NOT NULL CHECK (monto_total > 0),
  tipo          TEXT NOT NULL CHECK (tipo IN ('presto', 'debo')),
  icono         TEXT NOT NULL,
  creado_en     TIMESTAMPTZ NOT NULL DEFAULT now(),
  CONSTRAINT chk_prestamo_monto_actual_no_supera_total
    CHECK (monto_actual <= monto_total)
);

CREATE INDEX IF NOT EXISTS idx_prestamo_usuario
  ON prestamo(usuario_id);

CREATE INDEX IF NOT EXISTS idx_prestamo_progreso
  ON prestamo(usuario_id, monto_actual, monto_total);

-- Tokens de recuperación: solo se guarda token_hash, nunca el token original.
CREATE TABLE IF NOT EXISTS recuperacion_contrasena (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id  UUID NOT NULL REFERENCES usuario(id) ON DELETE CASCADE,
  token_hash  TEXT NOT NULL UNIQUE,
  expira_en   TIMESTAMPTZ NOT NULL,
  usado_en    TIMESTAMPTZ,
  creado_en   TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_recuperacion_contrasena_usuario
  ON recuperacion_contrasena(usuario_id);

CREATE INDEX IF NOT EXISTS idx_recuperacion_contrasena_activo
  ON recuperacion_contrasena(token_hash, expira_en, usado_en);

-- Suscripciones Web Push por usuario y dispositivo.
CREATE TABLE IF NOT EXISTS notificacion_suscripcion (
  id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id          UUID NOT NULL REFERENCES usuario(id) ON DELETE CASCADE,
  endpoint            TEXT NOT NULL UNIQUE,
  p256dh              TEXT NOT NULL,
  auth                TEXT NOT NULL,
  dias_anticipacion   INTEGER NOT NULL DEFAULT 1 CHECK (dias_anticipacion IN (0, 1, 2, 3, 7)),
  creada_en           TIMESTAMPTZ NOT NULL DEFAULT now(),
  actualizada_en      TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_notificacion_suscripcion_usuario
  ON notificacion_suscripcion(usuario_id);

COMMENT ON TABLE usuario IS 'Cuentas locales con bcrypt o cuentas vinculadas con Google';
COMMENT ON TABLE recuperacion_contrasena IS 'Tokens hash de un solo uso para restablecer contraseñas';
COMMENT ON TABLE notificacion_suscripcion IS 'Suscripciones Web Push por usuario y dispositivo';


-- FIN: schema.sql

-- ================================================================
-- INICIO: migrations/001_recuperacion_contrasena.sql
-- ================================================================

-- Migración aditiva: no elimina ni modifica datos existentes.
CREATE TABLE IF NOT EXISTS recuperacion_contrasena (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id UUID NOT NULL REFERENCES usuario(id) ON DELETE CASCADE,
  token_hash TEXT NOT NULL UNIQUE,
  expira_en TIMESTAMPTZ NOT NULL,
  usado_en TIMESTAMPTZ,
  creado_en TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_recuperacion_contrasena_usuario
  ON recuperacion_contrasena(usuario_id);

CREATE INDEX IF NOT EXISTS idx_recuperacion_contrasena_activo
  ON recuperacion_contrasena(token_hash, expira_en, usado_en);


-- FIN: migrations/001_recuperacion_contrasena.sql

-- ================================================================
-- INICIO: migrations/002_auth_google.sql
-- ================================================================

-- Migración aditiva para cuentas Google. No elimina ni modifica credenciales existentes.
ALTER TABLE usuario
  ALTER COLUMN contrasena DROP NOT NULL;

ALTER TABLE usuario
  ADD COLUMN IF NOT EXISTS google_sub TEXT,
  ADD COLUMN IF NOT EXISTS correo_verificado BOOLEAN NOT NULL DEFAULT false;

CREATE UNIQUE INDEX IF NOT EXISTS uq_usuario_google_sub
  ON usuario(google_sub)
  WHERE google_sub IS NOT NULL;


-- FIN: migrations/002_auth_google.sql

-- ================================================================
-- INICIO: migrations/003_notificacion_suscripcion.sql
-- ================================================================

-- Migración aditiva para Web Push. No elimina datos existentes.
CREATE TABLE IF NOT EXISTS notificacion_suscripcion (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id UUID NOT NULL REFERENCES usuario(id) ON DELETE CASCADE,
  endpoint TEXT NOT NULL UNIQUE,
  p256dh TEXT NOT NULL,
  auth TEXT NOT NULL,
  dias_anticipacion INTEGER NOT NULL DEFAULT 1 CHECK (dias_anticipacion IN (0, 1, 2, 3, 7)),
  creada_en TIMESTAMPTZ NOT NULL DEFAULT now(),
  actualizada_en TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_notificacion_suscripcion_usuario
  ON notificacion_suscripcion(usuario_id);


-- FIN: migrations/003_notificacion_suscripcion.sql

-- ================================================================
-- INICIO: migrations/004_integridad_app_actualizada.sql
-- ================================================================

-- Migración aditiva para instalaciones existentes.
-- No elimina tablas ni datos. Las restricciones se agregan como NOT VALID para
-- no bloquear una base que ya tenga registros históricos; se validan después
-- de corregir cualquier fila reportada.

BEGIN;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_constraint
    WHERE conname = 'chk_usuario_metodo_acceso'
      AND conrelid = 'usuario'::regclass
  ) THEN
    ALTER TABLE usuario
      ADD CONSTRAINT chk_usuario_metodo_acceso
      CHECK (contrasena IS NOT NULL OR google_sub IS NOT NULL)
      NOT VALID;
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_constraint
    WHERE conname = 'chk_gasto_vencimiento_coherente'
      AND conrelid = 'gasto'::regclass
  ) THEN
    ALTER TABLE gasto
      ADD CONSTRAINT chk_gasto_vencimiento_coherente
      CHECK (
        (es_pago_pendiente = true AND fecha_vencimiento IS NOT NULL)
        OR
        (es_pago_pendiente = false AND fecha_vencimiento IS NULL)
      ) NOT VALID;
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_constraint
    WHERE conname = 'chk_meta_monto_actual_no_supera_meta'
      AND conrelid = 'meta_ahorro'::regclass
  ) THEN
    ALTER TABLE meta_ahorro
      ADD CONSTRAINT chk_meta_monto_actual_no_supera_meta
      CHECK (monto_actual >= 0 AND monto_actual <= monto_meta)
      NOT VALID;
  END IF;
END $$;

DO $$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM pg_constraint
    WHERE conname = 'chk_prestamo_monto_actual_no_supera_total'
      AND conrelid = 'prestamo'::regclass
  ) THEN
    ALTER TABLE prestamo
      ADD CONSTRAINT chk_prestamo_monto_actual_no_supera_total
      CHECK (monto_actual >= 0 AND monto_actual <= monto_total)
      NOT VALID;
  END IF;
END $$;

CREATE INDEX IF NOT EXISTS idx_gasto_pendiente_vencimiento
  ON gasto(usuario_id, fecha_vencimiento)
  WHERE es_pago_pendiente = true AND estado = 'pendiente';

CREATE INDEX IF NOT EXISTS idx_prestamo_progreso
  ON prestamo(usuario_id, monto_actual, monto_total);

COMMIT;

-- Para revisar filas históricas que no cumplan las reglas antes de validar:
-- SELECT id FROM usuario WHERE contrasena IS NULL AND google_sub IS NULL;
-- SELECT id FROM gasto
-- WHERE NOT ((es_pago_pendiente = true AND fecha_vencimiento IS NOT NULL)
--       OR (es_pago_pendiente = false AND fecha_vencimiento IS NULL));
--
-- SELECT id FROM meta_ahorro WHERE monto_actual < 0 OR monto_actual > monto_meta;
-- SELECT id FROM prestamo WHERE monto_actual < 0 OR monto_actual > monto_total;
--
-- Cuando las consultas anteriores no devuelvan filas, validar manualmente:
-- ALTER TABLE usuario VALIDATE CONSTRAINT chk_usuario_metodo_acceso;
-- ALTER TABLE gasto VALIDATE CONSTRAINT chk_gasto_vencimiento_coherente;
-- ALTER TABLE meta_ahorro VALIDATE CONSTRAINT chk_meta_monto_actual_no_supera_meta;
-- ALTER TABLE prestamo VALIDATE CONSTRAINT chk_prestamo_monto_actual_no_supera_total;


-- FIN: migrations/004_integridad_app_actualizada.sql

-- ================================================================
-- INICIO: migrations/005_administracion_usuarios.sql
-- ================================================================

-- Findrix — Administración de usuarios
-- Migración segura: no elimina datos existentes.

ALTER TABLE usuario
  ADD COLUMN IF NOT EXISTS rol TEXT NOT NULL DEFAULT 'usuario',
  ADD COLUMN IF NOT EXISTS activo BOOLEAN NOT NULL DEFAULT true,
  ADD COLUMN IF NOT EXISTS actualizado_en TIMESTAMPTZ NOT NULL DEFAULT now();

ALTER TABLE usuario
  DROP CONSTRAINT IF EXISTS chk_usuario_rol;

ALTER TABLE usuario
  ADD CONSTRAINT chk_usuario_rol
  CHECK (rol IN ('usuario', 'administrador'));

CREATE INDEX IF NOT EXISTS idx_usuario_activo ON usuario(activo);
CREATE INDEX IF NOT EXISTS idx_usuario_rol ON usuario(rol);

COMMENT ON COLUMN usuario.rol IS 'Rol de acceso: usuario o administrador';
COMMENT ON COLUMN usuario.activo IS 'Permite bloquear una cuenta sin eliminar sus datos';

-- Para designar el primer administrador, ejecutar manualmente y de forma controlada:
-- UPDATE usuario SET rol = 'administrador' WHERE correo = 'correo-del-administrador';


-- FIN: migrations/005_administracion_usuarios.sql

-- FIN DEL RESPALDO ESTRUCTURAL. No contiene datos de tablas.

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

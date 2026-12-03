-- Registra cada abono efectivo a una meta para calcular el dinero disponible del mes.
-- Migración aditiva: no elimina ni modifica datos existentes.

BEGIN;

CREATE TABLE IF NOT EXISTS abono_meta (
  id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  usuario_id  UUID NOT NULL REFERENCES usuario(id) ON DELETE CASCADE,
  meta_id     UUID NOT NULL REFERENCES meta_ahorro(id) ON DELETE CASCADE,
  monto       NUMERIC(14, 2) NOT NULL CHECK (monto > 0),
  fecha       DATE NOT NULL DEFAULT CURRENT_DATE,
  creado_en   TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_abono_meta_usuario_fecha
  ON abono_meta(usuario_id, fecha DESC);

CREATE INDEX IF NOT EXISTS idx_abono_meta_meta
  ON abono_meta(meta_id, fecha DESC);

COMMENT ON TABLE abono_meta IS 'Historial de dinero apartado en metas de ahorro';

COMMIT;

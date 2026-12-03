import pg from "pg";
import "dotenv/config";

pg.types.setTypeParser(1082, (valor) => valor);

const { Pool } = pg;

export const pool = new Pool({
  connectionString: process.env.DATABASE_URL,
});

export async function prepararTablasAplicacion() {
  await pool.query(`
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
  `);
  console.log("Tablas adicionales de Findrix verificadas correctamente.");
}

pool.on("error", (err) => {
  // Error en un cliente inactivo del pool: no debe tumbar el proceso.
  console.error("Error inesperado en el pool de PostgreSQL", err);
});

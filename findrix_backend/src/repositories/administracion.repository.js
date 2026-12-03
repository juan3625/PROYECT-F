import { pool } from "../config/db.js";

const COLUMNAS_ADMIN = `id, nombre, correo, google_sub, correo_verificado,
  rol, activo, creado_en, actualizado_en`;

function aCamel(row) {
  return {
    id: row.id,
    nombre: row.nombre,
    correo: row.correo,
    tieneGoogle: Boolean(row.google_sub),
    correoVerificado: Boolean(row.correo_verificado),
    rol: row.rol,
    activo: Boolean(row.activo),
    creadoEn: row.creado_en,
    actualizadoEn: row.actualizado_en,
  };
}

export async function listarUsuarios() {
  const { rows } = await pool.query(
    `SELECT ${COLUMNAS_ADMIN}
     FROM usuario
     ORDER BY creado_en DESC`
  );
  return rows.map(aCamel);
}

export async function buscarPorId(id) {
  const { rows } = await pool.query(
    `SELECT ${COLUMNAS_ADMIN} FROM usuario WHERE id = $1`,
    [id]
  );
  return rows[0] ? aCamel(rows[0]) : null;
}

export async function cambiarEstado(id, activo) {
  const { rows } = await pool.query(
    `UPDATE usuario
     SET activo = $2, actualizado_en = now()
     WHERE id = $1
     RETURNING ${COLUMNAS_ADMIN}`,
    [id, activo]
  );
  return rows[0] ? aCamel(rows[0]) : null;
}

export async function contarAdministradoresActivos() {
  const { rows } = await pool.query(
    `SELECT COUNT(*)::int AS total
     FROM usuario
     WHERE rol = 'administrador' AND activo = true`
  );
  return rows[0].total;
}

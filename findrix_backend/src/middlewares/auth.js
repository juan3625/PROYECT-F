import jwt from "jsonwebtoken";
import { ErrorApi } from "../utils/respuestas.js";
import * as administracionRepository from "../repositories/administracion.repository.js";

// Header: Authorization: Bearer <token> — obligatorio en todos los endpoints
// excepto /api/auth/*, según el contrato.
export async function requiereAuth(req, res, next) {
  const header = req.headers.authorization;
  const token = header?.startsWith("Bearer ") ? header.slice(7) : null;

  if (!token) {
    return next(new ErrorApi(401, "No se encontró un token de autenticación."));
  }

  try {
    const payload = jwt.verify(token, process.env.JWT_SECRET);
    const usuario = await administracionRepository.buscarPorId(payload.sub);
    if (!usuario || !usuario.activo) {
      return next(new ErrorApi(401, "La cuenta está desactivada o ya no existe."));
    }
    req.usuarioId = usuario.id;
    req.usuario = usuario;
    next();
  } catch {
    next(new ErrorApi(401, "Token inválido o expirado."));
  }
}

export function requiereAdmin(req, _res, next) {
  if (req.usuario?.rol !== "administrador") {
    return next(new ErrorApi(403, "Se requiere una cuenta administradora."));
  }
  next();
}

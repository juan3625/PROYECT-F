import * as administracionRepository from "../repositories/administracion.repository.js";
import { ErrorApi } from "../utils/respuestas.js";

export async function listarUsuarios() {
  return administracionRepository.listarUsuarios();
}

export async function cambiarEstado({ administradorId, usuarioId, activo }) {
  const objetivo = await administracionRepository.buscarPorId(usuarioId);
  if (!objetivo) {
    throw new ErrorApi(404, "No se encontró la cuenta indicada.");
  }

  if (administradorId === usuarioId && !activo) {
    throw new ErrorApi(400, "No puedes desactivar tu propia cuenta.");
  }

  if (objetivo.rol === "administrador" && objetivo.activo && !activo) {
    const administradoresActivos =
      await administracionRepository.contarAdministradoresActivos();
    if (administradoresActivos <= 1) {
      throw new ErrorApi(400, "Debe permanecer al menos un administrador activo.");
    }
  }

  return administracionRepository.cambiarEstado(usuarioId, activo);
}

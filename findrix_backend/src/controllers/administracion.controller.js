import Joi from "joi";
import * as administracionService from "../services/administracion.service.js";
import { asyncHandler } from "../utils/asyncHandler.js";

const estadoSchema = Joi.object({
  activo: Joi.boolean().required(),
});

export const getUsuarios = asyncHandler(async (_req, res) => {
  const usuarios = await administracionService.listarUsuarios();
  res.status(200).json(usuarios);
});

export const patchEstadoUsuario = asyncHandler(async (req, res) => {
  const { activo } = await estadoSchema.validateAsync(req.body);
  const usuario = await administracionService.cambiarEstado({
    administradorId: req.usuarioId,
    usuarioId: req.params.id,
    activo,
  });
  res.status(200).json(usuario);
});

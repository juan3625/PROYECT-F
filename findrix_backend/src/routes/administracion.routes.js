import { Router } from "express";
import { getUsuarios, patchEstadoUsuario } from "../controllers/administracion.controller.js";

export const administracionRoutes = Router();

/**
 * @openapi
 * /api/admin/usuarios:
 *   get:
 *     summary: Lista las cuentas para el panel administrativo
 *     tags: [Administración]
 *     security:
 *       - bearerAuth: []
 */
administracionRoutes.get("/usuarios", getUsuarios);

/**
 * @openapi
 * /api/admin/usuarios/{id}/activo:
 *   patch:
 *     summary: Activa o desactiva una cuenta
 *     tags: [Administración]
 *     security:
 *       - bearerAuth: []
 */
administracionRoutes.patch("/usuarios/:id/activo", patchEstadoUsuario);

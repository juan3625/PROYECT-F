import { Router } from "express";
import { getMetas, getAbonosMes, postMeta, putMeta, postAbono } from "../controllers/metaAhorro.controller.js";

export const metaAhorroRoutes = Router();

/**
 * @openapi
 * /api/metas-ahorro:
 *   get:
 *     summary: Lista las metas de ahorro del usuario
 *     tags: [Metas de ahorro]
 *   post:
 *     summary: Crea una meta de ahorro nueva
 *     tags: [Metas de ahorro]
 *     requestBody:
 *       required: true
 *       content:
 *         application/json:
 *           schema:
 *             type: object
 *             required: [nombre, montoMeta, icono]
 *             properties:
 *               nombre:
 *                 type: string
 *                 example: Vacaciones
 *               montoMeta:
 *                 type: number
 *                 example: 500000
 *               fechaMeta:
 *                 type: string
 *                 nullable: true
 *                 example: 2026-12-31
 *               icono:
 *                 type: string
 *                 example: avion
 * /api/metas-ahorro/{id}/abonos:
 *   post:
 *     summary: Abona a una meta de ahorro (con tope en montoMeta)
 *     tags: [Metas de ahorro]
 *     parameters:
 *       - in: path
 *         name: id
 *         required: true
 *         schema:
 *           type: string
 *         description: ID de la meta de ahorro
 *     requestBody:
 *       required: true
 *       content:
 *         application/json:
 *           schema:
 *             type: object
 *             required: [monto]
 *             properties:
 *               monto:
 *                 type: number
 *                 example: 50000
 * /api/metas-ahorro/abonos-mes:
 *   get:
 *     summary: Total abonado a metas en el mes actual
 *     tags: [Metas de ahorro]
 *     responses:
 *       200:
 *         description: Total de ahorro apartado durante el mes actual
 */
metaAhorroRoutes.get("/", getMetas);
metaAhorroRoutes.get("/abonos-mes", getAbonosMes);
metaAhorroRoutes.post("/", postMeta);
metaAhorroRoutes.put("/:id", putMeta);
metaAhorroRoutes.post("/:id/abonos", postAbono);

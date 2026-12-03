import { Router } from "express";
import { authRoutes } from "./auth.routes.js";
import { categoriaRoutes } from "./categoria.routes.js";
import { gastoRoutes } from "./gasto.routes.js";
import { ingresoRoutes } from "./ingreso.routes.js";
import { metaAhorroRoutes } from "./metaAhorro.routes.js";
import { prestamoRoutes } from "./prestamo.routes.js";
import { notificacionRoutes } from "./notificacion.routes.js";
import { administracionRoutes } from "./administracion.routes.js";
import { requiereAuth, requiereAdmin } from "../middlewares/auth.js";

export const apiRoutes = Router();

// Único grupo de rutas público — todo lo demás pasa por requiereAuth.
apiRoutes.use("/auth", authRoutes);

apiRoutes.use("/categorias", requiereAuth, categoriaRoutes);
apiRoutes.use("/gastos", requiereAuth, gastoRoutes);
apiRoutes.use("/ingresos", requiereAuth, ingresoRoutes);
apiRoutes.use("/metas-ahorro", requiereAuth, metaAhorroRoutes);
apiRoutes.use("/prestamos", requiereAuth, prestamoRoutes);
apiRoutes.use("/notificaciones", requiereAuth, notificacionRoutes);
apiRoutes.use("/admin", requiereAuth, requiereAdmin, administracionRoutes);

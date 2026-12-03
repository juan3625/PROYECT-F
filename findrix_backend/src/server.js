import "dotenv/config";
import { app } from "./app.js";
import { prepararTablasAplicacion } from "./config/db.js";
import { iniciarProgramadorNotificaciones } from "./services/notificacion.service.js";

const PORT = process.env.PORT ?? 3000;

async function iniciarServidor() {
  try {
    await prepararTablasAplicacion();
    app.listen(PORT, () => {
      console.log(`Findrix API escuchando en http://localhost:${PORT}`);
      console.log(`Documentación en http://localhost:${PORT}/api/docs`);
    });
    iniciarProgramadorNotificaciones();
  } catch (error) {
    console.error("No se pudieron preparar las tablas de Findrix:", error);
    process.exitCode = 1;
  }
}

iniciarServidor();

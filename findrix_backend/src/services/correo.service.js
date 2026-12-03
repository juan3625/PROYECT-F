const SENDGRID_URL = "https://api.sendgrid.com/v3/mail/send";

function sendGridConfigurado() {
  return Boolean(process.env.SENDGRID_API_KEY && process.env.SENDGRID_FROM);
}

function escaparHtml(valor) {
  return valor
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

export async function enviarEnlaceRestablecimiento({ correo, enlace }) {
  if (!sendGridConfigurado()) {
    throw new Error("El servicio de correo no está configurado. Define SENDGRID_API_KEY y SENDGRID_FROM.");
  }

  const minutos = process.env.PASSWORD_RESET_TOKEN_MINUTES ?? 30;
  const enlaceSeguro = escaparHtml(enlace);
  const nombreRemitente = process.env.SENDGRID_FROM_NAME ?? "Findrix";
  const respuesta = await fetch(SENDGRID_URL, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${process.env.SENDGRID_API_KEY}`,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      personalizations: [{ to: [{ email: correo }] }],
      from: { email: process.env.SENDGRID_FROM, name: nombreRemitente },
      subject: "Restablece tu contraseña de Findrix",
      content: [
        {
          type: "text/plain",
          value: `Abre este enlace para crear una nueva contraseña: ${enlace}\n\nEl enlace expira en ${minutos} minutos y solo puede usarse una vez.`,
        },
        {
          type: "text/html",
          value: `<p>Solicitaste restablecer tu contraseña de Findrix.</p><p><a href="${enlaceSeguro}">Crear nueva contraseña</a></p><p>El enlace expira en ${minutos} minutos y solo puede usarse una vez.</p>`,
        },
      ],
    }),
  });

  if (!respuesta.ok) {
    // No incluimos el cuerpo de SendGrid porque puede contener detalles internos.
    throw new Error(`SendGrid rechazó el envío (${respuesta.status}). Verifica la API key y el remitente verificado.`);
  }
}

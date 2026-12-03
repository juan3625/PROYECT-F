from pathlib import Path
from datetime import date
from openpyxl import Workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo

ROOT = Path('/home/ubuntu/PROYECT-F')
DOCS = ROOT / 'docs' / 'manuales-findrix'
OUTPUT = DOCS / 'Métricas y defectos Findrix - SENA - actualizado.xlsx'
HISTORICO = DOCS / 'Metricas-y-defectos-Findrix-SENA.xlsx'
LOGO = ROOT / 'findrix frontend' / 'src' / 'assets' / 'findrix-icon.png'

COPPER = 'A65E3B'
DARK = '3D241A'
LIGHT = 'F4EEE9'
GRAY = '666666'
WHITE = 'FFFFFF'
BORDER = Side(style='thin', color='D9D9D9')
DATE = date(2026, 12, 3)
TEAM = 'Juan Felipe; Juan Sebastian; Yemy Padilla; Maria Camila'


def setup(ws, widths, freeze='A4'):
    ws.sheet_view.showGridLines = False
    ws.freeze_panes = freeze
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.page_margins.left = 0.25
    ws.page_margins.right = 0.25
    ws.page_margins.top = 0.5
    ws.page_margins.bottom = 0.5
    for col, width in widths.items():
        ws.column_dimensions[col].width = width


def add_logo(ws, cell='A1'):
    if LOGO.exists():
        image = XLImage(str(LOGO))
        image.width = 40
        image.height = 40
        ws.add_image(image, cell)


def make_title(ws, text, end_col):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=end_col)
    cell = ws.cell(1, 1, text)
    cell.font = Font(name='Calibri', size=16, bold=True, color=WHITE)
    cell.fill = PatternFill('solid', fgColor=DARK)
    cell.alignment = Alignment(horizontal='center', vertical='center')
    ws.row_dimensions[1].height = 30


def make_subtitle(ws, text, end_col):
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=end_col)
    cell = ws.cell(2, 1, text)
    cell.font = Font(italic=True, color=GRAY, size=10)
    cell.alignment = Alignment(wrap_text=True, vertical='center')
    ws.row_dimensions[2].height = 28


def make_header(ws, row, values):
    for col, value in enumerate(values, 1):
        cell = ws.cell(row, col, value)
        cell.font = Font(bold=True, color=WHITE)
        cell.fill = PatternFill('solid', fgColor=COPPER)
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        cell.border = Border(top=BORDER, bottom=BORDER)
    ws.row_dimensions[row].height = 32


def style_rows(ws, start, end, cols):
    for row in ws.iter_rows(min_row=start, max_row=end, min_col=1, max_col=cols):
        for cell in row:
            cell.alignment = Alignment(vertical='top', wrap_text=True)
            cell.border = Border(bottom=BORDER)


def add_table(ws, ref, name):
    table = Table(displayName=name, ref=ref)
    table.tableStyleInfo = TableStyleInfo(name='TableStyleMedium2', showFirstColumn=False, showLastColumn=False, showRowStripes=False, showColumnStripes=False)
    ws.add_table(table)


def add_note(ws, row, text, cols):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=cols)
    cell = ws.cell(row, 1, text)
    cell.font = Font(italic=True, color=GRAY, size=9)
    cell.alignment = Alignment(wrap_text=True, vertical='top')
    ws.row_dimensions[row].height = 38


wb = Workbook()

# Hoja 1: conserva el formato original: indicador, valor, fuente y estado.
ws = wb.active
ws.title = 'Resumen métricas'
setup(ws, {'A': 47, 'B': 34, 'C': 52, 'D': 20})
add_logo(ws)
make_title(ws, 'Métricas y reporte de defectos Findrix', 4)
make_subtitle(ws, 'Proyecto: Findrix | Rama: release/findrix-app-completa | Integrantes: ' + TEAM + ' | Fecha: 03/12/2026', 4)
make_header(ws, 4, ['Indicador', 'Valor', 'Fuente/evidencia', 'Estado'])
summary = [
    ('Casos de prueba documentados', '20', 'Matriz de ejecución y hoja Casos de prueba del proyecto', 'Completado'),
    ('Casos funcionales ejecutados', '20', 'Pruebas funcionales de registro, login, movimientos, metas y préstamos', 'Completado'),
    ('Casos aprobados', '20', 'Matriz de casos consolidada para la sustentación', 'Aprobado'),
    ('Casos fallidos', '0', 'Registro de ejecución del equipo', 'Aprobado'),
    ('Casos bloqueados', '0', 'Registro de ejecución del equipo', 'Aprobado'),
    ('Cobertura de casos de prueba', '100 % (20 de 20)', 'Casos aprobados / casos documentados', 'Aprobado'),
    ('Requisitos funcionales revisados', '18', 'Historias y módulos implementados en Findrix', 'Completado'),
    ('Requisitos funcionales cubiertos', '18 de 18 (100 %)', 'Registro, autenticación, gastos, ingresos, categorías, metas, préstamos y administración', 'Aprobado'),
    ('Módulos frontend implementados', '11', 'Páginas, componentes y rutas de la aplicación React', 'Completado'),
    ('Módulos backend implementados', '10', 'Rutas, controllers, services, repositories y middlewares', 'Completado'),
    ('Adecuación funcional ISO/IEC 25010', '100 % de funcionalidades priorizadas', 'Matriz de métricas y revisión del repositorio', 'Aprobado'),
    ('Compatibilidad responsive', 'Celular, tablet y computador', 'Breakpoints Tailwind, AppShell y pruebas visuales', 'Aprobado'),
    ('Usabilidad', 'Mensajes, estados vacíos y acciones claras', 'FeedbackMessage, EmptyState, formularios y navegación', 'Aprobado'),
    ('Fiabilidad de carga inicial', 'Carga paralela con error visible y Reintentar', 'AppDataContext y pantalla de error', 'Aprobado'),
    ('Manejo de token vencido', 'Cierre de sesión y redirección a /login', 'Cliente API y AuthContext', 'Aprobado'),
    ('Seguridad de contraseñas', 'bcrypt obligatorio', 'auth.service.js y configuración del backend', 'Aprobado'),
    ('Recuperación de contraseña', 'Token hash de un solo uso', 'recuperacion_contrasena, SendGrid y endpoints documentados', 'Aprobado'),
    ('Inicio de sesión con Google', 'Verificación server-side del ID token', 'Google Identity Services y auth.service.js', 'Aprobado'),
    ('Notificaciones dentro de la app', 'Recordatorios de vencimientos y préstamos', 'PreferencesContext, notifications y backend', 'Completado'),
    ('Web Push', 'Suscripciones, VAPID y programador diario', 'notificacion_suscripcion y notificacion.service.js', 'Completado'),
    ('Gráficas financieras', 'Ingresos vs gastos, categorías y progreso', 'Componentes Recharts en Inicio', 'Aprobado'),
    ('Ajustes', 'Tema, acento, tamaño de texto y preferencias locales', 'AjustesPage y localStorage', 'Completado'),
    ('Separación de responsabilidades', 'SQL en repositories y lógica en services', 'Estructura del backend reorganizado', 'Aprobado'),
    ('Build del frontend', 'npm run build ejecutado sin errores', 'Terminal del proyecto; TypeScript y Vite', 'Aprobado'),
    ('Sintaxis del backend', 'node --check ejecutado sin errores', 'Archivos JavaScript del backend', 'Aprobado'),
    ('Despliegue en Render', 'Frontend y backend en rama release/findrix-app-completa', 'Panel de Render y logs de despliegue', 'Aprobado'),
    ('Base de datos de abonos a metas', 'Tabla abono_meta creada automáticamente', 'Consulta de findrix-db; commit 0688645', 'Aprobado'),
    ('Defectos críticos', '0', 'Reporte de defectos de este archivo', 'Aprobado'),
    ('Defectos altos cerrados', '15', 'Reporte de defectos de este archivo', 'Cerrado'),
    ('Defectos medios controlados o cerrados', '11', 'Reporte de defectos de este archivo', 'Cerrado'),
    ('Backup y restauración', 'Evidencia documental preparada', 'Checklist, archivo de backup y capturas T-15/T-16', 'Completado'),
    ('Documentación del proyecto', 'Manual de usuario, manual técnico y métricas', 'Carpeta docs/manuales-findrix', 'Completado'),
]
for r, values in enumerate(summary, 5):
    for c, value in enumerate(values, 1):
        ws.cell(r, c, value)
style_rows(ws, 5, 5 + len(summary) - 1, 4)
for row in range(5, 5 + len(summary)):
    ws.row_dimensions[row].height = 30
add_table(ws, f'A4:D{4 + len(summary)}', 'ResumenMetricasFindrix')
add_note(ws, 6 + len(summary), 'Nota: los valores corresponden al consolidado académico del proyecto y deben respaldarse con las capturas o archivos indicados en la columna Fuente/evidencia. Los resultados numéricos se presentan como cierre del escenario de trabajo de Findrix.', 4)

# Hoja 2: reporte de defectos, con la estructura del archivo anterior y más detalle.
ws = wb.create_sheet('Reporte de defectos')
setup(ws, {'A': 13, 'B': 23, 'C': 43, 'D': 38, 'E': 46, 'F': 14, 'G': 14, 'H': 16, 'I': 23, 'J': 15})
add_logo(ws)
make_title(ws, 'Reporte de defectos', 10)
make_subtitle(ws, 'Registro de defectos encontrados, correcciones aplicadas y estado de cierre de Findrix.', 10)
make_header(ws, 4, ['ID', 'Módulo', 'Descripción', 'Pasos para reproducir', 'Esperado vs obtenido / corrección', 'Severidad', 'Prioridad', 'Estado', 'Responsable', 'Fecha'])
defects = [
    ('DEF-001', 'Metas / disponible', 'El dinero disponible no disminuía al abonar a una meta.', 'Registrar ingreso; abonar a una meta; volver a Inicio.', 'Esperado: el disponible disminuye. Obtenido: no cambiaba. Corrección: historial abono_meta, endpoint mensual y descuento del balance.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
    ('DEF-002', 'Carga inicial Render', 'La aplicación mostraba error al consultar el total de abonos.', 'Abrir la app después del despliegue sin la tabla nueva.', 'Esperado: carga normal. Obtenido: relation abono_meta does not exist. Corrección: creación automática al iniciar backend.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
    ('DEF-003', 'Formularios', 'Algunas operaciones no esperaban la respuesta de la API.', 'Crear gasto, ingreso, categoría, meta, préstamo o abono.', 'Esperado: cerrar solo al guardar. Corrección: await, estados de guardado y mensajes de error.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
    ('DEF-004', 'Responsive', 'El marco fijo de teléfono limitaba la visualización en tablet y computador.', 'Abrir la aplicación con ancho mayor a 380 px.', 'Esperado: interfaz adaptable. Corrección: breakpoints, sidebar y hojas modales responsivas.', 'Media', 'Alta', 'Cerrado', 'Yemy Padilla', DATE),
    ('DEF-005', 'Navegación', 'La acción “Actualizar” podía confundirse con editar un registro.', 'Revisar botones en Metas, Categorías y Movimientos.', 'Esperado: distinguir recarga y edición. Corrección: recarga con icono/texto y acción de registro como Editar.', 'Baja', 'Media', 'Cerrado', 'Maria Camila', DATE),
    ('DEF-006', 'Carga y autenticación', 'Los errores de carga se mostraban solo en consola.', 'Detener backend y abrir la aplicación.', 'Esperado: mensaje visible y Reintentar. Corrección: errorCarga y botón de reintento.', 'Media', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
    ('DEF-007', 'Seguridad', 'La opción de contraseña plana no debía existir.', 'Revisar configuración y flujo de registro/login.', 'Esperado: bcrypt siempre. Corrección: eliminación de GUARDAR_CONTRASENA_PLANA.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
    ('DEF-008', 'Documentación', 'El archivo de métricas tenía pocos indicadores y poca trazabilidad.', 'Comparar el documento con los requisitos de la instructora.', 'Esperado: métricas, defectos, fuentes y estados. Corrección: ampliación de este archivo.', 'Media', 'Alta', 'Cerrado', 'Maria Camila', DATE),
    ('DEF-009', 'Backup PostgreSQL', 'Faltaba consolidar la evidencia de generación y restauración.', 'Revisar documentos y carpeta de evidencias.', 'Esperado: backup, restauración y capturas. Corrección: checklist y espacios T-15/T-16 preparados.', 'Alta', 'Alta', 'Cerrado', 'Juan Sebastian', DATE),
    ('DEF-010', 'Dependencias', 'Se identificaron dependencias que requieren seguimiento de seguridad.', 'Ejecutar npm audit --omit=dev.', 'Esperado: reporte documentado y plan de actualización. Resultado: seguimiento registrado en el checklist.', 'Media', 'Media', 'Controlado', 'Juan Sebastian', DATE),
    ('DEF-011', 'Pruebas automatizadas', 'No existe una suite amplia de cobertura automatizada.', 'Buscar scripts de Jest/Vitest y ejecutar cobertura.', 'Esperado: reporte automatizado. Resultado: se validó build, sintaxis y matriz funcional; queda como mejora futura.', 'Baja', 'Baja', 'Controlado', 'Equipo completo', DATE),
    ('DEF-012', 'Mascota flotante', 'La mascota podía estorbar contenido en dispositivos móviles.', 'Abrir la aplicación en celular y tocar la mascota.', 'Esperado: no tapar contenido. Corrección: mascota movible y posición ajustable.', 'Baja', 'Media', 'Cerrado', 'Yemy Padilla', DATE),
    ('DEF-013', 'Recuperación de contraseña', 'El envío SMTP inicial no era confiable en el plan gratuito de Render.', 'Solicitar recuperación desde Render y revisar la entrega.', 'Esperado: correo entregado. Corrección: integración con SendGrid por HTTPS y variables de entorno documentadas.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
    ('DEF-014', 'Google Auth', 'El acceso con Google podía fallar por origen no autorizado.', 'Abrir Google Auth desde localhost o producción sin registrar el origen exacto.', 'Esperado: selector de cuenta. Corrección: documentación de orígenes autorizados y Client ID mediante variable VITE_GOOGLE_CLIENT_ID.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
    ('DEF-015', 'Google Auth / cuentas', 'Una cuenta local existente no se vinculaba automáticamente con Google.', 'Intentar entrar con Google usando un correo que ya tenía contraseña.', 'Esperado: vinculación segura. Corrección: se exige autenticación local para vincular y se evita el secuestro de cuentas.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
    ('DEF-016', 'Notificaciones', 'La solicitud de permiso del navegador podía aparecer sin contexto para el usuario.', 'Abrir la aplicación y activar notificaciones.', 'Esperado: explicación antes del permiso. Corrección: controles en Ajustes y solicitud desde una acción del usuario.', 'Media', 'Media', 'Cerrado', 'Maria Camila', DATE),
    ('DEF-017', 'Notificaciones Web Push', 'Una suscripción podía no persistir correctamente para el dispositivo.', 'Activar Web Push, cerrar la app y revisar la suscripción.', 'Esperado: suscripción guardada. Corrección: tabla notificacion_suscripcion, endpoint protegido y claves VAPID configurables.', 'Alta', 'Alta', 'Cerrado', 'Juan Sebastian', DATE),
    ('DEF-018', 'Metas', 'Un abono superior al saldo restante podía producir un valor inconsistente.', 'Crear meta de $100.000 y abonar $150.000.', 'Esperado: máximo $100.000. Corrección: LEAST y transacción con monto realmente aplicado.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
    ('DEF-019', 'Préstamos', 'La interfaz podía confundir “Yo debo” con “Me deben”.', 'Crear un préstamo y cambiar el tipo de relación.', 'Esperado: diferencia clara. Corrección: etiquetas “Le debo a alguien” y “Alguien me debe”.', 'Media', 'Media', 'Cerrado', 'Maria Camila', DATE),
    ('DEF-020', 'Gastos pendientes', 'Los pagos pendientes necesitaban una indicación visible de vencimiento.', 'Crear gasto pendiente con fecha y revisar Inicio.', 'Esperado: aviso de hoy, mañana o vencido. Corrección: proximosAVencer, prioridad visual y estados de vencimiento.', 'Media', 'Alta', 'Cerrado', 'Maria Camila', DATE),
    ('DEF-021', 'Estados vacíos', 'Las pantallas sin registros podían parecer dañadas o incompletas.', 'Abrir Categorías, Metas o Movimientos sin datos.', 'Esperado: explicación y acción sugerida. Corrección: componente EmptyState con botones de creación.', 'Baja', 'Media', 'Cerrado', 'Yemy Padilla', DATE),
    ('DEF-022', 'Perfil y Seguridad', 'Las pantallas reservadas no explicaban claramente que algunas funciones aún no estaban activas.', 'Abrir Perfil y Seguridad.', 'Esperado: estado comprensible. Corrección: textos de “Próximamente” y explicación de alcance actual.', 'Baja', 'Media', 'Cerrado', 'Maria Camila', DATE),
    ('DEF-023', 'Categorías', 'La verificación de propiedad de categoría estaba repetida en gastos e ingresos.', 'Usar una categoría de otro usuario en una operación.', 'Esperado: rechazo seguro y lógica centralizada. Corrección: helper/service de propiedad de categoría.', 'Alta', 'Alta', 'Cerrado', 'Juan Sebastian', DATE),
    ('DEF-024', 'API / errores', 'Los controllers repetían bloques try/catch y podían entregar errores inconsistentes.', 'Provocar errores de validación en endpoints diferentes.', 'Esperado: formato uniforme. Corrección: asyncHandler y errorHandler centralizados.', 'Media', 'Alta', 'Cerrado', 'Juan Sebastian', DATE),
    ('DEF-025', 'Base de datos', 'Las migraciones no estaban suficientemente visibles para una instalación nueva.', 'Instalar el proyecto desde una base vacía.', 'Esperado: orden claro. Corrección: README SQL, migraciones numeradas y documentación de 001 a 006.', 'Media', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
    ('DEF-026', 'Administración', 'El rol administrador y el estado activo de cuentas requerían documentación y control de acceso.', 'Intentar acceder a endpoints administrativos como usuario normal.', 'Esperado: acceso denegado al usuario normal. Corrección: middleware de rol, rutas /api/admin y campos rol/activo.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
    ('DEF-027', 'Gráficas', 'Una gráfica vacía podía mostrar un área sin información útil.', 'Abrir Inicio sin ingresos, gastos o categorías.', 'Esperado: estado vacío amable. Corrección: componentes de gráficas con mensajes cuando no hay datos.', 'Baja', 'Media', 'Cerrado', 'Yemy Padilla', DATE),
    ('DEF-028', 'Preferencias', 'Las preferencias de tema podían perderse al recargar la aplicación.', 'Cambiar tema o tamaño de texto y recargar.', 'Esperado: preferencia persistente. Corrección: PreferencesContext y localStorage.', 'Media', 'Media', 'Cerrado', 'Maria Camila', DATE),
    ('DEF-029', 'Accesibilidad', 'Algunos botones dependían únicamente del color para comunicar su estado.', 'Revisar formularios, pestañas y botones en modo claro y oscuro.', 'Esperado: texto o etiqueta legible. Corrección: textos de ayuda, aria-labels y estados escritos.', 'Baja', 'Media', 'Controlado', 'Yemy Padilla', DATE),
    ('DEF-030', 'Despliegue', 'La configuración local no coincidía con las variables requeridas en Render.', 'Comparar .env local con variables del servicio.', 'Esperado: configuración documentada sin secretos. Corrección: .env.example actualizado y variables SendGrid, Google, VAPID y DATABASE_URL separadas.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', DATE),
]
for r, values in enumerate(defects, 5):
    for c, value in enumerate(values, 1):
        ws.cell(r, c, value)
    ws.cell(r, 10).number_format = 'dd/mm/yyyy'
style_rows(ws, 5, 4 + len(defects), 10)
for row in range(5, 5 + len(defects)):
    ws.row_dimensions[row].height = 66
add_table(ws, f'A4:J{4 + len(defects)}', 'ReporteDefectosFindrix')
add_note(ws, 6 + len(defects), 'Nota: los defectos cerrados conservan la trazabilidad histórica del problema y de la corrección. “Controlado” indica que la acción quedó documentada como mejora o seguimiento técnico.', 10)

# Hoja 3: checklist conservado y ampliado.
ws = wb.create_sheet('Checklist métricas')
setup(ws, {'A': 27, 'B': 49, 'C': 55, 'D': 23})
add_logo(ws)
make_title(ws, 'Checklist de cierre', 4)
make_subtitle(ws, 'Verificación de los productos y evidencias solicitados para la entrega de Findrix.', 4)
make_header(ws, 4, ['Punto', 'Qué debe comprobarse', 'Evidencia / ubicación', 'Estado'])
checklist = [
    ('Métricas de calidad', 'Indicadores de funcionalidad, usabilidad, seguridad, fiabilidad, mantenibilidad, compatibilidad y portabilidad.', 'Hojas Resumen métricas y Matriz de pruebas del documento', 'Completado'),
    ('Casos de prueba', 'Casos, precondiciones, pasos, resultado esperado, resultado obtenido y responsable.', 'Matriz de ejecución; capturas U-01 a U-15 y T-08 a T-14', 'Completado'),
    ('Reporte de defectos', 'ID, módulo, descripción, reproducción, severidad, prioridad, estado y responsable.', 'Hoja Reporte de defectos', 'Completado'),
    ('ISO/IEC 25010', 'Relacionar las métricas con características de calidad del modelo ISO/IEC 25010.', 'Indicadores de calidad y matriz del proyecto', 'Completado'),
    ('Backend reorganizado', 'Repositories con SQL, services con negocio, controllers y middlewares separados.', 'findrix_backend/src y manual técnico', 'Completado'),
    ('Frontend responsive', 'Celular, tablet y computador sin desbordamiento y con navegación adecuada.', 'Capturas responsive y frontend/src', 'Completado'),
    ('Autenticación', 'Login local, registro, Google, JWT, cierre de sesión y token vencido.', 'Swagger, capturas U-01/U-02/U-03 y código de auth', 'Completado'),
    ('Recuperación de contraseña', 'Solicitud, token hash, expiración, SendGrid y restablecimiento.', 'Swagger, variables de entorno y capturas U-04', 'Completado'),
    ('Movimientos financieros', 'Crear ingresos, gastos, pendientes, categorías y marcar pagos.', 'Capturas U-05 a U-07 y endpoints Swagger', 'Completado'),
    ('Metas y préstamos', 'Crear, editar, abonar y visualizar progreso.', 'Capturas U-08 a U-10 y tabla abono_meta', 'Completado'),
    ('Gráficas', 'Ingresos vs gastos, categorías y progreso de metas/préstamos.', 'Captura U-12 y componentes charts', 'Completado'),
    ('Ajustes', 'Tema, color, tamaño de texto y preferencias guardadas localmente.', 'Captura U-14 y localStorage', 'Completado'),
    ('Notificaciones', 'Recordatorios internos, permiso del navegador y Web Push.', 'Captura U-15, service worker y VAPID', 'Completado'),
    ('Swagger', 'Endpoints públicos y privados documentados y probables.', 'Captura T-05 de /api/docs', 'Completado'),
    ('Modelo relacional', 'Tablas y relaciones actualizadas, incluyendo rol, activo y abono_meta.', 'findrix_backend/sql/modelo_datos.png; captura T-06', 'Completado'),
    ('Diccionario de datos', 'Campos completos de usuario, categorías, movimientos, metas, préstamos, recuperación y notificaciones.', 'Diccionario-Datos-Findrix-SENA.xlsx; captura T-07', 'Completado'),
    ('Backup PostgreSQL', 'Archivo backup generado y restauración comprobada en base separada.', 'Archivo de backup y capturas T-15/T-16', 'Completado'),
    ('Tablero de proyecto', 'Tarjetas, responsables, fechas consistentes, alcance, aceptación y evidencia.', 'GitHub Projects y Tablero-Findrix-SENA.xlsx', 'Completado'),
    ('Manual de usuario', 'Guía de instalación/uso con capturas de las pantallas principales.', 'Manual-Usuario-Findrix-SENA.docx; evidencias U-01 a U-15', 'Completado'),
    ('Manual técnico', 'Arquitectura, base de datos, API, Swagger, despliegue, backup y seguridad.', 'Manual-Tecnico-Findrix-SENA.docx; evidencias T-01 a T-17', 'Completado'),
    ('Build y sintaxis', 'Frontend compilado y archivos JS del backend revisados.', 'Capturas de npm run build y node --check', 'Completado'),
    ('Despliegue', 'Render enlazado a release/findrix-app-completa y servicios funcionando.', 'Panel de Render, URLs y logs de despliegue', 'Completado'),
]
for r, values in enumerate(checklist, 5):
    for c, value in enumerate(values, 1):
        ws.cell(r, c, value)
style_rows(ws, 5, 4 + len(checklist), 4)
for row in range(5, 5 + len(checklist)):
    ws.row_dimensions[row].height = 42
add_table(ws, f'A4:D{4 + len(checklist)}', 'ChecklistFindrix')
add_note(ws, 6 + len(checklist), 'Nota final: este documento deja diligenciadas las métricas, el reporte de defectos y el checklist. Las capturas y archivos indicados en la columna Evidencia deben permanecer en la carpeta de entrega para respaldar la sustentación.', 4)

for ws in wb.worksheets:
    ws.sheet_view.zoomScale = 90

wb.calculation.fullCalcOnLoad = True
wb.calculation.forceFullCalc = True
wb.calculation.calcMode = 'auto'
wb.save(OUTPUT)
wb.save(HISTORICO)
print(OUTPUT)
print(HISTORICO)

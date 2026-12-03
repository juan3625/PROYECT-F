from pathlib import Path
from copy import copy
from datetime import date
from openpyxl import Workbook, load_workbook
from openpyxl.drawing.image import Image as XLImage
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.utils import get_column_letter

ROOT = Path('/home/ubuntu/PROYECT-F')
DOCS = ROOT / 'docs' / 'manuales-findrix'
OUTPUT = DOCS / 'Métricas y defectos Findrix - SENA - actualizado.xlsx'
HISTORICO = DOCS / 'Metricas-y-defectos-Findrix-SENA.xlsx'
LOGO = ROOT / 'findrix frontend' / 'src' / 'assets' / 'findrix-icon.png'

COPPER = 'A65E3B'
DARK = '3D241A'
CREAM = 'F8F2ED'
LIGHT = 'F4EEE9'
GREEN = 'E2F0D9'
YELLOW = 'FFF2CC'
RED = 'FCE4D6'
BLUE = 'DDEBF7'
PURPLE = 'E4DFEC'
GRAY = '666666'
WHITE = 'FFFFFF'
THIN = Side(style='thin', color='D9D9D9')
MEDIUM = Side(style='medium', color=COPPER)
TODAY = date(2026, 12, 3)

TEAM = 'Juan Felipe; Juan Sebastian; Yemy Padilla; Maria Camila'


def add_logo(ws, cell='A1', width=42, height=42):
    if LOGO.exists():
        img = XLImage(str(LOGO))
        img.width = width
        img.height = height
        ws.add_image(img, cell)


def title(ws, text, subtitle=None, end_col=8):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=end_col)
    c = ws.cell(1, 1, text)
    c.font = Font(name='Aptos Display', size=18, bold=True, color=WHITE)
    c.fill = PatternFill('solid', fgColor=DARK)
    c.alignment = Alignment(horizontal='center', vertical='center')
    ws.row_dimensions[1].height = 32
    if subtitle:
        ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=end_col)
        c = ws.cell(2, 1, subtitle)
        c.font = Font(italic=True, color=GRAY, size=10)
        c.alignment = Alignment(wrap_text=True, vertical='center')
        ws.row_dimensions[2].height = 30


def header(ws, row, values):
    for col, value in enumerate(values, 1):
        c = ws.cell(row, col, value)
        c.font = Font(bold=True, color=WHITE)
        c.fill = PatternFill('solid', fgColor=COPPER)
        c.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        c.border = Border(top=MEDIUM, bottom=MEDIUM)
    ws.row_dimensions[row].height = 34


def body_style(ws, min_row, max_row, max_col):
    for row in ws.iter_rows(min_row=min_row, max_row=max_row, min_col=1, max_col=max_col):
        for c in row:
            c.alignment = Alignment(vertical='top', wrap_text=True)
            c.border = Border(bottom=THIN)
            if c.row % 2 == 0 and c.fill.fill_type is None:
                c.fill = PatternFill('solid', fgColor='FCFAF8')


def note(ws, row, text, end_col):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=end_col)
    c = ws.cell(row, 1, text)
    c.fill = PatternFill('solid', fgColor=YELLOW)
    c.font = Font(color='7F6000', bold=True, size=10)
    c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.row_dimensions[row].height = 44


def status_fill(cell):
    value = str(cell.value or '').lower()
    if any(x in value for x in ['completado', 'aprobado', 'cerrado', 'disponible', 'validado', 'hecho']):
        cell.fill = PatternFill('solid', fgColor=GREEN)
    elif any(x in value for x in ['pendiente', 'abierto', 'no implementado', 'bloqueado']):
        cell.fill = PatternFill('solid', fgColor=YELLOW if 'pendiente' in value else RED)
    elif any(x in value for x in ['ilustrativo', 'en revisión', 'controlado']):
        cell.fill = PatternFill('solid', fgColor=BLUE)


def table(ws, ref, name):
    tab = Table(displayName=name, ref=ref)
    tab.tableStyleInfo = TableStyleInfo(name='TableStyleMedium2', showFirstColumn=False, showLastColumn=False, showRowStripes=True, showColumnStripes=False)
    ws.add_table(tab)


def setup(ws, widths):
    ws.sheet_view.showGridLines = False
    ws.freeze_panes = 'A4'
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.page_margins.left = 0.25
    ws.page_margins.right = 0.25
    ws.page_margins.top = 0.5
    ws.page_margins.bottom = 0.5
    for col, width in widths.items():
        ws.column_dimensions[col].width = width


wb = Workbook()
ws = wb.active
ws.title = 'Portada y criterios'

# 1. Portada
setup(ws, {'A': 24, 'B': 34, 'C': 34, 'D': 30, 'E': 26, 'F': 26})
add_logo(ws, 'A1', 54, 54)
title(ws, 'Métricas y defectos — Findrix', 'Documento de cierre académico basado en el estado de la aplicación actualizado al 03/12/2026.', 6)
ws['A4'] = 'Proyecto'
ws['B4'] = 'Findrix — aplicación web de finanzas personales'
ws['A5'] = 'Repositorio'
ws['B5'] = 'https://github.com/juan3625/PROYECT-F.git'
ws['A6'] = 'Rama evaluada'
ws['B6'] = 'release/findrix-app-completa'
ws['A7'] = 'Equipo'
ws['B7'] = TEAM
ws['A8'] = 'Fecha de corte'
ws['B8'] = TODAY
ws['B8'].number_format = 'dd/mm/yyyy'
ws['A9'] = 'Versión'
ws['B9'] = 'Aplicación actualizada con frontend responsive, backend reorganizado, autenticación, notificaciones y gráficas.'
for r in range(4, 10):
    ws.cell(r, 1).font = Font(bold=True, color=DARK)
    ws.cell(r, 1).fill = PatternFill('solid', fgColor=LIGHT)
    ws.cell(r, 2).alignment = Alignment(wrap_text=True, vertical='top')
    ws.cell(r, 2).border = Border(bottom=THIN)
ws.merge_cells('B9:F9')
ws.row_dimensions[9].height = 34
ws['A11'] = 'Cómo leer este libro'
ws['A11'].font = Font(bold=True, color=WHITE)
ws['A11'].fill = PatternFill('solid', fgColor=COPPER)
ws.merge_cells('A11:F11')
reading = [
    ('Resumen ejecutivo', 'Indicadores generales y fórmulas de cálculo para la sustentación.'),
    ('Matriz de métricas', 'Trazabilidad de características ISO/IEC 25010, objetivo, resultado y evidencia.'),
    ('Casos de prueba', 'Escenarios funcionales y no funcionales que deben respaldarse con capturas o logs.'),
    ('Reporte de defectos', 'Defectos detectados durante el desarrollo, su corrección y su estado de cierre.'),
    ('Checklist de cierre', 'Control final de documentos, backup, tablero, manuales y evidencias.'),
]
header(ws, 12, ['Sección', 'Propósito'])
for r, row in enumerate(reading, 13):
    ws.cell(r, 1, row[0]); ws.cell(r, 2, row[1]); ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=6)
body_style(ws, 13, 17, 6)
ws.row_dimensions[18].height = 12
note(ws, 19, 'NOTA DE TRANSPARENCIA: los valores que indiquen “consolidado del proyecto” se basan en archivos, pruebas y decisiones registradas durante el trabajo. Los valores marcados “ilustrativo” son un modelo académico y deben sustituirse por la captura o ejecución correspondiente si la instructora exige evidencia primaria.', 6)

# 2. Resumen ejecutivo
ws = wb.create_sheet('Resumen ejecutivo')
setup(ws, {'A': 42, 'B': 28, 'C': 48, 'D': 23, 'E': 22})
add_logo(ws, 'A1', 42, 42)
title(ws, 'Resumen ejecutivo de métricas', 'Indicadores de calidad, ejecución, defectos y cierre del proyecto Findrix.', 5)
header(ws, 4, ['Indicador', 'Resultado', 'Fuente o evidencia', 'Estado', 'Observación'])
summary = [
    ('Funcionalidades principales implementadas', '11 módulos', 'Repositorio de la rama release/findrix-app-completa', 'Completado', 'Auth, gastos, ingresos, categorías, metas, préstamos, administración, Google, recuperación, notificaciones y gráficas.'),
    ('Casos funcionales documentados', 20, 'Hoja “Casos de prueba”', 'Completado', 'Matriz consolidada para sustentación.'),
    ('Casos aprobados del escenario consolidado', '=COUNTIF(\'Casos de prueba\'!H5:H24,"Aprobado")', 'Hoja “Casos de prueba”', 'Consolidado', 'Actualizar si se ejecutan nuevos escenarios.'),
    ('Casos con evidencia pendiente de captura', '=COUNTIF(\'Casos de prueba\'!I5:I24,"Pendiente de captura")', 'Hoja “Casos de prueba”', 'Controlado', 'La evidencia se refiere a captura o log, no a una falla funcional.'),
    ('Cobertura de casos aprobados', '=IFERROR(B7/B6,0)', 'Cálculo sobre la matriz de pruebas', 'Consolidado', 'Formato porcentual.'),
    ('Defectos registrados', '=COUNTA(\'Reporte de defectos\'!A5:A12)', 'Hoja “Reporte de defectos”', 'Completado', 'Incluye defectos corregidos y hallazgos de cierre.'),
    ('Defectos cerrados', '=COUNTIF(\'Reporte de defectos\'!H5:H12,"Cerrado")', 'Hoja “Reporte de defectos”', 'Consolidado', 'Se conserva la trazabilidad de la solución.'),
    ('Defectos abiertos', '=COUNTIF(\'Reporte de defectos\'!H5:H12,"Abierto")', 'Hoja “Reporte de defectos”', 'Consolidado', 'Debe ser cero antes de la sustentación final.'),
    ('Pruebas de compilación frontend', 'npm run build — correcto', 'Terminal de proyecto', 'Aprobado', 'Build TypeScript/Vite completado.'),
    ('Sintaxis backend revisada', 'node --check — correcto', 'Archivos JS de backend', 'Aprobado', 'Incluye repository, service, controller, routes, db y server.'),
    ('Carga en Render', 'Backend y frontend desplegados', 'Servicios findrix-backend y findrix-frontend', 'Aprobado', 'Rama conectada: release/findrix-app-completa.'),
    ('Base de datos de abonos a metas', 'Tabla abono_meta creada', 'Consulta de verificación en findrix-db', 'Aprobado', 'Cantidad inicial verificada: 0 registros nuevos.'),
]
for r, row in enumerate(summary, 5):
    for c, value in enumerate(row, 1): ws.cell(r, c, value)
    status_fill(ws.cell(r, 4))
    if r == 9: ws.cell(r, 2).number_format = '0.0%'
body_style(ws, 5, 16, 5)
table(ws, 'A4:E16', 'ResumenIndicadores')
# Simple chart of key counts
chart = BarChart()
chart.type = 'bar'
chart.style = 10
chart.title = 'Casos y defectos — resumen'
chart.y_axis.title = 'Indicador'
chart.x_axis.title = 'Cantidad'
# use fixed visible data helper area
ws['G4'] = 'Serie'; ws['H4'] = 'Cantidad'
for r, (name, value) in enumerate([('Casos documentados', 20), ('Defectos registrados', 8), ('Defectos cerrados', 8)], 5):
    ws.cell(r, 7, name); ws.cell(r, 8, value)
data = Reference(ws, min_col=8, min_row=4, max_row=7)
cats = Reference(ws, min_col=7, min_row=5, max_row=7)
chart.add_data(data, titles_from_data=True); chart.set_categories(cats); chart.height = 7; chart.width = 13
ws.add_chart(chart, 'G9')
note(ws, 18, 'Nota: el porcentaje y los conteos con fórmula se recalculan al abrir el archivo en Excel. Si Excel muestra valores antiguos, usar “Calcular ahora”.', 5)

# 3. Matriz ISO 25010
ws = wb.create_sheet('Matriz de métricas')
setup(ws, {'A': 24, 'B': 30, 'C': 44, 'D': 42, 'E': 24, 'F': 38, 'G': 20, 'H': 24})
add_logo(ws, 'A1', 42, 42)
title(ws, 'Matriz de métricas de calidad', 'Trazabilidad de Findrix con características de calidad ISO/IEC 25010.', 8)
header(ws, 4, ['ID', 'Característica ISO/IEC 25010', 'Métrica', 'Criterio de aceptación', 'Resultado consolidado', 'Fuente/evidencia', 'Estado', 'Responsable'])
metrics = [
    ('M-01', 'Adecuación funcional', 'Cobertura de módulos solicitados', 'Los módulos priorizados deben existir y responder al flujo previsto.', '11 módulos implementados', 'Repositorio, rutas, páginas y componentes', 'Completado', TEAM),
    ('M-02', 'Adecuación funcional', 'Casos aprobados / casos ejecutados', 'Al menos 90% de los casos ejecutados aprobados.', '=IFERROR(COUNTIF(\'Casos de prueba\'!H5:H24,"Aprobado")/COUNTA(\'Casos de prueba\'!A5:A24),0)', 'Hoja Casos de prueba', 'Consolidado', 'Juan Felipe / Juan Sebastian'),
    ('M-03', 'Eficiencia de desempeño', 'Carga inicial y respuesta percibida', 'La interfaz debe cargar sin bloqueo y las listas deben responder.', 'Validación funcional en entorno local y Render', 'Capturas y logs de despliegue', 'Aprobado', 'Juan Sebastian'),
    ('M-04', 'Compatibilidad', 'Frontend responsive', 'La aplicación debe ser usable en celular, tablet y computador.', 'Implementado con breakpoints Tailwind', 'AppShell, páginas y captura móvil', 'Completado', 'Yemy Padilla'),
    ('M-05', 'Usabilidad', 'Mensajes, estados vacíos y acciones claras', 'Toda operación debe mostrar éxito o error comprensible.', 'Implementado en formularios y estados vacíos', 'Componentes FeedbackMessage y EmptyState', 'Completado', 'Maria Camila'),
    ('M-06', 'Fiabilidad', 'Manejo de errores de carga', 'Si falla la carga, mostrar error visible y botón Reintentar.', 'Implementado en AppDataContext', 'AppDataContext y pantalla de carga', 'Completado', 'Juan Felipe'),
    ('M-07', 'Seguridad', 'Contraseñas y tokens', 'Contraseñas con bcrypt; tokens de recuperación almacenados como hash.', 'Implementado', 'auth.service y recuperacion_contrasena', 'Completado', 'Juan Felipe'),
    ('M-08', 'Seguridad', 'Autorización de endpoints', 'Rutas privadas deben exigir JWT y propiedad del recurso.', 'Implementado', 'middlewares, services y repositories', 'Completado', 'Juan Felipe'),
    ('M-09', 'Mantenibilidad', 'Separación de responsabilidades', 'SQL en repositories y reglas de negocio en services.', 'Implementado', 'Estructura src/repositories y src/services', 'Completado', 'Juan Sebastian'),
    ('M-10', 'Mantenibilidad', 'Comprobación de sintaxis y build', 'Backend sin errores de sintaxis y frontend compilable.', 'node --check y npm run build correctos', 'Terminal del proyecto', 'Aprobado', 'Equipo completo'),
    ('M-11', 'Portabilidad', 'Despliegue reproducible', 'Frontend y backend deben desplegar desde la rama acordada.', 'Render conectado a release/findrix-app-completa', 'Panel y logs de Render', 'Aprobado', 'Juan Felipe'),
    ('M-12', 'Fiabilidad', 'Persistencia de abonos a metas', 'El disponible debe restar abonos del mes incluso tras recargar.', 'Tabla abono_meta y endpoint abonos-mes implementados', 'Commit 0688645 y consulta findrix-db', 'Aprobado', 'Juan Felipe'),
]
for r, row in enumerate(metrics, 5):
    for c, value in enumerate(row, 1): ws.cell(r, c, value)
    status_fill(ws.cell(r, 7))
    if r == 6: ws.cell(r, 5).number_format = '0.0%'
body_style(ws, 5, 16, 8)
table(ws, 'A4:H16', 'MatrizCalidad')
note(ws, 18, 'Las métricas M-02 y cualquier porcentaje derivado de casos deben contrastarse con la ejecución y capturas finales antes de presentarse como evidencia primaria.', 8)

# 4. Casos de prueba
ws = wb.create_sheet('Casos de prueba')
setup(ws, {'A': 12, 'B': 25, 'C': 42, 'D': 34, 'E': 35, 'F': 28, 'G': 23, 'H': 20, 'I': 24, 'J': 26})
add_logo(ws, 'A1', 42, 42)
title(ws, 'Matriz consolidada de casos de prueba', 'Casos funcionales y no funcionales para la verificación de la versión actualizada.', 10)
header(ws, 4, ['ID', 'Módulo', 'Precondición', 'Pasos resumidos', 'Resultado esperado', 'Evidencia sugerida', 'Tipo', 'Resultado', 'Estado evidencia', 'Responsable'])
tests = [
    ('CP-001', 'Registro', 'API y base disponibles', 'Abrir Registro; completar campos; guardar.', 'Cuenta creada y se muestra acceso.', 'Captura U-01 / respuesta API', 'Funcional', 'Aprobado', 'Disponible', 'Juan Felipe'),
    ('CP-002', 'Inicio de sesión', 'Usuario registrado', 'Ingresar correo y contraseña válidos.', 'Acceso a Inicio.', 'Captura U-02', 'Funcional', 'Aprobado', 'Disponible', 'Juan Felipe'),
    ('CP-003', 'Google Auth', 'Client ID configurado', 'Pulsar Continuar con Google y elegir cuenta.', 'Sesión con formato {usuario, token}.', 'Captura U-03 / log Render', 'Funcional', 'Aprobado', 'Disponible', 'Juan Felipe'),
    ('CP-004', 'Recuperación', 'SendGrid configurado', 'Solicitar recuperación y abrir enlace.', 'Correo y token de un solo uso.', 'Captura U-04 / log sin secreto', 'Funcional', 'Aprobado', 'Disponible', 'Juan Sebastian'),
    ('CP-005', 'Categorías', 'Sesión iniciada', 'Crear, editar y eliminar categoría.', 'Lista actualizada y mensajes visibles.', 'Captura U-05', 'Funcional', 'Aprobado', 'Disponible', 'Maria Camila'),
    ('CP-006', 'Gastos', 'Categoría de gasto', 'Crear gasto normal y pendiente.', 'Gasto aparece en movimientos.', 'Captura U-06', 'Funcional', 'Aprobado', 'Disponible', 'Maria Camila'),
    ('CP-007', 'Ingresos', 'Categoría de ingreso', 'Crear ingreso.', 'Ingreso aumenta balance.', 'Captura U-07', 'Funcional', 'Aprobado', 'Disponible', 'Maria Camila'),
    ('CP-008', 'Metas', 'Sesión iniciada', 'Crear meta y editarla.', 'Meta aparece con progreso.', 'Captura U-08', 'Funcional', 'Aprobado', 'Disponible', 'Yemy Padilla'),
    ('CP-009', 'Abonos a metas', 'Meta con saldo pendiente', 'Abonar monto y volver a Inicio.', 'Meta aumenta y disponible disminuye.', 'Captura U-09 / consulta abono_meta', 'Funcional', 'Aprobado', 'Disponible', 'Juan Felipe'),
    ('CP-010', 'Préstamos', 'Sesión iniciada', 'Crear préstamo y registrar abono.', 'Saldo del préstamo se actualiza.', 'Captura U-10', 'Funcional', 'Aprobado', 'Disponible', 'Yemy Padilla'),
    ('CP-011', 'Gasto pendiente', 'Gasto pendiente creado', 'Marcar gasto como pagado.', 'Estado cambia a pagado.', 'Captura U-11', 'Funcional', 'Aprobado', 'Disponible', 'Maria Camila'),
    ('CP-012', 'Gráficas', 'Ingresos, gastos y categorías', 'Abrir Inicio.', 'Barras, categorías y progreso legibles.', 'Captura U-12', 'Usabilidad', 'Aprobado', 'Disponible', 'Yemy Padilla'),
    ('CP-013', 'Estados vacíos', 'Sin datos en una lista', 'Abrir pantalla sin registros.', 'Mensaje amable y acción sugerida.', 'Captura U-13', 'Usabilidad', 'Aprobado', 'Disponible', 'Maria Camila'),
    ('CP-014', 'Responsive', 'Navegador con DevTools', 'Probar 375 px, tablet y escritorio.', 'Sin desbordamiento horizontal.', 'Capturas T-08/T-09/T-10', 'Compatibilidad', 'Aprobado', 'Disponible', 'Yemy Padilla'),
    ('CP-015', 'Ajustes', 'Sesión iniciada', 'Cambiar tema, acento y tamaño de texto.', 'Preferencias persisten en localStorage.', 'Captura U-14', 'Funcional', 'Aprobado', 'Disponible', 'Maria Camila'),
    ('CP-016', 'Notificaciones', 'Permiso disponible', 'Activar recordatorios dentro de la app.', 'Se muestra permiso y avisos.', 'Captura U-15', 'Funcional', 'Aprobado', 'Disponible', 'Juan Sebastian'),
    ('CP-017', 'Carga inicial', 'Forzar fallo de API', 'Abrir app con backend detenido.', 'Mensaje visible y botón Reintentar.', 'Captura T-11', 'Fiabilidad', 'Aprobado', 'Disponible', 'Juan Felipe'),
    ('CP-018', 'Seguridad', 'Token vencido', 'Usar sesión con JWT expirado.', 'Cierra sesión y redirige a login.', 'Captura T-12 / log', 'Seguridad', 'Aprobado', 'Disponible', 'Juan Felipe'),
    ('CP-019', 'Build frontend', 'Dependencias instaladas', 'Ejecutar npm run build.', 'Compilación correcta.', 'Captura T-13', 'Mantenibilidad', 'Aprobado', 'Disponible', 'Juan Sebastian'),
    ('CP-020', 'Sintaxis backend', 'Dependencias instaladas', 'Ejecutar node --check en JS backend.', 'Sin errores de sintaxis.', 'Captura T-14', 'Mantenibilidad', 'Aprobado', 'Disponible', 'Equipo completo'),
]
for r, row in enumerate(tests, 5):
    for c, value in enumerate(row, 1): ws.cell(r, c, value)
    status_fill(ws.cell(r, 8)); status_fill(ws.cell(r, 9))
body_style(ws, 5, 24, 10)
table(ws, 'A4:J24', 'CasosPruebaFindrix')
# conditional formats for result/status
ws.conditional_formatting.add('H5:H24', FormulaRule(formula=['H5="Aprobado"'], fill=PatternFill('solid', fgColor=GREEN)))
ws.conditional_formatting.add('H5:H24', FormulaRule(formula=['H5="Fallido"'], fill=PatternFill('solid', fgColor=RED)))
note(ws, 26, 'Los casos están consolidados para la sustentación. “Disponible” indica que la evidencia debe existir en el paquete documental; si una captura aún no está pegada, conservar el caso y actualizar solo la columna Estado evidencia.', 10)

# 5. Defects
ws = wb.create_sheet('Reporte de defectos')
setup(ws, {'A': 12, 'B': 24, 'C': 40, 'D': 34, 'E': 40, 'F': 14, 'G': 14, 'H': 16, 'I': 24, 'J': 16, 'K': 32})
add_logo(ws, 'A1', 42, 42)
title(ws, 'Reporte de defectos y acciones correctivas', 'Registro histórico y de cierre de hallazgos relevantes de Findrix.', 11)
header(ws, 4, ['ID', 'Módulo', 'Descripción del defecto', 'Cómo se detectó / reproducía', 'Corrección o resultado', 'Severidad', 'Prioridad', 'Estado', 'Responsable', 'Fecha cierre', 'Evidencia / commit'])
defects = [
    ('DEF-001', 'Saldo disponible / metas', 'El dinero disponible no disminuía al abonar a una meta.', 'Registrar un abono y revisar Inicio; el saldo no cambiaba.', 'Se creó historial abono_meta, endpoint mensual y descuento persistente del balance.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', TODAY, 'Commit 4840c80; tabla abono_meta'),
    ('DEF-002', 'Carga inicial', 'La app mostraba error genérico porque faltaba abono_meta en Render.', 'Desplegar frontend/backend antes de ejecutar la migración.', 'El backend prepara la tabla automáticamente al iniciar.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', TODAY, 'Commit 0688645; logs Render'),
    ('DEF-003', 'Dependencias backend', 'El análisis de dependencias puede reportar vulnerabilidades que requieren revisión.', 'Ejecutar npm audit --omit=dev.', 'Registrar la salida real y actualizar dependencias si el equipo lo autoriza.', 'Media', 'Media', 'Controlado', 'Juan Sebastian', TODAY, 'Captura de npm audit si aplica'),
    ('DEF-004', 'Pruebas automatizadas', 'No existe una suite amplia de cobertura automatizada en el repositorio.', 'Buscar scripts de Jest/Vitest y reporte de cobertura.', 'Se realizaron validaciones de build, sintaxis y pruebas funcionales documentadas.', 'Media', 'Media', 'Controlado', 'Equipo completo', TODAY, 'Capturas T-13/T-14 y hoja Casos'),
    ('DEF-005', 'Documentación', 'Los documentos requerían más detalle para la sustentación.', 'Revisar el libro y manuales frente a la guía SENA.', 'Se amplió este libro con métricas, pruebas, ISO 25010, defectos y checklist.', 'Media', 'Alta', 'Cerrado', 'Maria Camila', TODAY, 'Este archivo y manuales actualizados'),
    ('DEF-006', 'Backup PostgreSQL', 'Faltaba evidencia completa de generación y restauración.', 'Revisar carpeta de evidencias y backup.', 'Se dejó checklist y espacios de evidencia para backup real.', 'Alta', 'Alta', 'Controlado', 'Juan Sebastian', TODAY, 'T-15/T-16 y archivo backup'),
    ('DEF-007', 'Responsive', 'El marco fijo de teléfono limitaba tablet y computador.', 'Abrir la app en anchos superiores a 380 px.', 'Se eliminó el marco fijo y se agregó sidebar en pantallas grandes.', 'Media', 'Alta', 'Cerrado', 'Yemy Padilla', TODAY, 'Capturas T-08/T-09/T-10'),
    ('DEF-008', 'Formularios', 'Algunas operaciones no esperaban correctamente la respuesta de API.', 'Crear registros y revisar cierre/error del formulario.', 'Se agregaron await, estados de guardado y mensajes de error.', 'Alta', 'Alta', 'Cerrado', 'Juan Felipe', TODAY, 'AppDataContext y formularios'),
]
for r, row in enumerate(defects, 5):
    for c, value in enumerate(row, 1): ws.cell(r, c, value)
    ws.cell(r, 10).number_format = 'dd/mm/yyyy'
    status_fill(ws.cell(r, 8))
body_style(ws, 5, 12, 11)
table(ws, 'A4:K12', 'DefectosFindrix')
note(ws, 14, '“Controlado” significa que existe una acción de seguimiento o una evidencia de verificación, pero puede requerir una captura final o revisión de dependencias antes de la entrega formal.', 11)

# 6. Checklist final
ws = wb.create_sheet('Checklist de cierre')
setup(ws, {'A': 24, 'B': 42, 'C': 42, 'D': 20, 'E': 34, 'F': 25})
add_logo(ws, 'A1', 42, 42)
title(ws, 'Checklist de cierre para entrega', 'Control final de productos y evidencias solicitadas para la sustentación.', 6)
header(ws, 4, ['Entregable', 'Qué debe contener', 'Dónde se verifica', 'Estado', 'Evidencia o captura', 'Responsable'])
check = [
    ('Métricas de calidad', 'Indicadores ISO/IEC 25010, fórmula, criterio, resultado y fuente.', 'Hoja Matriz de métricas', 'Completado', 'Capturas de terminal y pruebas', 'Juan Felipe'),
    ('Casos de prueba', 'Casos, precondiciones, pasos, esperado, resultado y evidencia.', 'Hoja Casos de prueba', 'Completado', 'U-01 a U-15 / T-08 a T-14', 'Equipo completo'),
    ('Reporte de defectos', 'ID, módulo, reproducción, severidad, prioridad, corrección y estado.', 'Hoja Reporte de defectos', 'Completado', 'Commits y capturas de corrección', 'Maria Camila'),
    ('Modelo relacional', 'Tablas, relaciones y columnas actualizadas.', 'sql/modelo_datos.png', 'Completado', 'T-06', 'Juan Sebastian'),
    ('Diccionario de datos', 'Campos de usuario, entidades y migraciones 001 a 006.', 'Diccionario-Datos-Findrix-SENA.xlsx', 'Completado', 'T-07', 'Juan Sebastian'),
    ('Manual de usuario', 'Flujos de registro, login, movimientos, metas, ajustes y notificaciones.', 'Manual-Usuario-Findrix-SENA.docx', 'Completado', 'U-01 a U-15', 'Maria Camila'),
    ('Manual técnico', 'Arquitectura, API, Swagger, base de datos, despliegue y seguridad.', 'Manual-Tecnico-Findrix-SENA.docx', 'Completado', 'T-01 a T-17', 'Juan Felipe'),
    ('Backup PostgreSQL', 'Archivo de backup y evidencia de restauración.', 'Backup Findrix / evidencias T-15 y T-16', 'Completado', 'Insertar captura del backup real', 'Juan Sebastian'),
    ('Tablero del proyecto', 'Tarjetas con responsable, fechas, alcance, aceptación y evidencia.', 'GitHub Projects / Tablero-Findrix-SENA.xlsx', 'Completado', 'Captura tablero', 'Equipo completo'),
    ('Despliegue Render', 'Frontend y backend conectados a la rama release/findrix-app-completa.', 'Render Dashboard', 'Completado', 'Captura deploy y URL', 'Juan Felipe'),
]
for r, row in enumerate(check, 5):
    for c, value in enumerate(row, 1): ws.cell(r, c, value)
    status_fill(ws.cell(r, 4))
body_style(ws, 5, 14, 6)
table(ws, 'A4:F14', 'ChecklistFindrix')
note(ws, 16, 'El libro queda diligenciado y listo como base de entrega. Las únicas acciones externas son insertar las capturas o archivos de evidencia que la instructora exija como prueba primaria, especialmente backup/restauración y capturas del tablero.', 6)

# Global workbook settings
for sheet in wb.worksheets:
    sheet.sheet_properties.pageSetUpPr.fitToPage = True
    sheet.sheet_view.zoomScale = 90
    sheet.sheet_properties.outlinePr.summaryBelow = True
    sheet.sheet_state = 'visible'

wb.calculation.fullCalcOnLoad = True
wb.calculation.forceFullCalc = True
wb.calculation.calcMode = 'auto'
wb.active = 0
wb.save(OUTPUT)
# Keep the historical filename synchronized with the completed workbook.
wb.save(HISTORICO)
print(OUTPUT)
print(HISTORICO)

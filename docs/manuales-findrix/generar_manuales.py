from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path('/home/ubuntu/PROYECT-F')
OUT = ROOT / 'docs/manuales-findrix'
LOGO = ROOT / 'findrix frontend/src/assets/findrix-icon.png'
IMG = OUT / 'rendered'

COPPER = 'A65E3B'
DARK = '263238'
LIGHT = 'F4EEE9'
PLACEHOLDER = 'FFF2CC'


def shade(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tcPr.append(shd)
    shd.set(qn('w:fill'), fill)


def set_cell_text(cell, text, bold=False, color=None, size=9):
    cell.text = ''
    p = cell.paragraphs[0]
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    if color:
        r.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def add_placeholder(doc, code, title, instruction, height=0.65):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.cell(0, 0)
    shade(c, PLACEHOLDER)
    p = c.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(f'[CAPTURA {code}] {title}\n')
    r.bold = True
    r.font.color.rgb = RGBColor.from_string('7F6000')
    r.font.size = Pt(10)
    r2 = p.add_run(instruction)
    r2.font.size = Pt(9)
    c.width = Inches(6.3)
    for _ in range(2):
        p.add_run('\n')
    return t


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(item)


def add_header_footer(doc, title):
    for section in doc.sections:
        header = section.header
        p = header.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p.add_run().add_picture(str(LOGO), width=Inches(0.38))
        footer = section.footer.paragraphs[0]
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        footer.add_run(f'Findrix · {title} · Página ')
        fld = OxmlElement('w:fldSimple')
        fld.set(qn('w:instr'), 'PAGE')
        footer._p.append(fld)


def setup(doc, title):
    sec = doc.sections[0]
    sec.top_margin = Inches(0.7)
    sec.bottom_margin = Inches(0.7)
    sec.left_margin = Inches(0.75)
    sec.right_margin = Inches(0.75)
    styles = doc.styles
    styles['Normal'].font.name = 'Aptos'
    styles['Normal'].font.size = Pt(10)
    for name, size, color in [('Title', 22, COPPER), ('Heading 1', 16, COPPER), ('Heading 2', 13, DARK), ('Heading 3', 11, DARK)]:
        styles[name].font.name = 'Aptos Display'
        styles[name].font.size = Pt(size)
        styles[name].font.color.rgb = RGBColor.from_string(color)
    add_header_footer(doc, title)


def title_page(doc, subtitle):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(LOGO), width=Inches(1.1))
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run('FINDRIX')
    r.bold = True; r.font.size = Pt(25); r.font.color.rgb = RGBColor.from_string(COPPER)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(subtitle)
    r.bold = True; r.font.size = Pt(18); r.font.color.rgb = RGBColor.from_string(DARK)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run('Documentación elaborada con base en la guía SENA “Manuales técnicos de la aplicación”.').italic = True
    for line in ['Proyecto: Findrix – aplicación web de finanzas personales', 'Versión: 1.1', 'Fecha de actualización: 02/12/2026', 'Elaborado por: [PENDIENTE: nombre completo y rol]']:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.add_run(line)
    doc.add_page_break()


def control(doc):
    doc.add_heading('Control del documento', level=1)
    t = doc.add_table(rows=4, cols=3)
    t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, h in enumerate(['Elaborado', 'Revisado', 'Aprobado']):
        set_cell_text(t.cell(0,j), h, True, 'FFFFFF', 10); shade(t.cell(0,j), COPPER)
    for i, label in enumerate(['Nombre completo:', 'Rol:', 'Fecha:'], start=1):
        for j in range(3): set_cell_text(t.cell(i,j), f'{label} [PENDIENTE]', False, None, 9)
    doc.add_paragraph()
    doc.add_heading('Control de versiones', level=2)
    t = doc.add_table(rows=3, cols=4); t.style = 'Table Grid'
    for j,h in enumerate(['Versión','Fecha','Autor','Descripción del cambio']): set_cell_text(t.cell(0,j),h,True,'FFFFFF',9); shade(t.cell(0,j),COPPER)
    rows = [('1.0','[PENDIENTE]','[PENDIENTE]','Versión inicial del manual.'),('1.1','02/12/2026','[PENDIENTE]','Actualización según guía SENA: administración, backup, tablero, métricas y espacios de evidencias.')]
    for i,row in enumerate(rows,1):
        for j,val in enumerate(row): set_cell_text(t.cell(i,j),val,False,None,8)


def make_user():
    doc = Document(); setup(doc, 'Manual de usuario'); title_page(doc, 'MANUAL DEL USUARIO')
    doc.add_heading('1. Alcance', level=1)
    doc.add_paragraph('Este manual explica el uso de Findrix para registrar y consultar ingresos, gastos, categorías, metas de ahorro y préstamos. También describe el acceso, la navegación, los mensajes de error y las funciones visibles para una cuenta administradora. Las operaciones deben ejecutarse únicamente con los datos y permisos asignados a cada cuenta.')
    add_placeholder(doc,'U-01','Pantalla inicial o portada de Findrix','Insertar aquí una captura de la pantalla inicial de la aplicación. Tomarla con el navegador en el tamaño que se usará durante la demostración.')
    doc.add_heading('2. Requisitos de conocimiento para operar el sistema', level=1)
    add_bullets(doc,['Informática básica y uso de navegadores web.','Conocimiento básico de formularios, botones y menús.','Comprensión de las políticas de contraseñas y protección de datos.','Para administración: conocer el alcance de activar o desactivar cuentas y no compartir información financiera.'])
    doc.add_heading('3. Requerimientos de hardware y software del equipo cliente', level=1)
    add_bullets(doc,['Equipo con navegador moderno compatible con JavaScript y almacenamiento local.','Google Chrome, Microsoft Edge, Firefox o Safari actualizado.','Conexión de red al frontend y a la API de Findrix.','Para el entorno local: frontend Vite y backend Node.js con PostgreSQL configurados por el equipo técnico.','La interfaz fue validada como objetivo en 375 px, 768 px y 1440 px; insertar evidencias en U-13, U-14 y U-15.'])
    doc.add_heading('4. Política de seguridad', level=1)
    doc.add_paragraph('No comparta contraseñas, tokens, enlaces de recuperación ni datos financieros. Cierre la sesión al terminar. Findrix almacena contraseñas con bcrypt, utiliza JWT para las rutas protegidas y verifica los tokens de Google en el backend. Una cuenta desactivada no puede iniciar sesión. El panel de administración está reservado para cuentas con rol administrador.')
    doc.add_heading('5. Ingreso al sistema', level=1)
    doc.add_paragraph('1. Abra la URL entregada por el equipo técnico. 2. Escriba su correo y contraseña. 3. Seleccione “Iniciar sesión”. 4. Si utiliza Google, seleccione “Continuar con Google” y elija la cuenta autorizada. 5. Espere la carga de los datos. Si la cuenta fue desactivada, solicite soporte al administrador.')
    add_placeholder(doc,'U-02','Ingreso con correo y contraseña','Insertar captura del formulario de Login con el botón visible y sin mostrar contraseñas reales.')
    add_placeholder(doc,'U-03','Ingreso con Google','Insertar captura del selector de Google o del botón de Findrix. Ocultar correos personales si el instructor lo solicita.')
    doc.add_heading('6. Mapa de navegación', level=1)
    doc.add_paragraph('La navegación principal se organiza así: Inicio, Movimientos, Metas y Más. En Más se encuentran Categorías, Reportes, Perfil, Seguridad y Ajustes. Cuando la cuenta es administradora aparece además Administración. En celular se usa la navegación inferior; en pantallas grandes se usa la barra lateral.')
    t=doc.add_table(rows=1,cols=3); t.style='Table Grid'
    for j,h in enumerate(['Sección','Acceso','Función']): set_cell_text(t.cell(0,j),h,True,'FFFFFF',9); shade(t.cell(0,j),COPPER)
    for row in [('Inicio','Inicio','Resumen, gráficas y próximos vencimientos.'),('Movimientos','Movimientos','Consulta y registro de gastos e ingresos.'),('Metas','Metas','Metas de ahorro y préstamos; abonos.'),('Más','Más','Categorías, reportes, perfil, seguridad y ajustes.'),('Administración','Más > Administración','Solo administradores: consultar y activar/desactivar cuentas.')]:
        cells=t.add_row().cells
        for j,val in enumerate(row): set_cell_text(cells[j],val,False,None,8)
    add_placeholder(doc,'U-04','Mapa de navegación','Insertar captura del menú completo en móvil o escritorio. Deben verse los nombres de las secciones.')
    doc.add_heading('7. Descripción de funciones del sistema', level=1)
    doc.add_heading('7.1 Inicio', level=2)
    doc.add_paragraph('En Inicio se observan los totales de ingresos y gastos del mes, las gráficas y el progreso de metas y préstamos. Si no existen datos, se muestra un estado vacío con una acción sugerida.')
    add_placeholder(doc,'U-05','Inicio con gráficas','Insertar captura de Inicio con datos de prueba. Si se prueba el estado vacío, agregar una segunda captura indicando que no hay registros.')
    doc.add_heading('7.2 Movimientos', level=2)
    doc.add_paragraph('Seleccione Movimientos. Use los filtros para revisar gastos o ingresos. Para registrar un movimiento, presione “Agregar”, seleccione Gasto o Ingreso, diligencie los campos, revise los datos y guarde. El formulario solo debe cerrarse cuando la API confirme el guardado.')
    add_placeholder(doc,'U-06','Crear gasto o ingreso','Insertar captura del formulario de Movimiento con campos diligenciados con datos ficticios.')
    doc.add_heading('7.3 Categorías', level=2)
    doc.add_paragraph('Abra Más > Categorías. Seleccione “Actualizar” para recargar desde el backend o “Nueva categoría” para crear una. Use un nombre claro y seleccione tipo, ícono y color.')
    add_placeholder(doc,'U-07','Categorías y botón Actualizar','Insertar captura del encabezado de Categorías con el botón Actualizar y la lista visible.')
    doc.add_heading('7.4 Metas de ahorro y préstamos', level=2)
    doc.add_paragraph('En Metas seleccione Ahorros o Préstamos. Cree una meta o préstamo, revise el monto y use “Agregar dinero”, “Registrar pago” o “Registrar devolución” según corresponda. El botón “Editar” con ícono de lápiz está disponible para que cada usuario modifique sus propias metas; el backend conserva la autenticación y la validación de propiedad.')
    add_placeholder(doc,'U-08','Metas de usuario','Insertar captura de Metas con una cuenta normal donde se vea el ícono Editar en una meta propia.')
    add_placeholder(doc,'U-09','Editar meta propia','Insertar captura del modal de edición con una cuenta normal, el botón Guardar cambios y el mensaje de éxito.')
    doc.add_heading('7.5 Administración de cuentas', level=2)
    doc.add_paragraph('Solo una cuenta con rol administrador puede abrir Más > Administración. Allí se muestran nombre, correo, rol, vinculación con Google, verificación y estado de cada cuenta. Presione “Desactivar” para bloquear una cuenta o “Activar” para habilitarla. No es posible desactivar la propia cuenta ni dejar el sistema sin administradores activos.')
    add_placeholder(doc,'U-10','Panel de administración','Insertar captura de la lista de cuentas, ocultando datos sensibles que no sean necesarios para la evaluación.')
    add_placeholder(doc,'U-11','Cuenta desactivada','Insertar captura de la respuesta o mensaje que aparece al intentar iniciar sesión con una cuenta desactivada.')
    doc.add_heading('7.6 Ajustes y notificaciones', level=2)
    doc.add_paragraph('En Más > Ajustes puede cambiar tema, color de acento, tamaño del texto y preferencias de notificaciones. Las notificaciones del navegador requieren permiso explícito. La PWA y Web Push dependen de la configuración VAPID del entorno.')
    add_placeholder(doc,'U-12','Ajustes y permisos','Insertar captura de Ajustes mostrando las preferencias y, si aplica, el permiso de notificaciones.')
    doc.add_heading('8. Mesa de ayuda', level=1)
    doc.add_paragraph('La mesa de ayuda y sus responsables deben ser definidos por el equipo antes del despliegue. Mientras no se diligencie la información, este apartado queda pendiente y no debe sustituirse con datos inventados.')
    t=doc.add_table(rows=5,cols=2); t.style='Table Grid'
    for i,(a,b) in enumerate([('Canal','[PENDIENTE: correo, formulario o herramienta]'),('Responsable de primer nivel','[PENDIENTE: nombre y rol]'),('Horario','[PENDIENTE]'),('Tiempo de primera respuesta','[PENDIENTE: ANS]'),('Escalamiento','[PENDIENTE: responsable técnico]')]):
        set_cell_text(t.cell(i,0),a,True,None,8); set_cell_text(t.cell(i,1),b,False,None,8)
    doc.add_heading('9. Mensajes de error y acción recomendada', level=1)
    t=doc.add_table(rows=1,cols=3); t.style='Table Grid'
    for j,h in enumerate(['Mensaje o situación','Causa probable','Acción']): set_cell_text(t.cell(0,j),h,True,'FFFFFF',8); shade(t.cell(0,j),COPPER)
    for row in [('Correo o contraseña incorrectos','Credenciales erróneas o cuenta desactivada','Revisar datos o contactar al administrador.'),('No se pudo conectar con el servidor','Backend apagado o URL API incorrecta','Verificar backend, .env y presionar Reintentar.'),('Se requiere una cuenta administradora','La cuenta no tiene rol administrador','Solicitar autorización; no intentar alterar el token.'),('Debe permanecer al menos un administrador activo','Se intenta desactivar al último administrador','Activar otra cuenta administradora antes de desactivar.'),('No se pudo guardar la información','Validación o error de API','Leer el mensaje del formulario, corregir y guardar de nuevo.')]:
        cells=t.add_row().cells
        for j,val in enumerate(row): set_cell_text(cells[j],val,False,None,8)
    doc.add_heading('10. Lista de capturas pendientes', level=1)
    doc.add_paragraph('Las cajas amarillas de este manual indican exactamente dónde debe pegarse cada captura. Tome las imágenes con datos ficticios, sin contraseñas, tokens ni secretos. Conserve el código U-01 a U-15 en el nombre del archivo para relacionarlo con el documento.')
    for code, desc in [('U-13','Responsive 375 px'),('U-14','Responsive 768 px'),('U-15','Responsive 1440 px')]: add_placeholder(doc,code,desc,'Insertar la captura de Chrome DevTools con el ancho indicado y sin scroll horizontal.')
    control(doc)
    doc.add_heading('Glosario', level=1)
    doc.add_paragraph('Administrador: cuenta exclusiva con permisos para consultar cuentas y activar/desactivar usuarios. JWT: token firmado usado para autorizar peticiones. API: interfaz HTTP del backend. PWA: aplicación web instalable. VAPID: claves usadas para Web Push.')
    path=OUT/'Manual-Usuario-Findrix-SENA.docx'; doc.save(path); return path


def make_technical():
    doc=Document(); setup(doc,'Manual técnico'); title_page(doc,'MANUAL TÉCNICO DE LA APLICACIÓN')
    doc.add_heading('1. Alcance',level=1)
    doc.add_paragraph('Este manual describe la arquitectura, plataforma, base de datos, código fuente, seguridad, administración, respaldo y soporte técnico de Findrix. Se orienta al equipo de desarrollo, soporte y evaluación. No incluye secretos de producción ni contraseñas reales.')
    doc.add_heading('Objetivo general',level=2); doc.add_paragraph('Documentar los componentes necesarios para instalar, operar, mantener y evaluar Findrix.')
    doc.add_heading('Límites',level=2); doc.add_paragraph('Las credenciales de PostgreSQL, SMTP, Google y VAPID deben configurarse fuera del repositorio. Las métricas de producción, ANS definitivos y pruebas no ejecutadas permanecen marcadas como pendientes.')
    doc.add_heading('2. Descripción de procesos',level=1)
    add_bullets(doc,['Autenticación local con bcrypt y JWT.','Autenticación Google mediante verificación server-side del ID token.','Gestión de ingresos, gastos, categorías, metas y préstamos.','Recordatorios dentro de la aplicación y Web Push cuando el entorno está configurado.','Administración de cuentas: consulta, activación y desactivación mediante rol administradora.'])
    add_placeholder(doc,'T-01','Diagrama de procesos o arquitectura','Insertar aquí el diagrama renderizado de arquitectura. Se encuentra también en docs/manuales-findrix/rendered/01-arquitectura.png.')
    doc.add_heading('3. Diagramas UML',level=1)
    doc.add_paragraph('Se incluyen diagramas editables en formato Mermaid en docs/manuales-findrix. Antes de la entrega final pueden reemplazarse o complementarse con diagramas UML del modelo académico.')
    add_placeholder(doc,'T-02','Diagrama de casos de uso','Insertar docs/manuales-findrix/rendered/02-casos-uso.png o una versión UML aprobada por la instructora.')
    add_placeholder(doc,'T-03','Diagrama de secuencia administrativo','Insertar docs/manuales-findrix/rendered/03-secuencia-admin.png, mostrando autorización, consulta y cambio de estado.')
    add_placeholder(doc,'T-04','Diagrama de clases','Insertar el diagrama de clases del proyecto. Si no existe, generarlo desde los módulos reales del backend y conservarlo como evidencia.')
    doc.add_heading('4. Administración de usuarios, roles y cuentas',level=1)
    doc.add_paragraph('La tabla usuario contiene rol y activo. Los roles disponibles son usuario y administrador. El administrador es exclusivo: solo una cuenta con rol administrador puede consultar cuentas y activar/desactivar usuarios. El backend valida el rol mediante requiereAdmin; ocultar un botón en el frontend no es la medida de seguridad.')
    t=doc.add_table(rows=1,cols=4); t.style='Table Grid'
    for j,h in enumerate(['Rol','Puede usar la app','Puede administrar cuentas','Puede editar metas']): set_cell_text(t.cell(0,j),h,True,'FFFFFF',8); shade(t.cell(0,j),COPPER)
    for row in [('usuario','Sí, si activo','No','Sí, sus propias metas'),('administrador','Sí, si activo','Sí','Sí, sus propias metas')]:
        cells=t.add_row().cells
        for j,val in enumerate(row): set_cell_text(cells[j],val,False,None,8)
    doc.add_paragraph('Reglas implementadas: no se puede desactivar la propia cuenta; no se puede desactivar al último administrador activo; una cuenta inactiva no puede iniciar sesión; las rutas administrativas responden 403 para otros roles.')
    add_placeholder(doc,'T-05','Swagger de administración','Insertar captura de /api/docs con GET /api/admin/usuarios y PATCH /api/admin/usuarios/{id}/activo.')
    doc.add_heading('5. Modelo relacional y diccionario de datos',level=1)
    doc.add_paragraph('El esquema principal está en findrix_backend/sql/schema.sql y las migraciones numeradas en findrix_backend/sql/migrations. La migración 005_administracion_usuarios.sql agrega rol, activo y actualizado_en sin borrar información.')
    t=doc.add_table(rows=1,cols=4); t.style='Table Grid'
    for j,h in enumerate(['Tabla/campo','Tipo','Propósito','Regla']): set_cell_text(t.cell(0,j),h,True,'FFFFFF',8); shade(t.cell(0,j),COPPER)
    for row in [('usuario.rol','TEXT','usuario o administrador','CHECK de valores permitidos'),('usuario.activo','BOOLEAN','Bloquea o habilita acceso','Por defecto true'),('usuario.google_sub','TEXT','Identificador Google','UNIQUE, sin confiar solo en frontend'),('usuario.contrasena','TEXT','Hash bcrypt','Puede ser NULL solo con Google'),('meta_ahorro.monto_meta','NUMERIC','Objetivo de ahorro','Debe ser mayor que cero'),('notificacion_suscripcion.endpoint','TEXT','Dispositivo Web Push','UNIQUE')]:
        cells=t.add_row().cells
        for j,val in enumerate(row): set_cell_text(cells[j],val,False,None,8)
    add_placeholder(doc,'T-06','Modelo relacional','Insertar el modelo de datos de PostgreSQL. Puede usarse findrix_backend/sql/modelo_datos.png y agregar las nuevas columnas usuario.rol y usuario.activo.')
    add_placeholder(doc,'T-07','Diccionario de datos','Insertar una captura o tabla del diccionario de datos completo, incluyendo usuario y las migraciones 001 a 005.')
    doc.add_heading('6. Descripción de la plataforma',level=1)
    add_bullets(doc,['Frontend: React 19, TypeScript, Vite, Tailwind CSS y Recharts.','Backend: Node.js, Express y PostgreSQL.','Autenticación: JWT, bcrypt y Google Identity Services.','Validación y documentación: Joi y Swagger.','Notificaciones: Web Push, node-cron y service worker PWA.','Calidad: Oxlint, TypeScript, node --check, npm audit y Locust.'])
    doc.add_heading('7. Documentación del código fuente',level=1)
    t=doc.add_table(rows=1,cols=3); t.style='Table Grid'
    for j,h in enumerate(['Ruta','Responsabilidad','Evidencia/captura']): set_cell_text(t.cell(0,j),h,True,'FFFFFF',8); shade(t.cell(0,j),COPPER)
    for row in [('findrix frontend/src/pages','Pantallas y flujos de usuario','[CAPTURA T-08: árbol frontend]'),('findrix frontend/src/context','Sesión, preferencias y datos de la app','[CAPTURA T-09: contextos]'),('findrix_backend/src/routes','Rutas HTTP y Swagger','[CAPTURA T-10: rutas]'),('findrix_backend/src/controllers','Entrada/salida HTTP','[CAPTURA T-11: controllers]'),('findrix_backend/src/services','Lógica de negocio','[CAPTURA T-12: services]'),('findrix_backend/src/repositories','SQL y mapeos a camelCase','[CAPTURA T-13: repositories]'),('findrix_backend/sql','Esquema y migraciones','[CAPTURA T-14: SQL]')]:
        cells=t.add_row().cells
        for j,val in enumerate(row): set_cell_text(cells[j],val,False,None,8)
    doc.add_heading('8. Backup y restauración de PostgreSQL',level=1)
    doc.add_paragraph('Ejecute estos comandos desde una terminal con pg_dump y pg_restore disponibles. Sustituya los valores entre corchetes; no publique contraseñas en el repositorio.')
    for code in ['pg_dump -h [HOST] -p [PUERTO] -U [USUARIO] -d findrix -F c -f backups/findrix_$(date +%Y%m%d_%H%M).backup','createdb -h [HOST] -p [PUERTO] -U [USUARIO] findrix_restauracion','pg_restore -h [HOST] -p [PUERTO] -U [USUARIO] -d findrix_restauracion --clean --if-exists backups/findrix_[FECHA].backup']:
        p=doc.add_paragraph(); r=p.add_run(code); r.font.name='Consolas'; r.font.size=Pt(8)
    doc.add_paragraph('Procedimiento de validación: restaurar en una base vacía, comprobar que existan las tablas usuario, categoria, gasto, ingreso, meta_ahorro, prestamo, recuperacion_contrasena y notificacion_suscripcion, y validar conteos antes y después. Responsable, frecuencia, ubicación y RTO/RPO quedan [PENDIENTE] hasta ser definidos por el equipo.')
    add_placeholder(doc,'T-15','Backup generado','Insertar captura del comando ejecutado y del archivo .backup creado, sin mostrar contraseñas.')
    add_placeholder(doc,'T-16','Restauración validada','Insertar captura de la base restaurada y conteo de tablas/registros.')
    doc.add_heading('9. Acuerdos de niveles de servicio (ANS)',level=1)
    t=doc.add_table(rows=1,cols=4); t.style='Table Grid'
    for j,h in enumerate(['Severidad','Ejemplo','Primera respuesta','Escalamiento']): set_cell_text(t.cell(0,j),h,True,'FFFFFF',8); shade(t.cell(0,j),COPPER)
    for row in [('Crítica','Sistema no inicia o pérdida de datos','[PENDIENTE]','Líder técnico'),('Alta','No se puede iniciar sesión o API caída','[PENDIENTE]','Backend'),('Media','Función degradada con alternativa','[PENDIENTE]','Soporte funcional'),('Baja','Texto o ajuste visual','[PENDIENTE]','Backlog')]:
        cells=t.add_row().cells
        for j,val in enumerate(row): set_cell_text(cells[j],val,False,None,8)
    doc.add_heading('10. Métricas y reporte de defectos',level=1)
    doc.add_paragraph('La hoja “Métricas y defectos” acompaña este manual. Solo deben diligenciarse métricas a partir de casos ejecutados y defectos reproducibles. Los valores no comprobados se mantienen como [PENDIENTE].')
    add_placeholder(doc,'T-17','Métricas de calidad','Insertar captura del archivo de métricas con casos ejecutados, aprobados, fallidos, bloqueados y defectos por severidad.')
    control(doc)
    doc.add_heading('Glosario y referencias',level=1)
    doc.add_paragraph('ANS: Acuerdo de Nivel de Servicio. JWT: JSON Web Token. PWA: Progressive Web App. VAPID: claves de autenticación para Web Push. Repository: capa de acceso a datos. ISO/IEC 25010: modelo de calidad usado en la evaluación RNF.')
    doc.add_paragraph('Referencia base: SENA, “Manuales técnicos de la aplicación”, FAVA. Referencia de calidad: ISO/IEC 25010, según la matriz RNF de Findrix.')
    path=OUT/'Manual-Tecnico-Findrix-SENA.docx'; doc.save(path); return path

if __name__=='__main__':
    print(make_user())
    print(make_technical())

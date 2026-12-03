from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.drawing.image import Image
from pathlib import Path

ROOT=Path('/home/ubuntu/PROYECT-F'); OUT=ROOT/'docs/manuales-findrix'; LOGO=ROOT/'findrix frontend/src/assets/findrix-icon.png'
COPPER='A65E3B'; LIGHT='F4EEE9'; YELLOW='FFF2CC'; GREEN='E2F0D9'; RED='FCE4D6'; BLUE='DDEBF7'

def style_sheet(ws, title, headers):
    ws.append([title]); ws.append([]); ws.append(headers)
    for cell in ws[1]: cell.font=Font(size=14,bold=True,color=COPPER)
    for cell in ws[3]: cell.font=Font(bold=True,color='FFFFFF'); cell.fill=PatternFill('solid',fgColor=COPPER); cell.alignment=Alignment(wrap_text=True,vertical='center')
    ws.freeze_panes='A4'; ws.auto_filter.ref=f'A3:{get_column_letter(len(headers))}3'
    if LOGO.exists():
        img=Image(str(LOGO)); img.width=55; img.height=55; ws.add_image(img,'A1')

def finish(ws, widths):
    thin=Side(style='thin',color='D9D9D9')
    for row in ws.iter_rows():
        for c in row:
            c.alignment=Alignment(wrap_text=True,vertical='top')
            c.border=Border(bottom=thin)
    for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w

# Kanban
wb=Workbook(); ws=wb.active; ws.title='Tablero Kanban'
headers=['Pendiente','En progreso','En revisión','Hecho']
style_sheet(ws,'Tablero de seguimiento Findrix',headers)
items=[
 ('Manual de usuario conforme guía SENA','Equipo documentación','02/12/2026','Secciones U-01 a U-15 y control documental','En revisión'),
 ('Manual técnico conforme guía SENA','Equipo documentación','02/12/2026','Secciones T-01 a T-17 y control documental','En revisión'),
 ('Rol administrador exclusivo','Backend/frontend','02/12/2026','Middleware 403, menú oculto y panel de cuentas','Hecho'),
 ('Activar/desactivar cuentas','Backend/frontend','02/12/2026','No propia cuenta; no último admin; migración 005','Hecho'),
 ('Editar metas propias','Backend/frontend','02/12/2026','PUT autenticado con validación de propiedad y botón Editar para usuarios','Hecho'),
 ('Backup y restauración PostgreSQL','Equipo técnico','[PENDIENTE]','Backup generado y restauración verificada','Pendiente'),
 ('Métricas y reporte de defectos','QA','02/12/2026','Casos reales, estados y defectos sin inventar','En revisión'),
 ('Capturas U-01 a U-15 y T-01 a T-17','Equipo documentación','[PENDIENTE]','Cada marcador reemplazado por evidencia real','Pendiente'),
 ('Revisión final de instructora','Instructora','[PENDIENTE]','Cumplimiento de guía y lista de chequeo','Pendiente'),
]
for item in items:
    col=headers.index(item[4])+1
    ws.cell(ws.max_row+1,col).value=f'{item[0]}\nResponsable: {item[1]}\nFecha: {item[2]}\nAceptación: {item[3]}'
    ws.cell(ws.max_row,col).fill=PatternFill('solid',fgColor={'Pendiente':YELLOW,'En progreso':BLUE,'En revisión':YELLOW,'Hecho':GREEN}[item[4]])
finish(ws,[32,32,32,32])
wb.save(OUT/'Tablero-Findrix-SENA.xlsx')

# Metrics and defects
wb=Workbook(); ws=wb.active; ws.title='Resumen métricas'
style_sheet(ws,'Métricas y reporte de defectos Findrix',['Indicador','Valor','Fuente/evidencia','Estado'])
metrics=[
 ('Casos de prueba documentados','14','Matriz RNF de Findrix','Disponible'),
 ('Casos ejecutados con resultado comprobado','[PENDIENTE: consolidar ejecución]','Plan de pruebas y capturas','Pendiente'),
 ('Casos aprobados comprobados','Locust 0 % fallos; lint/build/sintaxis/arquitectura aprobados','Informe de calidad','Parcial'),
 ('Casos fallidos','[PENDIENTE]','Registro de defectos','Pendiente'),
 ('Casos bloqueados','[PENDIENTE]','Registro de ejecución','Pendiente'),
 ('Cobertura de requisitos','[PENDIENTE: calcular al cerrar ejecución]','Matriz RNF','Pendiente'),
 ('Cobertura automatizada de código','No disponible: no existe suite automatizada','Auditoría del repositorio','No implementado'),
 ('Defectos críticos/altos/medios/bajos','[PENDIENTE: registrar defectos reales]','Reporte de defectos','Pendiente'),
 ('npm audit frontend','0 vulnerabilidades de producción','Terminal','Aprobado'),
 ('npm audit backend','11 vulnerabilidades: 5 moderadas, 5 altas y 1 crítica','Terminal','Requiere atención'),
 ('Locust','50 usuarios; 0 % fallos; p95 dentro del criterio configurado','Captura 05-locust / Word','Aprobado'),
]
for row in metrics: ws.append(row)
finish(ws,[34,34,42,24])

ws2=wb.create_sheet('Reporte de defectos')
style_sheet(ws2,'Reporte de defectos',['ID','Módulo','Descripción','Pasos para reproducir','Esperado vs obtenido','Severidad','Prioridad','Estado','Responsable','Fecha'])
for row in [
 ('DEF-001','Dependencias backend','npm audit reporta 11 vulnerabilidades','Ejecutar npm audit --omit=dev en findrix_backend','Esperado: 0 vulnerabilidades. Obtenido: 5 moderadas, 5 altas y 1 crítica.','Alta','Alta','Abierto','[PENDIENTE]','02/12/2026'),
 ('DEF-002','Pruebas automatizadas','No existe suite de cobertura automatizada','Buscar scripts Vitest/Jest y ejecutar coverage','Esperado: reporte de cobertura. Obtenido: no implementado.','Media','Media','Abierto','[PENDIENTE]','02/12/2026'),
 ('DEF-003','Documentación','Capturas finales aún deben pegarse en los marcadores','Abrir manual y revisar cajas amarillas U/T','Esperado: evidencia incrustada. Obtenido: marcador pendiente.','Baja','Media','Pendiente','Equipo documentación','02/12/2026'),
 ('DEF-004','Backup PostgreSQL','No hay evidencia ejecutada de restauración en la entrega','Generar pg_dump y restaurar en BD vacía','Esperado: backup y restauración verificados. Obtenido: pendiente.','Alta','Alta','Pendiente','[PENDIENTE]','02/12/2026'),
]: ws2.append(row)
finish(ws2,[12,18,32,35,42,12,12,16,20,14])
ws3=wb.create_sheet('Checklist métricas')
style_sheet(ws3,'Checklist de cierre',['Punto','Qué debe comprobarse','Evidencia','Estado'])
for row in [
 ('Métricas','Casos totales, ejecutados, aprobados, fallidos, bloqueados','Plan de pruebas consolidado','Pendiente'),
 ('Defectos','ID, módulo, pasos, severidad, prioridad, estado','Reporte de defectos','En revisión'),
 ('Backup','Archivo generado y restauración en BD vacía','Capturas T-15 y T-16','Pendiente'),
 ('Tablero','Tarjetas con responsable, fecha, aceptación y evidencia','Tablero-Findrix-SENA.xlsx','En revisión'),
 ('Manual usuario','Guía SENA y capturas U-01 a U-15','Manual-Usuario-Findrix-SENA.docx','En revisión'),
 ('Manual técnico','Guía SENA y capturas T-01 a T-17','Manual-Tecnico-Findrix-SENA.docx','En revisión'),
]: ws3.append(row)
finish(ws3,[20,55,35,20])
wb.save(OUT/'Metricas-y-defectos-Findrix-SENA.xlsx')
print(OUT/'Tablero-Findrix-SENA.xlsx')
print(OUT/'Metricas-y-defectos-Findrix-SENA.xlsx')

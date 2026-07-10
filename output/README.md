# Documentación dinámica Odoo

- **Instancia:** https://eliseoagrak01.odoo.com
- **Descargado:** 2026-07-10T22:44:28.868111+00:00
- **Auth:** bearer
- **Módulos instalados:** 70
- **Modelos documentados:** 263

## Estructura

- `index.json` — índice global (módulos, modelos, campos, métodos)
- `models/<modelo>.json` — detalle por modelo (fields_get, firmas, docstrings)
- `modules.json` — lista de módulos instalados

## Consumir la API JSON-2

Documentación oficial: https://www.odoo.com/documentation/19.0/developer/reference/external_api.html

```http
POST https://eliseoagrak01.odoo.com/json/2/res.partner/search_read
Authorization: bearer <API_KEY>
Content-Type: application/json

{"domain": [], "fields": ["name"], "limit": 10}
```

## Modelos (índice)

| Modelo | Nombre | Métodos | Campos |
|--------|--------|---------|--------|
| `ai.agent` | Agente de IA | 65 | 20 |
| `ai.agent.source` | Origen del agente de IA | 69 | 22 |
| `ai.attachment.vacuum` | Archivos adjuntos creados con IA que no se usan y deben eliminarse de forma automática | 63 | 7 |
| `ai.composer` | Configuraciones del modelo de IA (instrucciones del sistema) para redactar textos. | 63 | 15 |
| `ai.embedding` | Incrustación de segmentos adjuntos | 62 | 13 |
| `ai.prompt.button` | Instrucción que puede adjuntarse a las reglas de la interfaz de usuario de la IA para acceso rápido. | 62 | 12 |
| `ai.session` | Sesión de IA | 62 | 16 |
| `ai.session.event` | Evento de sesión de IA | 62 | 8 |
| `ai.topic` | Crea un tema que aproveche las instrucciones y herramientas para orientar a la IA de Odoo y que pueda ayudar al usuario con sus tareas. | 62 | 11 |
| `auth.passkey.key` | Llave de acceso | 64 | 10 |
| `auth.passkey.key.create` | Crear una llave de acceso | 63 | 7 |
| `auth_totp.device` | Dispositivo de autenticación | 65 | 7 |
| `auth_totp.wizard` | Asistente de la configuración de la autenticación de dos factores | 63 | 11 |
| `barcode.nomenclature` | Nomenclatura del código de barras | 71 | 11 |
| `barcode.rule` | Regla del código de barras | 62 | 17 |
| `base.document.layout` | Diseño de documentos de la empresa | 64 | 31 |
| `base.enable.profiling.wizard` | Habilitar análisis de rendimiento por cierto tiempo | 63 | 8 |
| `base.import.module` | Importar módulo | 65 | 12 |
| `base.language.export` | Exportar idioma | 63 | 16 |
| `base.language.import` | Importar idioma | 63 | 11 |
| `base.language.install` | Instalar idioma | 65 | 9 |
| `base.module.install.request` | Solicitud de activación de módulo | 63 | 11 |
| `base.module.install.review` | Revisión de la activación del módulo | 63 | 9 |
| `base.module.uninstall` | Desinstalar módulo | 63 | 13 |
| `base.module.update` | Actualizar módulo | 64 | 9 |
| `base.module.upgrade` | Actualizar módulo | 66 | 7 |
| `base.partner.merge.automatic.wizard` | Asistente de fusión de contactos | 68 | 20 |
| `base.partner.merge.line` | Fusionar línea de contacto | 62 | 9 |
| `base_import.import` | Importación base | 65 | 10 |
| `base_import.mapping` | Mapeo de la importación de base | 62 | 9 |
| `change.password.own` | Usuario, asistente de cambio de contraseña propia | 63 | 8 |
| `change.password.user` | Usuario, asistente de cambio de contraseña | 63 | 10 |
| `change.password.wizard` | Asistente para cambiar contraseña | 63 | 7 |
| `clearing.label` | Etiqueta del número de compensación de la cuenta bancaria | 62 | 9 |
| `confirm.stock.sms` | Confirmar existencias por SMS | 64 | 7 |
| `decimal.precision` | Precisión decimal | 63 | 8 |
| `digest.digest` | Resumen | 70 | 23 |
| `digest.test` | Asistente de ejemplo de resumen | 63 | 8 |
| `digest.tip` | Resumen de la propina | 62 | 11 |
| `discuss.call.history` | Mantener el historial de la llamada | 62 | 11 |
| `discuss.category` | Categoría de conversación | 62 | 9 |
| `discuss.channel` | Canal de conversaciones | 88 | 53 |
| `discuss.channel.member` | Miembro del canal | 62 | 23 |
| `discuss.channel.rtc.session` | Sesión de comunicación en tiempo real por correo | 63 | 14 |
| `discuss.gif.favorite` | Marcar un GIF de Tenor API como favorito | 62 | 7 |
| `discuss.voice.metadata` | Metadatos para los archivos adjuntos de voz | 62 | 7 |
| `fetchmail.server` | Servidor de correos entrantes | 68 | 34 |
| `html_editor.converter.test` | Prueba del convertidor de editor HTML | 62 | 17 |
| `html_editor.converter.test.sub` | Subprueba del convertidor de editor HTML | 62 | 7 |
| `iap.account` | Cuenta para compras dentro de la aplicación | 88 | 35 |
| `iap.service` | Servicio de compras dentro de la aplicación | 62 | 13 |
| `iap.service.pack` | Paquete de servicio de compras dentro de la aplicación | 62 | 11 |
| `ir.actions.act_url` | URL de la acción | 63 | 17 |
| `ir.actions.act_window` | Ventana de acción | 63 | 32 |
| `ir.actions.act_window.view` | Vista de ventana de acción | 62 | 11 |
| `ir.actions.act_window_close` | Acción - Cierre de ventana | 63 | 15 |
| `ir.actions.actions` | Acción | 63 | 15 |
| `ir.actions.client` | Acción del cliente | 63 | 21 |
| `ir.actions.report` | Acción de reporte | 74 | 27 |
| `ir.actions.server` | Acción del servidor | 93 | 101 |
| `ir.actions.server.history` | Historial de acciones del servidor | 62 | 8 |
| `ir.actions.todo` | Asistente de configuración | 65 | 10 |
| `ir.asset` | Activo | 62 | 13 |
| `ir.attachment` | Archivos adjuntos | 70 | 32 |
| `ir.config_parameter` | Parámetro del sistema | 71 | 8 |
| `ir.cron` | Acción planificada | 90 | 112 |
| `ir.cron.progress` | Progreso de la acción programada | 62 | 11 |
| `ir.cron.trigger` | Acción activada | 62 | 8 |
| `ir.default` | Valor predeterminado | 65 | 11 |
| `ir.demo` | Demostración | 63 | 6 |
| `ir.demo_failure` | Error en la demostración | 62 | 9 |
| `ir.demo_failure.wizard` | Asistente para error de datos de demostración | 63 | 8 |
| `ir.embedded.actions` | Acción incrustada | 62 | 21 |
| `ir.exports` | Exportaciones | 62 | 9 |
| `ir.exports.line` | Línea de exportaciones | 62 | 8 |
| `ir.filters` | Filtro | 64 | 17 |
| `ir.logging` | Inicio de sesión | 62 | 14 |
| `ir.mail_server` | Servidor de correo | 67 | 33 |
| `ir.model` | Modelo | 65 | 26 |
| `ir.model.access` | Acceso al modelo | 63 | 14 |
| `ir.model.constraint` | Restricción del modelo | 62 | 12 |
| `ir.model.data` | Datos del modelo | 64 | 13 |
| `ir.model.fields` | Campo | 65 | 53 |
| `ir.model.fields.selection` | Selección de campos | 62 | 10 |
| `ir.model.relation` | Modelo relacional | 62 | 9 |
| `ir.module.category` | Aplicación | 62 | 16 |
| `ir.module.module` | Módulo | 83 | 41 |
| `ir.module.module.dependency` | Dependencia del módulo | 63 | 7 |
| `ir.module.module.exclusion` | Exclusión del módulo | 62 | 10 |
| `ir.profile` | Resultado del análisis de rendimiento | 64 | 17 |
| `ir.rule` | Regla | 62 | 17 |
| `ir.sequence` | Secuencia | 65 | 19 |
| `ir.sequence.date_range` | Rango de fechas de la secuencia | 62 | 11 |
| `ir.ui.menu` | Menú | 66 | 17 |
| `ir.ui.view` | Vista | 74 | 29 |
| `ir.ui.view.custom` | Vista personalizada | 62 | 9 |
| `lot.label.layout` | Elija el diseño de la hoja para imprimir etiquetas de lotes | 63 | 9 |
| `mail.activity` | Actividad | 75 | 30 |
| `mail.activity.plan` | Plan de actividad | 62 | 14 |
| `mail.activity.plan.template` | Plantilla del plan de actividad | 62 | 20 |
| `mail.activity.schedule` | Asistente para planificar actividades | 66 | 29 |
| `mail.activity.schedule.line` | Línea de programar la actividad de correo | 62 | 10 |
| `mail.activity.type` | Tipo de actividad | 62 | 26 |
| `mail.alias` | Alias de correo | 64 | 19 |
| `mail.alias.domain` | Dominio de correo electrónico | 62 | 15 |
| `mail.blacklist` | Exclusión del correo | 79 | 20 |
| `mail.blacklist.remove` | Asistente para eliminar los correos electrónicos de la lista de exclusión | 63 | 8 |
| `mail.canned.response` | Respuesta predefinida | 62 | 12 |
| `mail.compose.message` | Asistente de redacción de correo electrónico | 67 | 52 |
| `mail.followers` | Seguidor del documento | 62 | 9 |
| `mail.followers.edit` | Asistente para editar seguidores | 63 | 12 |
| `mail.gateway.allowed` | Puerta de enlace de correo permitida | 62 | 8 |
| `mail.guest` | Invitado | 62 | 26 |
| `mail.ice.server` | Servidor ICE | 62 | 10 |
| `mail.link.preview` | Almacenar los datos de la vista previa del enlace | 62 | 15 |
| `mail.mail` | Correo saliente | 70 | 74 |
| `mail.message` | Mensaje | 69 | 56 |
| `mail.message.link.preview` | Enlace entre la previsualización de enlaces y mensajes | 62 | 11 |
| `mail.message.reaction` | Reacción de mensaje | 62 | 6 |
| `mail.message.schedule` | Mensaje programado | 63 | 9 |
| `mail.message.subtype` | Subtipo de mensaje | 63 | 16 |
| `mail.message.translation` | Traducción de mensajes | 62 | 10 |
| `mail.notification` | Mensaje de notificación | 63 | 18 |
| `mail.poll` | Encuesta | 62 | 13 |
| `mail.poll.option` | Opción de la encuesta | 62 | 12 |
| `mail.poll.vote` | Voto de la encuesta | 62 | 10 |
| `mail.presence` | Conexión del usuario/invitado | 62 | 7 |
| `mail.push` | Notificación push | 62 | 8 |
| `mail.push.device` | Dispositivo de notificación push | 65 | 10 |
| `mail.scheduled.message` | Mensaje programado | 64 | 18 |
| `mail.template` | Plantilla de correo electrónico | 68 | 37 |
| `mail.template.preview` | Vista previa de la plantilla del correo electrónico | 62 | 24 |
| `mail.template.reset` | Restablecer plantilla de correo | 63 | 7 |
| `phone.blacklist` | Lista de exclusión de números telefónicos | 81 | 20 |
| `phone.blacklist.remove` | Eliminar teléfono de la lista de exclusión | 63 | 8 |
| `picking.label.type` | Elija si se deben imprimir etiquetas de producto o de número de lote o de serie | 63 | 8 |
| `portal.entry` | Entrada del portal | 63 | 15 |
| `portal.share` | Compartir portal | 63 | 13 |
| `portal.wizard` | Otorgar acceso al portal | 63 | 9 |
| `portal.wizard.user` | Configuración del portal del usuario | 66 | 14 |
| `privacy.log` | Registro de privacidad | 62 | 13 |
| `privacy.lookup.wizard` | Asistente de búsqueda de privacidad | 64 | 13 |
| `privacy.lookup.wizard.line` | Línea de asistente de búsqueda de privacidad | 66 | 16 |
| `product.attribute` | Atributo de producto | 63 | 16 |
| `product.attribute.custom.value` | Valor personalizado del atributo del producto | 62 | 9 |
| `product.attribute.value` | Valor del atributo | 65 | 19 |
| `product.base.unit` | Unidad de medida para el precio por unidad en productos. | 62 | 7 |
| `product.category` | Categoría del producto | 77 | 32 |
| `product.combo` | Combo de productos | 62 | 13 |
| `product.combo.item` | Artículo del compro de productos | 62 | 12 |
| `product.document` | Documento de producto | 62 | 35 |
| `product.fetch.image.wizard` | Obtener imágenes de producto desde Barcode Lookup según el código de barras del producto, | 63 | 10 |
| `product.label.layout` | Elige el diseño de la hoja para imprimir etiquetas | 63 | 19 |
| `product.pricelist` | Lista de precios | 87 | 36 |
| `product.pricelist.item` | Regla de la lista de precios | 62 | 36 |
| `product.product` | Variante del producto | 102 | 143 |
| `product.removal` | Estrategia de remoción | 62 | 8 |
| `product.replenish` | Reabastecimiento de producto | 63 | 19 |
| `product.supplierinfo` | Lista de precios del proveedor | 62 | 23 |
| `product.tag` | Etiqueta del producto | 62 | 14 |
| `product.template` | Producto | 100 | 115 |
| `product.template.attribute.line` | Línea del atributo de la plantilla del producto | 63 | 13 |
| `product.template.attribute.value` | Valor del atributo de la plantilla del producto | 63 | 23 |
| `product.uom` | Enlace entre los productos y sus unidades de medida | 62 | 10 |
| `properties.base.definition` | Definición base de las propiedades | 63 | 8 |
| `publisher_warranty.contract` | Contrato de garantía del editor | 63 | 2 |
| `report.layout` | Diseño del reporte | 62 | 11 |
| `report.paperformat` | Configuración del formato de papel | 62 | 24 |
| `report.stock.quantity` | Reporte de cantidad de existencias | 62 | 9 |
| `res.company` | Empresa | 71 | 76 |
| `res.config` | Configuración | 69 | 6 |
| `res.config.settings` | Ajustes de configuración | 81 | 136 |
| `res.country` | País | 63 | 20 |
| `res.country.group` | Grupo del país | 62 | 10 |
| `res.country.state` | Estado | 62 | 9 |
| `res.currency` | Moneda | 69 | 22 |
| `res.currency.rate` | Tasa de cambio | 63 | 13 |
| `res.device` | Dispositivo | 62 | 17 |
| `res.device.log` | Registro del dispositivo | 62 | 15 |
| `res.group.functional` | Funcional de grupo | 62 | 19 |
| `res.groups` | Grupos de acceso | 63 | 26 |
| `res.groups.privilege` | Privilegio | 62 | 12 |
| `res.lang` | Idioma | 67 | 20 |
| `res.partner` | Contacto | 109 | 117 |
| `res.partner.bank` | Cuenta bancaria | 64 | 29 |
| `res.partner.category` | Etiqueta del contacto | 62 | 13 |
| `res.partner.industry` | Industria | 62 | 9 |
| `res.role` | Representa un rol en el sistema utilizado para categorizar a los usuarios. Cada rol tiene un nombre único y puede estar asociado a varios usuarios. Puede mencionar a los roles en los mensajes para notificar a todos los usuarios asociados. | 62 | 9 |
| `res.session` | Sesión | 63 | 18 |
| `res.users` | Usuario | 96 | 168 |
| `res.users.apikeys` | Clave de usuario API | 65 | 7 |
| `res.users.apikeys.description` | Descripción de la clave API | 64 | 9 |
| `res.users.apikeys.show` | Mostrar clave API | 62 | 3 |
| `res.users.deletion` | Solicitud de eliminación de usuario | 62 | 9 |
| `res.users.identitycheck` | Asistente de verificación de contraseñas | 64 | 8 |
| `res.users.log` | Registro de usuarios | 62 | 6 |
| `res.users.settings` | Ajustes de usuario | 66 | 12 |
| `res.users.settings.embedded.action` | Ajustes del usuario para acciones incrustadas | 62 | 13 |
| `res.users.settings.volumes` | Ajustes de volumen del usuario | 62 | 10 |
| `reset.view.arch.wizard` | Asistente para restablecer la arquitectura de la vista | 63 | 13 |
| `resource.calendar` | Tiempo de trabajo de recursos | 68 | 24 |
| `resource.calendar.attendance` | Detalle del trabajo | 63 | 16 |
| `resource.calendar.leaves` | Detalle de la pausa del recurso | 63 | 13 |
| `resource.resource` | Recurso | 62 | 22 |
| `server.action.history.wizard` | Asistente de historial de acciones del servidor | 63 | 10 |
| `sms.account.code` | Asistente para código de verificación para cuenta de SMS | 63 | 8 |
| `sms.account.phone` | Asistente de registro de número de teléfono para cuenta de SMS | 63 | 8 |
| `sms.account.sender` | Asistente para nombre de remitente para cuenta de SMS | 63 | 8 |
| `sms.composer` | Asistente de envío de SMS | 64 | 28 |
| `sms.sms` | SMS salientes | 67 | 16 |
| `sms.template` | Plantillas de SMS | 65 | 14 |
| `sms.template.preview` | Previsualización de la plantilla de SMS | 62 | 12 |
| `sms.template.reset` | Restablecer las plantillas de SMS | 63 | 7 |
| `sms.tracker` | Vincula SMS a los modelos de seguimiento de correo y mensajes de texto | 62 | 8 |
| `snailmail.letter` | Carta de correo postal | 64 | 30 |
| `spreadsheet.cell.thread` | Hilo de conversación de la hoja de cálculo | 78 | 19 |
| `spreadsheet.dashboard` | Tablero de Hojas de cálculo | 77 | 26 |
| `spreadsheet.dashboard.group` | Grupo de tableros | 62 | 10 |
| `spreadsheet.dashboard.share` | Copia de una hoja de cálculo compartida | 75 | 22 |
| `spreadsheet.revision` | Revisión colaborativa de hojas de cálculo | 62 | 15 |
| `stock.backorder.confirmation` | Confirmación de orden parcial | 64 | 11 |
| `stock.backorder.confirmation.line` | Línea de confirmación de órdenes parciales | 62 | 9 |
| `stock.inventory.adjustment.name` | Referencia/motivo del ajuste de inventario | 63 | 9 |
| `stock.inventory.conflict` | Conflicto en el inventario | 64 | 8 |
| `stock.inventory.warning` | Advertencia del ajuste de inventario | 64 | 7 |
| `stock.location` | Ubicación de inventario | 64 | 32 |
| `stock.lot` | Número de serie/lote | 91 | 44 |
| `stock.move` | Movimiento de stock | 72 | 82 |
| `stock.move.line` | Movimientos de producto (línea de movimiento de stock) | 66 | 68 |
| `stock.orderpoint.snooze` | Posponer punto de orden | 63 | 9 |
| `stock.package` | Paquete | 68 | 30 |
| `stock.package.destination` | Destino del paquete de existencias | 63 | 9 |
| `stock.package.history` | Historial del paquete en stock | 63 | 19 |
| `stock.package.type` | Tipo de paquete de existencias | 62 | 23 |
| `stock.picking` | Transferir | 127 | 87 |
| `stock.picking.type` | Tipo de recolección | 70 | 67 |
| `stock.put.in.pack` | Asistente para incluir en el paquete | 63 | 13 |
| `stock.putaway.rule` | Regla de almacenamiento | 62 | 16 |
| `stock.quant` | Quants | 84 | 38 |
| `stock.quant.relocate` | Traslado de las cantidades de existencias | 63 | 15 |
| `stock.quantity.history` | Historial de cantidad de existencias | 63 | 7 |
| `stock.reference` | Referencia entre documentos de inventario | 62 | 9 |
| `stock.replenishment.info` | Información de reabastecimiento del proveedor de inventario | 62 | 18 |
| `stock.replenishment.option` | Opción de reabastecimiento de almacén de existencias | 65 | 16 |
| `stock.report` | Reporte de existencias | 62 | 20 |
| `stock.request.count` | Solicitar un recuento de inventario | 63 | 10 |
| `stock.route` | Ruta de inventario | 62 | 21 |
| `stock.rule` | Regla de inventario | 64 | 28 |
| `stock.rules.report` | Reporte de reglas de existencias | 63 | 10 |
| `stock.scrap.reason.tag` | Etiqueta del motivo de descarte | 62 | 9 |
| `stock.storage.category` | Categoría de almacenamiento | 62 | 15 |
| `stock.storage.category.capacity` | Capacidad de la categoría de almacenamiento | 62 | 12 |
| `stock.traceability.report` | Reporte de trazabilidad | 66 | 6 |
| `stock.warehouse` | Almacén | 67 | 34 |
| `stock.warehouse.orderpoint` | Regla de inventario mínimo | 69 | 40 |
| `stock.warn.insufficient.qty.scrap` | Advertir de cantidad de desecho insuficiente | 64 | 12 |
| `stock.zero.demand.confirmation` | Confirmación de cero demanda | 64 | 7 |
| `stock_barcode.cancel.operation` | Cancelar la operación | 63 | 8 |
| `uom.uom` | Unidad de medida del producto | 66 | 17 |
| `update.product.attribute.value` | Actualizar el valor del atributo del producto | 63 | 10 |
| `web_tour.tour` | Recorrido | 66 | 14 |
| `web_tour.tour.step` | Paso del recorrido | 63 | 12 |
| `wizard.ir.model.menu.create` | Asistente para crear menú | 63 | 8 |

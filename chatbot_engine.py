import re
import random

class ChatbotArrendamiento:
    def __init__(self):
        # Base de datos de propiedades
        self.propiedades = {
            "apt_centro_01": {
                "tipo": "Apartamento",
                "ubicacion": "Centro",
                "precio": 1200000,
                "habitaciones": 2,
                "banos": 1,
                "area": 65,
                "caracteristicas": ["Amoblado", "Parqueadero", "Cerca al metro"],
                "disponible": True
            },
            "casa_norte_01": {
                "tipo": "Casa",
                "ubicacion": "Norte",
                "precio": 2500000,
                "habitaciones": 3,
                "banos": 2,
                "area": 120,
                "caracteristicas": ["Jardín", "Garaje doble", "Zona residencial"],
                "disponible": True
            },
            "apt_sur_01": {
                "tipo": "Apartamento",
                "ubicacion": "Sur",
                "precio": 900000,
                "habitaciones": 1,
                "banos": 1,
                "area": 45,
                "caracteristicas": ["Cerca a universidades", "Transporte público"],
                "disponible": True
            },
            "local_centro_01": {
                "tipo": "Local Comercial",
                "ubicacion": "Centro",
                "precio": 3000000,
                "area": 80,
                "caracteristicas": ["Vitrina grande", "Baño", "Zona comercial"],
                "disponible": True
            },
            "casa_oeste_01": {
                "tipo": "Casa",
                "ubicacion": "Oeste",
                "precio": 1800000,
                "habitaciones": 3,
                "banos": 2,
                "area": 100,
                "caracteristicas": ["Patio", "2 pisos", "Barrio tranquilo"],
                "disponible": True
            }
        }
        
        # Diccionario de intenciones
        self.intenciones = {
            "saludo": {
                "patrones": ["hola", "buenos dias", "buenas tardes", "buenas noches", "hey", "saludos", "que tal", "holi"],
                "respuestas": [
                    "¡Hola! 👋 Bienvenido a Inmobiliaria Virtual. ¿En qué puedo ayudarte hoy?",
                    "¡Hola! 😊 ¿Buscas arrendar una propiedad? Estoy aquí para ayudarte.",
                    "¡Buen día! 🏠 ¿Te gustaría conocer nuestras propiedades disponibles?"
                ]
            },
            "despedida": {
                "patrones": ["adios", "chao", "hasta luego", "bye", "nos vemos", "gracias", "hasta pronto"],
                "respuestas": [
                    "¡Hasta pronto! 👋 Espero haberte ayudado. ¡Vuelve cuando quieras!",
                    "¡Que tengas un excelente día! 😊 Estaré aquí si necesitas más información.",
                    "¡Adiós! 🏠 Fue un placer ayudarte. ¡Nos vemos!"
                ]
            },
            "listar_propiedades": {
                "patrones": ["propiedades", "disponibles", "que tienen", "mostrar", "opciones", "catalogo", "inmuebles", "ver todo"],
                "respuestas": ["FUNCION:listar_propiedades"]
            },
            "buscar_precio": {
                "patrones": ["precio", "cuanto cuesta", "valor", "arriendo", "canon", "costos", "economico", "barato"],
                "respuestas": ["FUNCION:buscar_por_precio"]
            },
            "buscar_ubicacion": {
                "patrones": ["ubicacion", "zona", "donde", "sector", "barrio", "norte", "sur", "centro", "este", "oeste"],
                "respuestas": ["FUNCION:buscar_por_ubicacion"]
            },
            "buscar_habitaciones": {
                "patrones": ["habitaciones", "cuartos", "alcobas", "dormitorios", "habitacion"],
                "respuestas": ["FUNCION:buscar_por_habitaciones"]
            },
            "requisitos": {
                "patrones": ["requisitos", "documentos", "necesito", "papeles", "que piden", "requieren"],
                "respuestas": [
                    "📋 **Requisitos para Arrendar:**\n\n" +
                    "1️⃣ Cédula de ciudadanía\n" +
                    "2️⃣ Certificado laboral reciente\n" +
                    "3️⃣ Extractos bancarios (3 meses)\n" +
                    "4️⃣ Referencias personales (2)\n" +
                    "5️⃣ Codeudor con finca raíz\n\n" +
                    "💡 ¿Te interesa alguna propiedad en particular?"
                ]
            },
            "contacto": {
                "patrones": ["contacto", "telefono", "correo", "direccion", "oficina", "llamar", "email", "whatsapp"],
                "respuestas": [
                    "📞 **Contáctanos:**\n\n" +
                    "📱 WhatsApp: +57 300 123 4567\n" +
                    "📧 Email: info@inmobiliariavirtual.com\n" +
                    "🏢 Oficina: Cra 45 #26-80, Medellín\n" +
                    "⏰ Horario: Lun-Vie 8am-6pm, Sáb 9am-1pm\n\n" +
                    "¿En qué más puedo ayudarte?"
                ]
            },
            "agendar_cita": {
                "patrones": ["cita", "visita", "ver", "conocer", "agendar", "visitar", "programar"],
                "respuestas": [
                    "📅 ¡Perfecto! Para agendar una visita necesito:\n\n" +
                    "1. ¿Qué propiedad te interesa?\n" +
                    "2. ¿Qué día prefieres? (Lun-Sáb)\n" +
                    "3. ¿En qué horario? (8am-5pm)\n\n" +
                    "Ejemplo: 'Quiero visitar el apartamento del centro el martes a las 3pm'\n\n" +
                    "O llámanos al 📱 +57 300 123 4567"
                ]
            },
            "ayuda": {
                "patrones": ["ayuda", "help", "no entiendo", "opciones", "menu", "que haces"],
                "respuestas": [
                    "🤖 **Puedo ayudarte con:**\n\n" +
                    "🏠 Ver propiedades disponibles\n" +
                    "💰 Buscar por precio\n" +
                    "📍 Filtrar por ubicación\n" +
                    "🛏️ Buscar por habitaciones\n" +
                    "📋 Información de requisitos\n" +
                    "📅 Agendar visitas\n" +
                    "📞 Datos de contacto\n\n" +
                    "Escribe lo que necesites 😊"
                ]
            }
        }
    
    def detectar_intencion(self, mensaje):
        """Detecta la intención del mensaje"""
        mensaje_lower = mensaje.lower().strip()
        
        for intencion, datos in self.intenciones.items():
            for patron in datos["patrones"]:
                if patron in mensaje_lower:
                    return intencion
        
        return "desconocido"
    
    def listar_propiedades(self):
        """Lista todas las propiedades disponibles"""
        respuesta = "🏠 **Propiedades Disponibles:**\n\n"
        
        contador = 1
        for prop in self.propiedades.values():
            if prop["disponible"]:
                respuesta += f"**{contador}. {prop['tipo']} - {prop['ubicacion']}**\n"
                respuesta += f"   💰 ${prop['precio']:,}/mes\n"
                
                if "habitaciones" in prop:
                    respuesta += f"   🛏️ {prop['habitaciones']} hab · 🚿 {prop['banos']} baño(s)\n"
                
                respuesta += f"   📏 {prop['area']}m²\n"
                respuesta += f"   ✨ {', '.join(prop['caracteristicas'][:2])}\n\n"
                contador += 1
        
        respuesta += "💬 ¿Te interesa alguna? Pregúntame por 'precio', 'ubicación' o 'habitaciones'"
        return respuesta
    
    def buscar_por_precio(self):
        """Filtra por rangos de precio"""
        respuesta = "💰 **Propiedades por Precio:**\n\n"
        
        rangos = {
            "Económico (< $1M)": (0, 1000000),
            "Medio ($1M - $2M)": (1000000, 2000000),
            "Premium (> $2M)": (2000000, float('inf'))
        }
        
        for nombre_rango, (min_p, max_p) in rangos.items():
            props = [p for p in self.propiedades.values() 
                    if min_p <= p["precio"] < max_p and p["disponible"]]
            
            if props:
                respuesta += f"**{nombre_rango}:**\n"
                for prop in props:
                    respuesta += f"  • {prop['tipo']} en {prop['ubicacion']}: ${prop['precio']:,}\n"
                respuesta += "\n"
        
        respuesta += "¿Alguno te llama la atención? 😊"
        return respuesta
    
    def buscar_por_ubicacion(self):
        """Agrupa por ubicación"""
        respuesta = "📍 **Propiedades por Ubicación:**\n\n"
        
        ubicaciones = {}
        for prop in self.propiedades.values():
            if prop["disponible"]:
                loc = prop["ubicacion"]
                if loc not in ubicaciones:
                    ubicaciones[loc] = []
                ubicaciones[loc].append(prop)
        
        for loc, props in sorted(ubicaciones.items()):
            respuesta += f"**{loc}:**\n"
            for prop in props:
                respuesta += f"  • {prop['tipo']} - ${prop['precio']:,}/mes · {prop['area']}m²\n"
            respuesta += "\n"
        
        respuesta += "¿Cuál zona te interesa más?"
        return respuesta
    
    def buscar_por_habitaciones(self):
        """Filtra por habitaciones"""
        respuesta = "🛏️ **Propiedades por Habitaciones:**\n\n"
        
        for num_hab in [1, 2, 3]:
            props = [p for p in self.propiedades.values() 
                    if p.get("habitaciones") == num_hab and p["disponible"]]
            
            if props:
                respuesta += f"**{num_hab} Habitación{'es' if num_hab > 1 else ''}:**\n"
                for prop in props:
                    respuesta += f"  • {prop['ubicacion']}: ${prop['precio']:,}/mes\n"
                respuesta += "\n"
        
        respuesta += "¿Cuántas habitaciones necesitas?"
        return respuesta
    
    def procesar_mensaje(self, mensaje, user_id="default"):
        """Procesa el mensaje y genera respuesta"""
        
        if not mensaje or len(mensaje.strip()) == 0:
            return "Por favor escribe tu consulta 😊"
        
        intencion = self.detectar_intencion(mensaje)
        
        # Manejo especial de intención desconocida
        if intencion == "desconocido":
            mensaje_lower = mensaje.lower()
            if any(word in mensaje_lower for word in ["precio", "cuanto", "valor", "costo"]):
                intencion = "buscar_precio"
            elif any(word in mensaje_lower for word in ["donde", "zona", "ubicacion", "sector"]):
                intencion = "buscar_ubicacion"
            elif any(word in mensaje_lower for word in ["habitacion", "cuarto", "alcoba"]):
                intencion = "buscar_habitaciones"
        
        # Obtener respuesta
        if intencion in self.intenciones:
            respuestas = self.intenciones[intencion]["respuestas"]
            respuesta = respuestas[0]
            
            # Si es una función
            if respuesta.startswith("FUNCION:"):
                funcion_nombre = respuesta.replace("FUNCION:", "")
                metodo = getattr(self, funcion_nombre, None)
                if metodo:
                    return metodo()
            
            # Respuesta aleatoria
            return random.choice(respuestas)
        
        # Respuesta por defecto
        return (
            "🤔 No estoy seguro de entender. Intenta preguntar:\n\n"
            "• 'Ver propiedades disponibles'\n"
            "• 'Filtrar por precio'\n"
            "• 'Buscar en el centro'\n"
            "• 'Requisitos para arrendar'\n\n"
            "O escribe 'ayuda' para más opciones 😊"
        )
    
    def obtener_estadisticas(self):
        """Retorna estadísticas"""
        total = len(self.propiedades)
        disponibles = sum(1 for p in self.propiedades.values() if p["disponible"])
        
        return {
            "total_propiedades": total,
            "disponibles": disponibles,
            "tipos": list(set(p["tipo"] for p in self.propiedades.values()))
        }
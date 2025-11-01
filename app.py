from flask import Flask, render_template, request, jsonify
from chatbot_engine import ChatbotArrendamiento
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'chatbot-inmobiliaria-2024'

# Instancia global del chatbot
chatbot = ChatbotArrendamiento()

@app.route('/')
def index():
    """Página principal del chatbot"""
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    """Procesa mensajes del usuario"""
    try:
        data = request.get_json()
        mensaje = data.get('mensaje', '').strip()
        user_id = data.get('user_id', 'default')
        
        if not mensaje:
            return jsonify({
                'success': False,
                'error': 'Mensaje vacío'
            }), 400
        
        # Procesar con el chatbot
        respuesta = chatbot.procesar_mensaje(mensaje, user_id)
        
        return jsonify({
            'success': True,
            'respuesta': respuesta
        })
    
    except Exception as e:
        print(f"❌ Error en /chat: {str(e)}")
        return jsonify({
            'success': False,
            'error': 'Error procesando mensaje'
        }), 500

@app.route('/stats', methods=['GET'])
def stats():
    """Estadísticas del sistema"""
    try:
        estadisticas = chatbot.obtener_estadisticas()
        return jsonify({
            'success': True,
            'stats': estadisticas
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check para Render"""
    return jsonify({'status': 'online', 'service': 'chatbot-arrendamiento'}), 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f"🚀 Servidor iniciando en puerto {port}")
    print(f"🌐 Abrir: http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=True)
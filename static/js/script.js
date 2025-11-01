// Variables globales
const chatMessages = document.getElementById('chatMessages');
const messageInput = document.getElementById('messageInput');
const sendButton = document.getElementById('sendButton');
const menuButton = document.getElementById('menuButton');
let userId = 'user_' + Math.random().toString(36).substr(2, 9);

// Inicialización
document.addEventListener('DOMContentLoaded', () => {
    messageInput.focus();
    
    // Enter para enviar mensaje
    messageInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
    
    // Click en botón enviar
    sendButton.addEventListener('click', sendMessage);

    // Click en botón menú
    menuButton.addEventListener('click', showNavigationMenu);
});

// Enviar mensaje rápido
function sendQuickMessage(message) {
    messageInput.value = message;
    sendMessage();
}

// Mostrar menú de navegación
function showNavigationMenu() {
    // Remover menú existente si hay uno
    const existingMenu = document.querySelector('.navigation-menu');
    if (existingMenu) {
        existingMenu.remove();
        return;
    }

    // Crear menú de navegación
    const menuDiv = document.createElement('div');
    menuDiv.className = 'navigation-menu';
    menuDiv.innerHTML = `
        <div class="navigation-header">
            <h3>Opciones de Navegación</h3>
            <button class="close-menu" onclick="closeNavigationMenu()">✕</button>
        </div>
        <div class="navigation-options">
            <div class="nav-option" onclick="sendQuickMessage('Hola')">
                <span class="nav-icon">👋</span>
                <span class="nav-text">Saludar</span>
            </div>
            <div class="nav-option" onclick="sendQuickMessage('Ver propiedades disponibles')">
                <span class="nav-icon">🏠</span>
                <span class="nav-text">Ver Propiedades</span>
            </div>
            <div class="nav-option" onclick="sendQuickMessage('¿Cuáles son los requisitos?')">
                <span class="nav-icon">📋</span>
                <span class="nav-text">Requisitos</span>
            </div>
            <div class="nav-option" onclick="sendQuickMessage('Información de contacto')">
                <span class="nav-icon">📞</span>
                <span class="nav-text">Contacto</span>
            </div>
        </div>
    `;

    // Insertar menú después del header
    const chatHeader = document.querySelector('.chat-header');
    chatHeader.insertAdjacentElement('afterend', menuDiv);

    // Animación de entrada
    setTimeout(() => {
        menuDiv.classList.add('active');
    }, 10);
}

// Cerrar menú de navegación
function closeNavigationMenu() {
    const menu = document.querySelector('.navigation-menu');
    if (menu) {
        menu.classList.remove('active');
        setTimeout(() => {
            menu.remove();
        }, 300);
    }
}

// Agregar mensaje al chat
function addMessage(content, isUser = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user' : 'bot'}`;
    
    const now = new Date();
    const time = now.toLocaleTimeString('es-ES', { 
        hour: '2-digit', 
        minute: '2-digit' 
    });
    
    messageDiv.innerHTML = `
        <div class="message-avatar">${isUser ? '👤' : '🤖'}</div>
        <div class="message-content">
            ${content}
            <span class="message-time">${time}</span>
        </div>
    `;
    
    // Remover mensaje de bienvenida
    const welcome = chatMessages.querySelector('.welcome-message');
    if (welcome) {
        welcome.remove();
    }
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Mostrar indicador de escritura
function showTyping() {
    const typingDiv = document.createElement('div');
    typingDiv.className = 'message bot';
    typingDiv.id = 'typing';
    typingDiv.innerHTML = `
        <div class="message-avatar">🤖</div>
        <div class="typing-indicator active">
            <div class="typing-dots">
                <span></span>
                <span></span>
                <span></span>
            </div>
        </div>
    `;
    chatMessages.appendChild(typingDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Ocultar indicador de escritura
function hideTyping() {
    const typing = document.getElementById('typing');
    if (typing) {
        typing.remove();
    }
}

// Enviar mensaje
async function sendMessage() {
    const message = messageInput.value.trim();
    
    if (!message) return;
    
    // Deshabilitar controles
    messageInput.disabled = true;
    sendButton.disabled = true;
    
    // Mostrar mensaje del usuario
    addMessage(message, true);
    messageInput.value = '';
    
    // Mostrar indicador de escritura
    showTyping();
    
    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                mensaje: message,
                user_id: userId
            })
        });
        
        const data = await response.json();
        
        // Simular delay natural
        setTimeout(() => {
            hideTyping();
            
            if (data.success) {
                addMessage(data.respuesta);
            } else {
                addMessage('❌ Lo siento, hubo un error. Por favor intenta de nuevo.');
            }
        }, 800);
        
    } catch (error) {
        console.error('Error:', error);
        hideTyping();
        addMessage('⚠️ Error de conexión. Verifica tu internet e intenta nuevamente.');
    } finally {
        // Rehabilitar controles
        messageInput.disabled = false;
        sendButton.disabled = false;
        messageInput.focus();
    }
}

// Auto-focus cuando se carga la página
window.addEventListener('load', () => {
    messageInput.focus();
});
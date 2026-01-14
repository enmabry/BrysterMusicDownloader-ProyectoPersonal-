import sys
import os
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QHBoxLayout, 
                             QListWidget, QStackedWidget, QLabel, QVBoxLayout, 
                             QFrame, QLineEdit, QPushButton)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap, QPalette, QBrush, QFontDatabase

class BrysterPro(QMainWindow):
    def __init__(self):
        super().__init__()

        # --- 0. CARGAR FUENTE PERSONALIZADA ---
        font_path = "Fonts/SFPRODISPLAYREGULAR.OTF"
        if os.path.exists(font_path):
            QFontDatabase.addApplicationFont(font_path)
        
        # --- 1. FONDO (FIGMA) ---
        self.ruta_fondo = "ipod_bg.png"
        if not os.path.exists(self.ruta_fondo):
            print("Error: No se encuentra ipod_bg.png")
            sys.exit()

        pixmap_fondo = QPixmap(self.ruta_fondo)
        self.setFixedSize(pixmap_fondo.size())
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(pixmap_fondo))
        self.setPalette(palette)

        # --- 2. CONTENEDOR PANTALLA (Ajusta los números a tu diseño) ---
        self.pantalla = QFrame(self)
        self.pantalla.setGeometry(51, 47, 306, 226) # (X, Y, Ancho, Alto)
        self.pantalla.setStyleSheet("background-color: white; border: none;")
        
        layout_pantalla_principal = QVBoxLayout(self.pantalla)
        layout_pantalla_principal.setContentsMargins(0, 0, 0, 0)
        layout_pantalla_principal.setSpacing(0)

        # --- 3. BARRA SUPERIOR (ESTILO APPLE) ---
        self.barra_superior = QFrame()
        self.barra_superior.setFixedHeight(22)
        self.barra_superior.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #f0f0f0, stop:1 #c0c0c0);
            border-bottom: 1px solid #999;
        """)
        layout_barra = QHBoxLayout(self.barra_superior)
        layout_barra.setContentsMargins(8, 0, 8, 0)

        self.titulo_barra = QLabel("iPod") # Dinámico
        self.titulo_barra.setStyleSheet("font-weight: bold; font-family: 'SF Pro Display'; font-size: 11px; border: none;")
        label_bateria = QLabel("🔋")
        label_bateria.setStyleSheet("border: none; font-size: 14px;")

        layout_barra.addWidget(self.titulo_barra)
        layout_barra.addStretch()
        layout_barra.addWidget(label_bateria)
        layout_pantalla_principal.addWidget(self.barra_superior)

        # --- 4. CUERPO DIVIDIDO (MENÚ + VISTAS) ---
        self.contenedor_dividido = QWidget()
        layout_div = QHBoxLayout(self.contenedor_dividido)
        layout_div.setContentsMargins(0, 0, 0, 0)
        layout_div.setSpacing(0)

        # A. MENÚ IZQUIERDA
        self.menu_lateral = QListWidget()
        self.menu_lateral.addItems(["Descargar  ›", "Reproductor  ›", "Ajustes  ›"])
        self.menu_lateral.setFixedWidth(306)
        self.menu_lateral.setStyleSheet("""
            QListWidget { border: none; font-family: 'SF Pro Display'; font-size: 14px; background: white; outline: none; }
            QListWidget::item { padding: 1px; border-bottom: 1px solid #eee; color: black; }
            QListWidget::item:selected { 
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #4fa5ff, stop:1 #0056b3); 
                color: white; 
            }
        """)

        # B. MAZO DE PANTALLAS (DERECHA)
        self.vistas = QStackedWidget()
        self.vistas.setStyleSheet("background: white; border-left: 1px solid #ccc;")
        
        # Agregamos las vistas "previas"
        self.previa_descarga = self.crear_previa("📥\nDESCARGAR")
        self.previa_player = self.crear_previa("🎵\nREPRODUCTOR")
        self.previa_ajustes = self.crear_previa("⚙️\nAJUSTES")

        self.vistas.addWidget(self.previa_descarga)
        self.vistas.addWidget(self.previa_player)
        self.vistas.addWidget(self.previa_ajustes)

        layout_div.addWidget(self.menu_lateral, 1)
        # layout_div.addWidget(self.vistas, 2)
        layout_pantalla_principal.addWidget(self.contenedor_dividido)

        # --- 5. CONEXIONES (EVENTOS) ---
        # Cambiar título y previa al mover la barra azul
        self.menu_lateral.currentRowChanged.connect(self.actualizar_interfaz)
        
        # Entrar en la función al hacer doble clic
        self.menu_lateral.itemDoubleClicked.connect(self.abrir_opcion)

    # --- FUNCIONES DE APOYO ---

    def crear_previa(self, texto):
        label = QLabel(texto)
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet("font-family: 'SF Pro Display'; font-size: 14px; font-weight: bold; color: #555; border: none;")
        return label

    def actualizar_interfaz(self, indice):
        # Actualiza el título de la barra superior
        nombres = ["Descargar Música", "Reproductor", "Ajustes"]
        self.titulo_barra.setText(nombres[indice])
        # Cambia la vista de la derecha
        self.vistas.setCurrentIndex(indice)

    def abrir_opcion(self, item):
        # Aquí programaremos qué pasa cuando "entramos" de verdad
        print(f"Has entrado en: {item.text()}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BrysterPro()
    window.show()
    sys.exit(app.exec())
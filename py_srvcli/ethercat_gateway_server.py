import rclpy
from rclpy.node import Node
# WICHTIG: Ersetzen Sie AddTwoInts durch Ihre neue Service-Schnittstelle (z.B. SendCommand)
from example_interfaces.srv import AddTwoInts 
import time

# =========================================================================
# TEIL 1: HARDWARE-ABSTRAKTION & TESTFUNKTION (Für Kollegen)
# =========================================================================

class MockEtherCATDriver:
    """
    [VORLAGE / TESTKLASSE] Simuliert die Kommunikation mit einem Microcontroller.
    
    Kollegen können diese Klasse durch den ECHTEN EtherCAT/SoEM-Treiber
    ersetzen, ohne die ROS 2 Logik anfassen zu müssen.
    """
    def __init__(self, node_logger):
        self.logger = node_logger
        self.is_connected = False
        self.connect()

    def connect(self):
        """Simuliert den Verbindungsaufbau."""
        self.logger.info("EtherCAT-Treiber: Simuliere Verbindungsaufbau...")
        # Hier würde die tatsächliche Initialisierung stattfinden
        time.sleep(0.5) 
        self.is_connected = True
        self.logger.info("EtherCAT-Treiber: Verbindung erfolgreich simuliert.")

    def send_hardware_command(self, a, b):
        """
        [KERNFUNKTION] Simuliert das Senden eines Befehls und dessen Verarbeitung
        im Microcontroller über EtherCAT.
        
        @param a, b: Die Input-Parameter (werden später zu 'command_type', 'slave_id', etc.
        """
        if not self.is_connected:
            self.logger.error("EtherCAT-Treiber nicht verbunden.")
            return False, "Driver not connected"

        # DIES IST DIE INTEGRIERTE TESTFUNKTION:
        # Hier wird die Rechnung der Kollegen eingefügt, die die
        # Kommunikation simuliert oder tatsächlich ausführt.

        simulated_sum = a + b 
        
        # Simuliere eine Verzögerung, wie bei echter Netzwerk-Kommunikation
        time.sleep(0.01) 
        
        self.logger.info(f"Treiber-Log: Sende ({a} + {b}), erhalte Antwort {simulated_sum}")
        
        # Im Erfolgsfall (success=True, response_data=Ergebnis, message="")
        return True, simulated_sum, "Command successful" 


# =========================================================================
# TEIL 2: ROS 2 GATEWAY NODE (Sollte konstant bleiben)
# =========================================================================

class EtherCATGatewayNode(Node):

    def __init__(self):
        super().__init__('ethercat_gateway_service')
        
        # 1. Treiber initialisieren (Mock-Funktion für Tests)
        # HIER ERSETZEN KOLLEGEN DEN Mock-Treiber DURCH DEN ECHTEN TREIBER
        self.hardware_driver = MockEtherCATDriver(self.get_logger())

        # 2. ROS 2 Service erstellen
        self.srv = self.create_service(
            AddTwoInts,                 # Service-Typ (ANPASSEN!)
            'microcontroller_command',  # Service-Name
            self.gateway_callback       # Callback-Funktion
        )
        self.get_logger().info("EtherCAT Gateway Service gestartet und bereit.")

    def gateway_callback(self, request, response):
        """Verarbeitet die eingehende ROS 2 Service-Anfrage."""
        
        self.get_logger().info(
            f'Anfrage empfangen: Daten A={request.a}, Daten B={request.b}')

        # 1. Anfrage an die Hardware-Logik (Treiber) weiterleiten
        success, result_data, msg = self.hardware_driver.send_hardware_command(
            request.a, request.b
        )

        # 2. Antwort formatieren (Wir verwenden die 'sum'-Feld als Platzhalter)
        if success:
            response.sum = result_data
            # In der realen Service-Datei hätten Sie hier 'response.success = True'
        else:
            self.get_logger().error(f"Hardware-Fehler: {msg}")
            # response.sum = -1 (oder ein Fehlercode)

        # 3. Antwort an den ROS 2 Client zurückgeben
        return response

def main(args=None):
    rclpy.init(args=args)
    node = EtherCATGatewayNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

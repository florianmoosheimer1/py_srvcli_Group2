import sys
# WICHTIG: Ersetzen Sie AddTwoInts durch Ihre neue Service-Schnittstelle (z.B. SendCommand)
from example_interfaces.srv import AddTwoInts 
import rclpy
from rclpy.node import Node
from rclpy import spin_until_future_complete

class EtherCATGatewayClient(Node):

    def __init__(self):
        super().__init__('ethercat_gateway_client')
        
        # Der Client muss den GLEICHEN Typ und Namen wie der Server verwenden
        self.cli = self.create_client(AddTwoInts, 'microcontroller_command')
        
        # Warten, bis der Service verfügbar ist
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Service nicht verfügbar, warte erneut...')
            
        self.req = AddTwoInts.Request()

    def send_request(self, a, b):
        """Erstellt die Anfrage mit den übergebenen Argumenten."""
        # In der echten Anwendung würden Sie hier 'self.req.slave_id' und 'self.req.data_value' setzen
        self.req.a = a
        self.req.b = b
        
        # Sende die Anfrage asynchron
        self.get_logger().info(f'Sende Anfrage an Gateway: {a} + {b} (simuliert)')
        return self.cli.call_async(self.req)

def main(args=None):
    if len(sys.argv) != 3:
        print('Usage: ros2 run py_srvcli ethercat_client <arg1> <arg2>')
        return

    rclpy.init(args=args)
    client_node = EtherCATGatewayClient()
    
    # Argumente aus der Kommandozeile parsen
    val_a = int(sys.argv[1])
    val_b = int(sys.argv[2])
    
    # Anfrage senden und auf die Antwort warten
    future = client_node.send_request(val_a, val_b)
    spin_until_future_complete(client_node, future)
    
    # Ergebnis verarbeiten
    response = future.result()
    
    if response is not None:
        # Hier wird 'sum' als Platzhalter für Ihre Rückgabedaten verwendet
        client_node.get_logger().info(
            '✅ Gateway-Ergebnis (simuliert): %d + %d = %d' %
            (val_a, val_b, response.sum))
    else:
        client_node.get_logger().error('❌ Service-Aufruf fehlgeschlagen.')

    client_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

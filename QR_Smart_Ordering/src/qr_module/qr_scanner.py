import cv2
try:
    import pyzbar.pyzbar as pyzbar
    PYZBAR_AVAILABLE = True
except (ImportError, OSError):
    PYZBAR_AVAILABLE = False
    pyzbar = None

from threading import Thread

class QRCodeScanner:
    """Scan and decode QR codes from webcam"""
    
    def __init__(self, camera_index=0):
        self.camera_index = camera_index
        self.is_running = False
        self.captured_data = None
        self.callback = None
    
    def start_scanning(self, callback=None):
        """
        Start scanning QR codes from webcam
        
        Args:
            callback: Function to call when QR code is detected
        """
        if not PYZBAR_AVAILABLE:
            print("⚠️  pyzbar not available on this system")
            return
        
        self.callback = callback
        self.is_running = True
        scanning_thread = Thread(target=self._scan_loop, daemon=True)
        scanning_thread.start()
    
    def _scan_loop(self):
        """Internal scanning loop"""
        cap = cv2.VideoCapture(self.camera_index)
        
        print("📷 QR Code Scanner Started. Press 'q' to quit")
        
        while self.is_running:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Decode QR codes
            if PYZBAR_AVAILABLE and pyzbar:
                decoded_objects = pyzbar.decode(frame)
                
                # Process decoded QR codes
                for obj in decoded_objects:
                    qr_data = obj.data.decode('utf-8')
                    self.captured_data = qr_data
                    
                    print(f"\n✓ QR Code Detected: {qr_data}")
                    
                    if self.callback:
                        self.callback(qr_data)
                    
                    # Draw bounding box around QR code
                    points = obj.polygon
                    if len(points) > 0:
                        pts = [[point.x, point.y] for point in points]
                        pts = [[pts[i][0], pts[i][1]] for i in range(len(pts))]
                        cv2.polylines(frame, [[[pt[0], pt[1]] for pt in pts]], True, (0, 255, 0), 2)
            
            # Display frame
            cv2.imshow('QR Code Scanner', frame)
            
            # Break on 'q' press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        
        cap.release()
        cv2.destroyAllWindows()
        self.is_running = False
    
    def stop_scanning(self):
        """Stop scanning"""
        self.is_running = False
        print("📷 Scanner stopped")
    
    def get_last_scanned_data(self):
        """Get the last scanned QR code data"""
        return self.captured_data
    
    def parse_qr_data(self, qr_string):
        """
        Parse QR code data into dictionary
        
        Args:
            qr_string: Raw QR code data
        
        Returns:
            Dictionary with parsed data
        """
        try:
            data = {}
            parts = qr_string.split('|')
            for part in parts:
                if ':' in part:
                    key, value = part.split(':', 1)
                    data[key.strip()] = value.strip()
            return data
        except Exception as e:
            print(f"✗ Error parsing QR data: {e}")
            return None


"""
Part 5: Real-Time IDS Server
Server that receives network traffic data and returns intrusion detection predictions
"""

import socket
import pickle
import numpy as np
import pandas as pd
from datetime import datetime

print("=" * 70)
print("PART 5: REAL-TIME IDS SERVER")
print("=" * 70)

# Load trained model and preprocessing objects
print("\n📂 Loading trained model and preprocessors...")

try:
    model = pickle.load(open('rf_model.pkl', 'rb'))
    print("✓ Loaded Random Forest model")
except:
    print("❌ Model not found! Run 'python3 part2_ml_models.py' first")
    exit(1)

try:
    scaler = pickle.load(open('scaler.pkl', 'rb'))
    print("✓ Loaded feature scaler")
except:
    print("❌ Scaler not found! Run 'python3 part2_ml_models.py' first")
    exit(1)

try:
    label_encoder = pickle.load(open('label_encoder.pkl', 'rb'))
    print("✓ Loaded label encoder")
    print(f"  Classes: {list(label_encoder.classes_)}")
except:
    print("❌ Label encoder not found! Run 'python3 part2_ml_models.py' first")
    exit(1)

# Server configuration
HOST = 'localhost'
PORT = 5000

print("\n" + "=" * 70)
print("🌐 STARTING IDS SERVER")
print("=" * 70)
print(f"\nServer Configuration:")
print(f"  Host: {HOST}")
print(f"  Port: {PORT}")
print(f"  Model: Random Forest")
print(f"  Status: Ready to receive connections")

# Create socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    print(f"\n✓ Server listening on {HOST}:{PORT}")
    print("\n" + "=" * 70)
    print("⏳ WAITING FOR CONNECTIONS...")
    print("=" * 70)
    print("\n[Press Ctrl+C to stop the server]\n")
    
    connection_count = 0
    
    while True:
        # Accept connection
        client_socket, address = server_socket.accept()
        connection_count += 1
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"\n[{timestamp}] Connection #{connection_count} from {address[0]}:{address[1]}")
        
        try:
            # Receive data
            data = client_socket.recv(8192).decode()
            
            if not data:
                print("  ⚠️  No data received")
                client_socket.close()
                continue
            
            # Parse features
            features = eval(data)  # Convert string to list
            features_array = np.array(features).reshape(1, -1)
            
            print(f"  📊 Received {len(features)} features")
            
            # Preprocess
            features_scaled = scaler.transform(features_array)
            
            # Predict
            prediction_encoded = model.predict(features_scaled)[0]
            prediction_label = label_encoder.inverse_transform([prediction_encoded])[0]
            
            # Get confidence
            probabilities = model.predict_proba(features_scaled)[0]
            confidence = probabilities.max()
            
            # Prepare result
            result = {
                'prediction': prediction_label,
                'confidence': float(confidence),
                'timestamp': timestamp,
                'probabilities': {
                    label: float(prob) 
                    for label, prob in zip(label_encoder.classes_, probabilities)
                }
            }
            
            # Send result
            client_socket.send(str(result).encode())
            
            # Log result
            status_icon = "🔴" if prediction_label != 'normal' else "🟢"
            print(f"  {status_icon} Prediction: {prediction_label.upper()}")
            print(f"  📈 Confidence: {confidence*100:.2f}%")
            
            if prediction_label != 'normal':
                print(f"  ⚠️  ALERT: {prediction_label.upper()} attack detected!")
            
        except Exception as e:
            print(f"  ❌ Error processing request: {e}")
            error_msg = {'error': str(e)}
            client_socket.send(str(error_msg).encode())
        
        finally:
            client_socket.close()
            print(f"  ✓ Connection closed")

except KeyboardInterrupt:
    print("\n\n" + "=" * 70)
    print("🛑 SERVER SHUTDOWN")
    print("=" * 70)
    print(f"\nTotal connections handled: {connection_count}")
    print("Server stopped gracefully.")
    
except Exception as e:
    print(f"\n❌ Server error: {e}")

finally:
    server_socket.close()
    print("\n✓ Socket closed")
    print("=" * 70)

"""
Part 5: Real-Time IDS Client
Client that sends network traffic samples to the IDS server for prediction
"""

import socket
import pandas as pd
import time
from datetime import datetime
import random

print("=" * 70)
print("PART 5: REAL-TIME IDS CLIENT")
print("=" * 70)

# Load test data
print("\n📂 Loading test data...")
try:
    test_data = pd.read_csv('ids_testing_data.csv')
    print(f"✓ Loaded {len(test_data)} test samples")
except:
    print("❌ Test data not found!")
    exit(1)

# Server configuration
HOST = 'localhost'
PORT = 5000

print("\n" + "=" * 70)
print("🌐 CONNECTING TO IDS SERVER")
print("=" * 70)
print(f"\nServer: {HOST}:{PORT}")

def send_sample(sample_features, sample_label, sample_num):
    """Send a sample to the server and receive prediction"""
    try:
        # Create socket
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client_socket.connect((HOST, PORT))
        
        # Send features
        client_socket.send(str(sample_features.tolist()).encode())
        
        # Receive prediction
        result = client_socket.recv(4096).decode()
        result_dict = eval(result)
        
        # Close connection
        client_socket.close()
        
        return result_dict
    
    except ConnectionRefusedError:
        print("\n❌ Cannot connect to server!")
        print("   Make sure the server is running:")
        print("   python3 part5_server.py")
        return None
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return None

# Demonstration mode
print("\n" + "=" * 70)
print("🎯 REAL-TIME INTRUSION DETECTION DEMONSTRATION")
print("=" * 70)
print("\nSending 20 random test samples to the server...\n")

# Select diverse samples (mix of normal and attacks)
normal_samples = test_data[test_data['label'] == 'normal'].sample(10, random_state=42)
attack_samples = test_data[test_data['label'] != 'normal'].sample(10, random_state=42)
demo_samples = pd.concat([normal_samples, attack_samples]).sample(frac=1, random_state=42)

correct_predictions = 0
total_predictions = 0

print("=" * 70)
print(f"{'#':<4} {'Actual':<10} {'Predicted':<10} {'Confidence':<12} {'Status':<10}")
print("=" * 70)

for idx, (_, row) in enumerate(demo_samples.iterrows(), 1):
    # Extract features and label
    features = row.drop('label').values
    actual_label = row['label']
    
    # Send to server
    result = send_sample(features, actual_label, idx)
    
    if result is None:
        break
    
    if 'error' in result:
        print(f"{idx:<4} Error: {result['error']}")
        continue
    
    # Parse result
    predicted_label = result['prediction']
    confidence = result['confidence']
    
    # Check if correct
    is_correct = (predicted_label == actual_label)
    if is_correct:
        correct_predictions += 1
        status = "✓ Correct"
    else:
        status = "✗ Wrong"
    
    total_predictions += 1
    
    # Display result
    confidence_str = f"{confidence*100:.1f}%"
    print(f"{idx:<4} {actual_label:<10} {predicted_label:<10} {confidence_str:<12} {status:<10}")
    
    # Small delay for readability
    time.sleep(0.2)

print("=" * 70)

# Summary
if total_predictions > 0:
    accuracy = (correct_predictions / total_predictions) * 100
    print(f"\n📊 DEMONSTRATION SUMMARY")
    print("=" * 70)
    print(f"  Total samples sent:     {total_predictions}")
    print(f"  Correct predictions:    {correct_predictions}")
    print(f"  Incorrect predictions:  {total_predictions - correct_predictions}")
    print(f"  Accuracy:               {accuracy:.2f}%")
    print("=" * 70)

# Interactive mode option
print("\n" + "=" * 70)
print("🔄 INTERACTIVE MODE")
print("=" * 70)
print("\nWould you like to test specific samples? (y/n): ", end='')

try:
    choice = input().strip().lower()
    
    if choice == 'y':
        print("\nEnter sample indices to test (comma-separated, e.g., 1,5,10)")
        print(f"Available range: 0 to {len(test_data)-1}")
        print("Or press Enter to exit: ", end='')
        
        indices_input = input().strip()
        
        if indices_input:
            indices = [int(i.strip()) for i in indices_input.split(',')]
            
            print("\n" + "=" * 70)
            print("CUSTOM SAMPLE TESTING")
            print("=" * 70)
            
            for idx in indices:
                if 0 <= idx < len(test_data):
                    row = test_data.iloc[idx]
                    features = row.drop('label').values
                    actual_label = row['label']
                    
                    print(f"\nSample #{idx}:")
                    print(f"  Actual label: {actual_label}")
                    
                    result = send_sample(features, actual_label, idx)
                    
                    if result and 'prediction' in result:
                        print(f"  Predicted:    {result['prediction']}")
                        print(f"  Confidence:   {result['confidence']*100:.2f}%")
                        print(f"  Status:       {'✓ Correct' if result['prediction'] == actual_label else '✗ Wrong'}")
                        
                        # Show top 3 probabilities
                        probs = result['probabilities']
                        sorted_probs = sorted(probs.items(), key=lambda x: x[1], reverse=True)[:3]
                        print(f"  Top 3 predictions:")
                        for label, prob in sorted_probs:
                            print(f"    - {label}: {prob*100:.2f}%")
                else:
                    print(f"\n⚠️  Invalid index: {idx}")
            
            print("\n" + "=" * 70)

except KeyboardInterrupt:
    print("\n\nExiting...")

print("\n" + "=" * 70)
print("✅ CLIENT SESSION COMPLETE")
print("=" * 70)
print("\nReal-time IDS demonstration finished successfully!")
print("The server is still running. Press Ctrl+C in the server terminal to stop it.")
print("=" * 70)

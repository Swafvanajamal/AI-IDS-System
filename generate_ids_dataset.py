"""
Dataset Generator for AI-Based Intrusion Detection System (IDS)
This script generates training and testing datasets for network intrusion detection
based on the NSL-KDD dataset structure with 41 features.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split

# Set random seed for reproducibility
np.random.seed(42)

# Define the 41 feature names (based on NSL-KDD/KDD Cup 99 dataset)
feature_names = [
    'duration', 'protocol_type', 'service', 'flag', 'src_bytes', 'dst_bytes',
    'land', 'wrong_fragment', 'urgent', 'hot', 'num_failed_logins', 'logged_in',
    'num_compromised', 'root_shell', 'su_attempted', 'num_root', 'num_file_creations',
    'num_shells', 'num_access_files', 'num_outbound_cmds', 'is_host_login',
    'is_guest_login', 'count', 'srv_count', 'serror_rate', 'srv_serror_rate',
    'rerror_rate', 'srv_rerror_rate', 'same_srv_rate', 'diff_srv_rate',
    'srv_diff_host_rate', 'dst_host_count', 'dst_host_srv_count',
    'dst_host_same_srv_rate', 'dst_host_diff_srv_rate', 'dst_host_same_src_port_rate',
    'dst_host_srv_diff_host_rate', 'dst_host_serror_rate', 'dst_host_srv_serror_rate',
    'dst_host_rerror_rate', 'dst_host_srv_rerror_rate', 'label'
]

# Attack types
attack_types = ['normal', 'dos', 'probe', 'r2l', 'u2r']

def generate_normal_traffic(n_samples):
    """Generate normal network traffic patterns"""
    data = {
        'duration': np.random.exponential(scale=50, size=n_samples).astype(int),
        'protocol_type': np.random.choice(['tcp', 'udp', 'icmp'], size=n_samples, p=[0.7, 0.2, 0.1]),
        'service': np.random.choice(['http', 'smtp', 'ftp', 'ssh', 'telnet', 'dns', 'https'], 
                                   size=n_samples, p=[0.4, 0.15, 0.1, 0.15, 0.05, 0.1, 0.05]),
        'flag': np.random.choice(['SF', 'S0', 'REJ', 'RSTR', 'SH'], size=n_samples, p=[0.7, 0.1, 0.1, 0.05, 0.05]),
        'src_bytes': np.random.lognormal(mean=7, sigma=2, size=n_samples).astype(int),
        'dst_bytes': np.random.lognormal(mean=7, sigma=2, size=n_samples).astype(int),
        'land': np.zeros(n_samples, dtype=int),
        'wrong_fragment': np.random.poisson(lam=0.01, size=n_samples),
        'urgent': np.zeros(n_samples, dtype=int),
        'hot': np.random.poisson(lam=0.5, size=n_samples),
        'num_failed_logins': np.zeros(n_samples, dtype=int),
        'logged_in': np.ones(n_samples, dtype=int),
        'num_compromised': np.zeros(n_samples, dtype=int),
        'root_shell': np.zeros(n_samples, dtype=int),
        'su_attempted': np.zeros(n_samples, dtype=int),
        'num_root': np.random.poisson(lam=0.3, size=n_samples),
        'num_file_creations': np.random.poisson(lam=1, size=n_samples),
        'num_shells': np.zeros(n_samples, dtype=int),
        'num_access_files': np.random.poisson(lam=0.5, size=n_samples),
        'num_outbound_cmds': np.zeros(n_samples, dtype=int),
        'is_host_login': np.zeros(n_samples, dtype=int),
        'is_guest_login': np.random.choice([0, 1], size=n_samples, p=[0.95, 0.05]),
        'count': np.random.randint(1, 500, size=n_samples),
        'srv_count': np.random.randint(1, 500, size=n_samples),
        'serror_rate': np.random.uniform(0, 0.1, size=n_samples),
        'srv_serror_rate': np.random.uniform(0, 0.1, size=n_samples),
        'rerror_rate': np.random.uniform(0, 0.1, size=n_samples),
        'srv_rerror_rate': np.random.uniform(0, 0.1, size=n_samples),
        'same_srv_rate': np.random.uniform(0.7, 1.0, size=n_samples),
        'diff_srv_rate': np.random.uniform(0, 0.3, size=n_samples),
        'srv_diff_host_rate': np.random.uniform(0, 0.3, size=n_samples),
        'dst_host_count': np.random.randint(1, 255, size=n_samples),
        'dst_host_srv_count': np.random.randint(1, 255, size=n_samples),
        'dst_host_same_srv_rate': np.random.uniform(0.7, 1.0, size=n_samples),
        'dst_host_diff_srv_rate': np.random.uniform(0, 0.3, size=n_samples),
        'dst_host_same_src_port_rate': np.random.uniform(0.5, 1.0, size=n_samples),
        'dst_host_srv_diff_host_rate': np.random.uniform(0, 0.3, size=n_samples),
        'dst_host_serror_rate': np.random.uniform(0, 0.1, size=n_samples),
        'dst_host_srv_serror_rate': np.random.uniform(0, 0.1, size=n_samples),
        'dst_host_rerror_rate': np.random.uniform(0, 0.1, size=n_samples),
        'dst_host_srv_rerror_rate': np.random.uniform(0, 0.1, size=n_samples),
        'label': ['normal'] * n_samples
    }
    return pd.DataFrame(data)

def generate_dos_attack(n_samples):
    """Generate Denial of Service (DoS) attack patterns"""
    data = {
        'duration': np.random.exponential(scale=5, size=n_samples).astype(int),
        'protocol_type': np.random.choice(['tcp', 'udp', 'icmp'], size=n_samples, p=[0.5, 0.3, 0.2]),
        'service': np.random.choice(['http', 'smtp', 'ftp', 'ecr_i', 'private'], 
                                   size=n_samples, p=[0.5, 0.2, 0.1, 0.1, 0.1]),
        'flag': np.random.choice(['S0', 'REJ', 'RSTR', 'SF'], size=n_samples, p=[0.5, 0.3, 0.15, 0.05]),
        'src_bytes': np.random.randint(0, 100, size=n_samples),
        'dst_bytes': np.random.randint(0, 100, size=n_samples),
        'land': np.random.choice([0, 1], size=n_samples, p=[0.9, 0.1]),
        'wrong_fragment': np.random.poisson(lam=0.5, size=n_samples),
        'urgent': np.random.poisson(lam=0.1, size=n_samples),
        'hot': np.zeros(n_samples, dtype=int),
        'num_failed_logins': np.zeros(n_samples, dtype=int),
        'logged_in': np.zeros(n_samples, dtype=int),
        'num_compromised': np.zeros(n_samples, dtype=int),
        'root_shell': np.zeros(n_samples, dtype=int),
        'su_attempted': np.zeros(n_samples, dtype=int),
        'num_root': np.zeros(n_samples, dtype=int),
        'num_file_creations': np.zeros(n_samples, dtype=int),
        'num_shells': np.zeros(n_samples, dtype=int),
        'num_access_files': np.zeros(n_samples, dtype=int),
        'num_outbound_cmds': np.zeros(n_samples, dtype=int),
        'is_host_login': np.zeros(n_samples, dtype=int),
        'is_guest_login': np.zeros(n_samples, dtype=int),
        'count': np.random.randint(100, 511, size=n_samples),
        'srv_count': np.random.randint(100, 511, size=n_samples),
        'serror_rate': np.random.uniform(0.5, 1.0, size=n_samples),
        'srv_serror_rate': np.random.uniform(0.5, 1.0, size=n_samples),
        'rerror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'srv_rerror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'same_srv_rate': np.random.uniform(0.8, 1.0, size=n_samples),
        'diff_srv_rate': np.random.uniform(0, 0.2, size=n_samples),
        'srv_diff_host_rate': np.random.uniform(0, 0.1, size=n_samples),
        'dst_host_count': np.random.randint(200, 255, size=n_samples),
        'dst_host_srv_count': np.random.randint(200, 255, size=n_samples),
        'dst_host_same_srv_rate': np.random.uniform(0.8, 1.0, size=n_samples),
        'dst_host_diff_srv_rate': np.random.uniform(0, 0.2, size=n_samples),
        'dst_host_same_src_port_rate': np.random.uniform(0, 0.3, size=n_samples),
        'dst_host_srv_diff_host_rate': np.random.uniform(0, 0.1, size=n_samples),
        'dst_host_serror_rate': np.random.uniform(0.5, 1.0, size=n_samples),
        'dst_host_srv_serror_rate': np.random.uniform(0.5, 1.0, size=n_samples),
        'dst_host_rerror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'dst_host_srv_rerror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'label': ['dos'] * n_samples
    }
    return pd.DataFrame(data)

def generate_probe_attack(n_samples):
    """Generate Probe/Scan attack patterns"""
    data = {
        'duration': np.random.randint(0, 10, size=n_samples),
        'protocol_type': np.random.choice(['tcp', 'udp', 'icmp'], size=n_samples, p=[0.6, 0.2, 0.2]),
        'service': np.random.choice(['http', 'smtp', 'ftp', 'ssh', 'telnet', 'private'], 
                                   size=n_samples, p=[0.3, 0.2, 0.15, 0.15, 0.1, 0.1]),
        'flag': np.random.choice(['S0', 'REJ', 'RSTR', 'SF'], size=n_samples, p=[0.4, 0.3, 0.2, 0.1]),
        'src_bytes': np.random.randint(0, 500, size=n_samples),
        'dst_bytes': np.random.randint(0, 500, size=n_samples),
        'land': np.zeros(n_samples, dtype=int),
        'wrong_fragment': np.random.poisson(lam=0.2, size=n_samples),
        'urgent': np.zeros(n_samples, dtype=int),
        'hot': np.random.poisson(lam=0.3, size=n_samples),
        'num_failed_logins': np.random.poisson(lam=0.5, size=n_samples),
        'logged_in': np.random.choice([0, 1], size=n_samples, p=[0.8, 0.2]),
        'num_compromised': np.zeros(n_samples, dtype=int),
        'root_shell': np.zeros(n_samples, dtype=int),
        'su_attempted': np.zeros(n_samples, dtype=int),
        'num_root': np.zeros(n_samples, dtype=int),
        'num_file_creations': np.zeros(n_samples, dtype=int),
        'num_shells': np.zeros(n_samples, dtype=int),
        'num_access_files': np.random.poisson(lam=0.3, size=n_samples),
        'num_outbound_cmds': np.zeros(n_samples, dtype=int),
        'is_host_login': np.zeros(n_samples, dtype=int),
        'is_guest_login': np.random.choice([0, 1], size=n_samples, p=[0.9, 0.1]),
        'count': np.random.randint(50, 300, size=n_samples),
        'srv_count': np.random.randint(10, 100, size=n_samples),
        'serror_rate': np.random.uniform(0.3, 0.8, size=n_samples),
        'srv_serror_rate': np.random.uniform(0.3, 0.8, size=n_samples),
        'rerror_rate': np.random.uniform(0.2, 0.7, size=n_samples),
        'srv_rerror_rate': np.random.uniform(0.2, 0.7, size=n_samples),
        'same_srv_rate': np.random.uniform(0.1, 0.5, size=n_samples),
        'diff_srv_rate': np.random.uniform(0.5, 1.0, size=n_samples),
        'srv_diff_host_rate': np.random.uniform(0.5, 1.0, size=n_samples),
        'dst_host_count': np.random.randint(100, 255, size=n_samples),
        'dst_host_srv_count': np.random.randint(50, 200, size=n_samples),
        'dst_host_same_srv_rate': np.random.uniform(0.1, 0.5, size=n_samples),
        'dst_host_diff_srv_rate': np.random.uniform(0.5, 1.0, size=n_samples),
        'dst_host_same_src_port_rate': np.random.uniform(0, 0.3, size=n_samples),
        'dst_host_srv_diff_host_rate': np.random.uniform(0.5, 1.0, size=n_samples),
        'dst_host_serror_rate': np.random.uniform(0.3, 0.8, size=n_samples),
        'dst_host_srv_serror_rate': np.random.uniform(0.3, 0.8, size=n_samples),
        'dst_host_rerror_rate': np.random.uniform(0.2, 0.7, size=n_samples),
        'dst_host_srv_rerror_rate': np.random.uniform(0.2, 0.7, size=n_samples),
        'label': ['probe'] * n_samples
    }
    return pd.DataFrame(data)

def generate_r2l_attack(n_samples):
    """Generate Remote to Local (R2L) attack patterns"""
    data = {
        'duration': np.random.exponential(scale=100, size=n_samples).astype(int),
        'protocol_type': np.random.choice(['tcp', 'udp'], size=n_samples, p=[0.8, 0.2]),
        'service': np.random.choice(['ftp', 'telnet', 'ssh', 'http', 'smtp'], 
                                   size=n_samples, p=[0.3, 0.25, 0.2, 0.15, 0.1]),
        'flag': np.random.choice(['SF', 'S0', 'REJ', 'RSTR'], size=n_samples, p=[0.5, 0.2, 0.2, 0.1]),
        'src_bytes': np.random.lognormal(mean=6, sigma=2, size=n_samples).astype(int),
        'dst_bytes': np.random.lognormal(mean=5, sigma=2, size=n_samples).astype(int),
        'land': np.zeros(n_samples, dtype=int),
        'wrong_fragment': np.random.poisson(lam=0.1, size=n_samples),
        'urgent': np.zeros(n_samples, dtype=int),
        'hot': np.random.poisson(lam=2, size=n_samples),
        'num_failed_logins': np.random.poisson(lam=3, size=n_samples),
        'logged_in': np.random.choice([0, 1], size=n_samples, p=[0.6, 0.4]),
        'num_compromised': np.random.poisson(lam=1, size=n_samples),
        'root_shell': np.random.choice([0, 1], size=n_samples, p=[0.9, 0.1]),
        'su_attempted': np.random.choice([0, 1], size=n_samples, p=[0.95, 0.05]),
        'num_root': np.random.poisson(lam=0.5, size=n_samples),
        'num_file_creations': np.random.poisson(lam=0.5, size=n_samples),
        'num_shells': np.random.choice([0, 1], size=n_samples, p=[0.95, 0.05]),
        'num_access_files': np.random.poisson(lam=1, size=n_samples),
        'num_outbound_cmds': np.zeros(n_samples, dtype=int),
        'is_host_login': np.zeros(n_samples, dtype=int),
        'is_guest_login': np.random.choice([0, 1], size=n_samples, p=[0.7, 0.3]),
        'count': np.random.randint(1, 100, size=n_samples),
        'srv_count': np.random.randint(1, 100, size=n_samples),
        'serror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'srv_serror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'rerror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'srv_rerror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'same_srv_rate': np.random.uniform(0.3, 0.8, size=n_samples),
        'diff_srv_rate': np.random.uniform(0.2, 0.7, size=n_samples),
        'srv_diff_host_rate': np.random.uniform(0, 0.5, size=n_samples),
        'dst_host_count': np.random.randint(1, 200, size=n_samples),
        'dst_host_srv_count': np.random.randint(1, 200, size=n_samples),
        'dst_host_same_srv_rate': np.random.uniform(0.3, 0.8, size=n_samples),
        'dst_host_diff_srv_rate': np.random.uniform(0.2, 0.7, size=n_samples),
        'dst_host_same_src_port_rate': np.random.uniform(0.2, 0.7, size=n_samples),
        'dst_host_srv_diff_host_rate': np.random.uniform(0, 0.5, size=n_samples),
        'dst_host_serror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'dst_host_srv_serror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'dst_host_rerror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'dst_host_srv_rerror_rate': np.random.uniform(0, 0.3, size=n_samples),
        'label': ['r2l'] * n_samples
    }
    return pd.DataFrame(data)

def generate_u2r_attack(n_samples):
    """Generate User to Root (U2R) attack patterns"""
    data = {
        'duration': np.random.exponential(scale=200, size=n_samples).astype(int),
        'protocol_type': np.random.choice(['tcp', 'udp'], size=n_samples, p=[0.9, 0.1]),
        'service': np.random.choice(['telnet', 'ssh', 'ftp', 'http'], 
                                   size=n_samples, p=[0.4, 0.3, 0.2, 0.1]),
        'flag': np.random.choice(['SF', 'S0', 'REJ'], size=n_samples, p=[0.7, 0.2, 0.1]),
        'src_bytes': np.random.lognormal(mean=8, sigma=2, size=n_samples).astype(int),
        'dst_bytes': np.random.lognormal(mean=7, sigma=2, size=n_samples).astype(int),
        'land': np.zeros(n_samples, dtype=int),
        'wrong_fragment': np.zeros(n_samples, dtype=int),
        'urgent': np.zeros(n_samples, dtype=int),
        'hot': np.random.poisson(lam=5, size=n_samples),
        'num_failed_logins': np.random.poisson(lam=1, size=n_samples),
        'logged_in': np.ones(n_samples, dtype=int),
        'num_compromised': np.random.poisson(lam=3, size=n_samples),
        'root_shell': np.random.choice([0, 1], size=n_samples, p=[0.5, 0.5]),
        'su_attempted': np.random.choice([0, 1, 2], size=n_samples, p=[0.5, 0.3, 0.2]),
        'num_root': np.random.poisson(lam=3, size=n_samples),
        'num_file_creations': np.random.poisson(lam=3, size=n_samples),
        'num_shells': np.random.choice([0, 1, 2], size=n_samples, p=[0.6, 0.3, 0.1]),
        'num_access_files': np.random.poisson(lam=3, size=n_samples),
        'num_outbound_cmds': np.zeros(n_samples, dtype=int),
        'is_host_login': np.zeros(n_samples, dtype=int),
        'is_guest_login': np.zeros(n_samples, dtype=int),
        'count': np.random.randint(1, 50, size=n_samples),
        'srv_count': np.random.randint(1, 50, size=n_samples),
        'serror_rate': np.random.uniform(0, 0.2, size=n_samples),
        'srv_serror_rate': np.random.uniform(0, 0.2, size=n_samples),
        'rerror_rate': np.random.uniform(0, 0.2, size=n_samples),
        'srv_rerror_rate': np.random.uniform(0, 0.2, size=n_samples),
        'same_srv_rate': np.random.uniform(0.5, 1.0, size=n_samples),
        'diff_srv_rate': np.random.uniform(0, 0.5, size=n_samples),
        'srv_diff_host_rate': np.random.uniform(0, 0.3, size=n_samples),
        'dst_host_count': np.random.randint(1, 100, size=n_samples),
        'dst_host_srv_count': np.random.randint(1, 100, size=n_samples),
        'dst_host_same_srv_rate': np.random.uniform(0.5, 1.0, size=n_samples),
        'dst_host_diff_srv_rate': np.random.uniform(0, 0.5, size=n_samples),
        'dst_host_same_src_port_rate': np.random.uniform(0.3, 0.8, size=n_samples),
        'dst_host_srv_diff_host_rate': np.random.uniform(0, 0.3, size=n_samples),
        'dst_host_serror_rate': np.random.uniform(0, 0.2, size=n_samples),
        'dst_host_srv_serror_rate': np.random.uniform(0, 0.2, size=n_samples),
        'dst_host_rerror_rate': np.random.uniform(0, 0.2, size=n_samples),
        'dst_host_srv_rerror_rate': np.random.uniform(0, 0.2, size=n_samples),
        'label': ['u2r'] * n_samples
    }
    return pd.DataFrame(data)

def create_datasets():
    """Create training and testing datasets with realistic distribution"""
    
    # Training dataset: 80,000 samples
    print("Generating training dataset...")
    train_normal = generate_normal_traffic(50000)
    train_dos = generate_dos_attack(15000)
    train_probe = generate_probe_attack(8000)
    train_r2l = generate_r2l_attack(5000)
    train_u2r = generate_u2r_attack(2000)
    
    # Combine all training data
    train_data = pd.concat([train_normal, train_dos, train_probe, train_r2l, train_u2r], 
                           ignore_index=True)
    
    # Shuffle the training data
    train_data = train_data.sample(frac=1, random_state=42).reset_index(drop=True)
    
    # Testing dataset: 20,000 samples
    print("Generating testing dataset...")
    test_normal = generate_normal_traffic(12500)
    test_dos = generate_dos_attack(3750)
    test_probe = generate_probe_attack(2000)
    test_r2l = generate_r2l_attack(1250)
    test_u2r = generate_u2r_attack(500)
    
    # Combine all testing data
    test_data = pd.concat([test_normal, test_dos, test_probe, test_r2l, test_u2r], 
                          ignore_index=True)
    
    # Shuffle the testing data
    test_data = test_data.sample(frac=1, random_state=42).reset_index(drop=True)
    
    return train_data, test_data

def main():
    """Main function to generate and save datasets"""
    print("=" * 60)
    print("IDS Dataset Generator")
    print("=" * 60)
    
    # Generate datasets
    train_data, test_data = create_datasets()
    
    # Save to CSV files
    print("\nSaving datasets to CSV files...")
    train_data.to_csv('ids_training_data.csv', index=False)
    test_data.to_csv('ids_testing_data.csv', index=False)
    
    # Display statistics
    print("\n" + "=" * 60)
    print("DATASET STATISTICS")
    print("=" * 60)
    
    print("\nTraining Dataset:")
    print(f"  Total samples: {len(train_data)}")
    print(f"  Shape: {train_data.shape}")
    print("\n  Class Distribution:")
    for label in attack_types:
        count = len(train_data[train_data['label'] == label])
        percentage = (count / len(train_data)) * 100
        print(f"    {label:10s}: {count:6d} ({percentage:5.2f}%)")
    
    print("\nTesting Dataset:")
    print(f"  Total samples: {len(test_data)}")
    print(f"  Shape: {test_data.shape}")
    print("\n  Class Distribution:")
    for label in attack_types:
        count = len(test_data[test_data['label'] == label])
        percentage = (count / len(test_data)) * 100
        print(f"    {label:10s}: {count:6d} ({percentage:5.2f}%)")
    
    print("\n" + "=" * 60)
    print("Dataset generation completed successfully!")
    print("Files created:")
    print("  - ids_training_data.csv")
    print("  - ids_testing_data.csv")
    print("=" * 60)
    
    # Display sample data
    print("\nSample from Training Dataset (first 5 rows):")
    print(train_data.head())
    
    print("\nFeature Information:")
    print(train_data.info())

if __name__ == "__main__":
    main()

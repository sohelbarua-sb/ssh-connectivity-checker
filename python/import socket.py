import socket

def read_ips(filename):
    with open(filename, 'r') as f:
        return [line.strip() for line in f if line.strip()]

def check_ssh_connectivity(src_ips, dst_ips, port=22, timeout=3):
    results = []
    for src_ip in src_ips:
        for dst_ip in dst_ips:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(timeout)
            try:
                s.bind((src_ip, 0))
                s.connect((dst_ip, port))
                results.append((src_ip, dst_ip, 'Success'))
            except Exception as e:
                results.append((src_ip, dst_ip, f'Failed: {e}'))
            finally:
                s.close()
    return results

if __name__ == "__main__":
    src_ips = read_ips('source_ips.txt')
    dst_ips = read_ips('destination_ips.txt')
    results = check_ssh_connectivity(src_ips, dst_ips)
    for src, dst, status in results:
        print(f"{src} -> {dst} : {status}")
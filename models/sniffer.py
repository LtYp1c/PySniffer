import scapy.all as scapy
from scapy.arch.windows import get_windows_if_list
import sys
import platform

def list_interfaces():
    """
    获取并列出所有网络接口
    """
    if platform.system() == "Windows":
        # Windows系统获取网络接口
        interfaces = get_windows_if_list()
        return [(iface['name'], iface['description']) for iface in interfaces if iface['name']]
    else:
        # Unix/Linux系统获取网络接口
        interfaces = scapy.get_if_list()
        return [(iface, iface) for iface in interfaces]

def capture_packets(interface, filter=None, count=10):
    """
    在指定接口上抓取数据包
    
    Args:
        interface (str): 网络接口名称
        filter (str): 抓包过滤条件，默认为None
        count (int): 抓取数据包数量，默认为10
    
    Returns:
        list: 抓取到的数据包列表
    """
    try:
        # 使用scapy抓取数据包
        packets = scapy.sniff(iface=interface, filter=filter, count=count)
        return packets
    except PermissionError:
        print("权限不足，请以管理员权限运行程序")
        return []
    except Exception as e:
        print(f"抓包过程中出现错误: {e}")
        return []

def analyze_packet(packet):
    """
    分析单个数据包，提取协议信息和字段值
    
    Args:
        packet: scapy数据包对象
    
    Returns:
        dict: 包含数据包分析结果的字典
    """
    analysis = {}
    
    # 基本信息
    analysis['summary'] = packet.summary()
    analysis['time'] = packet.time
    
    # 链路层信息
    if scapy.Ether in packet:
        ether = packet[scapy.Ether]
        analysis['ethernet'] = {
            'src': ether.src,
            'dst': ether.dst,
            'type': ether.type
        }
    
    # IP层信息
    if scapy.IP in packet:
        ip = packet[scapy.IP]
        analysis['ip'] = {
            'version': ip.version,
            'ihl': ip.ihl,
            'tos': ip.tos,
            'len': ip.len,
            'id': ip.id,
            'flags': ip.flags,
            'frag': ip.frag,
            'ttl': ip.ttl,
            'proto': ip.proto,
            'chksum': ip.chksum,
            'src': ip.src,
            'dst': ip.dst
        }
        
        # 根据协议类型进一步分析
        if ip.proto == 6:  # TCP协议
            if scapy.TCP in packet:
                tcp = packet[scapy.TCP]
                analysis['tcp'] = {
                    'sport': tcp.sport,
                    'dport': tcp.dport,
                    'seq': tcp.seq,
                    'ack': tcp.ack,
                    'dataofs': tcp.dataofs,
                    'reserved': tcp.reserved,
                    'flags': tcp.flags,
                    'window': tcp.window,
                    'chksum': tcp.chksum,
                    'urgptr': tcp.urgptr,
                    'options': tcp.options
                }
                # 提取TCP数据部分
                if scapy.Raw in packet:
                    raw = packet[scapy.Raw]
                    analysis['data'] = raw.load
        elif ip.proto == 17:  # UDP协议
            if scapy.UDP in packet:
                udp = packet[scapy.UDP]
                analysis['udp'] = {
                    'sport': udp.sport,
                    'dport': udp.dport,
                    'len': udp.len,
                    'chksum': udp.chksum
                }
                # 提取UDP数据部分
                if scapy.Raw in packet:
                    raw = packet[scapy.Raw]
                    analysis['data'] = raw.load
        elif ip.proto == 1:  # ICMP协议
            if scapy.ICMP in packet:
                icmp = packet[scapy.ICMP]
                analysis['icmp'] = {
                    'type': icmp.type,
                    'code': icmp.code,
                    'chksum': icmp.chksum,
                    'id': icmp.id,
                    'seq': icmp.seq
                }
                # 提取ICMP数据部分
                if scapy.Raw in packet:
                    raw = packet[scapy.Raw]
                    analysis['data'] = raw.load
    
    return analysis

def print_packet_analysis(analysis):
    """
    打印数据包分析结果
    
    Args:
        analysis (dict): analyze_packet函数返回的分析结果
    """
    print("=" * 50)
    print(f"数据包摘要: {analysis.get('summary', 'N/A')}")
    print("=" * 50)
    
    # 打印以太网信息
    if 'ethernet' in analysis:
        print("以太网帧信息:")
        ether = analysis['ethernet']
        print(f"  源MAC地址: {ether['src']}")
        print(f"  目的MAC地址: {ether['dst']}")
        print(f"  类型: {ether['type']}")
        print()
    
    # 打印IP信息
    if 'ip' in analysis:
        print("IP数据包信息:")
        ip = analysis['ip']
        print(f"  版本: {ip['version']}")
        print(f"  首部长度: {ip['ihl']}")
        print(f"  服务类型: {ip['tos']}")
        print(f"  总长度: {ip['len']}")
        print(f"  标识: {ip['id']}")
        print(f"  标志: {ip['flags']}")
        print(f"  片偏移: {ip['frag']}")
        print(f"  生存时间: {ip['ttl']}")
        protocol_name = {1: 'ICMP', 6: 'TCP', 17: 'UDP'}.get(ip['proto'], f'未知({ip["proto"]})')
        print(f"  协议: {protocol_name} ({ip['proto']})")
        print(f"  首部校验和: {ip['chksum']}")
        print(f"  源IP地址: {ip['src']}")
        print(f"  目的IP地址: {ip['dst']}")
        print()
        
        # 打印TCP信息
        if 'tcp' in analysis:
            print("TCP数据包信息:")
            tcp = analysis['tcp']
            print(f"  源端口: {tcp['sport']}")
            print(f"  目的端口: {tcp['dport']}")
            print(f"  序号: {tcp['seq']}")
            print(f"  确认号: {tcp['ack']}")
            print(f"  数据偏移: {tcp['dataofs']}")
            print(f"  保留位: {tcp['reserved']}")
            print(f"  标志位: {tcp['flags']}")
            flag_desc = []
            flags = int(tcp['flags'])
            if flags & 0x01: flag_desc.append("FIN")
            if flags & 0x02: flag_desc.append("SYN")
            if flags & 0x04: flag_desc.append("RST")
            if flags & 0x08: flag_desc.append("PSH")
            if flags & 0x10: flag_desc.append("ACK")
            if flags & 0x20: flag_desc.append("URG")
            if flags & 0x40: flag_desc.append("ECE")
            if flags & 0x80: flag_desc.append("CWR")
            print(f"  标志位描述: {', '.join(flag_desc) if flag_desc else '无'}")
            print(f"  窗口大小: {tcp['window']}")
            print(f"  校验和: {tcp['chksum']}")
            print(f"  紧急指针: {tcp['urgptr']}")
            print(f"  选项: {tcp['options']}")
            print()
            
        # 打印UDP信息
        elif 'udp' in analysis:
            print("UDP数据包信息:")
            udp = analysis['udp']
            print(f"  源端口: {udp['sport']}")
            print(f"  目的端口: {udp['dport']}")
            print(f"  长度: {udp['len']}")
            print(f"  校验和: {udp['chksum']}")
            print()
            
        # 打印ICMP信息
        elif 'icmp' in analysis:
            print("ICMP数据包信息:")
            icmp = analysis['icmp']
            type_desc = {
                0: "Echo Reply",
                3: "Destination Unreachable",
                5: "Redirect",
                8: "Echo Request"
            }.get(icmp['type'], "Other")
            print(f"  类型: {icmp['type']} ({type_desc})")
            print(f"  代码: {icmp['code']}")
            print(f"  校验和: {icmp['chksum']}")
            print(f"  标识: {icmp['id']}")
            print(f"  序号: {icmp['seq']}")
            print()
    
    # 打印数据部分
    if 'data' in analysis:
        print("数据部分:")
        data = analysis['data']
        # 尝试以ASCII格式显示数据
        try:
            # 过滤掉不可打印字符，显示可读部分
            printable_data = ''.join([chr(b) if 32 <= b <= 126 else '.' for b in data])
            print(f"  ASCII内容: {printable_data}")
        except:
            pass
            
        # 以十六进制格式显示数据
        print("  十六进制内容:")
        # 将数据分块显示，每行16字节
        for i in range(0, len(data), 16):
            chunk = data[i:i+16]
            # 显示十六进制
            hex_part = ' '.join(f'{b:02x}' for b in chunk)
            # 显示ASCII
            ascii_part = ''.join([chr(b) if 32 <= b <= 126 else '.' for b in chunk])
            print(f"    {hex_part:<48}  {ascii_part}")
        print()

def main():
    """
    主函数，演示如何使用数据包抓取和分析功能
    """
    print("网络数据包抓取与分析程序")
    print("支持的网络接口:")
    
    # 列出所有网络接口
    interfaces = list_interfaces()
    for i, (name, description) in enumerate(interfaces):
        print(f"{i+1}. {name} ({description})")
    
    if not interfaces:
        print("未找到可用的网络接口")
        return
    
    # 选择第一个接口进行抓包演示
    selected_interface = interfaces[2][0]
    print(f"\n使用接口 '{selected_interface}' 进行抓包演示...")
    
    # 抓取数据包
    packets = capture_packets(selected_interface, filter="icmp", count=3)
    
    if not packets:
        print("未抓取到数据包")
        return
    
    # 分析并打印每个数据包
    for i, packet in enumerate(packets):
        print(f"\n--- 数据包 {i+1} ---")
        analysis = analyze_packet(packet)
        print_packet_analysis(analysis)

if __name__ == "__main__":
    main()
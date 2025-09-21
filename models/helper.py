import re
import scapy.all as scapy

# 从字符串中提取花括号内的内容
def extract_guid(text):
    """
    从输入的字符串中提取花括号内的内容
    """
    pattern = r'\{([^}]+)\}'
    match = re.search(pattern, text)
    if match:
        return match.group(1)
    return text  # 如果没有花括号，直接返回原字符串

def format_hexdump(data):
    """
    格式化数据为十六进制转储格式
    
    Args:
        data (bytes): 要格式化的字节数据
    
    Returns:
        str: 格式化后的十六进制转储字符串
    """
    if not data:
        return ""
    
    result = ""
    for i in range(0, len(data), 16):
        chunk = data[i:i+16]
        # 显示偏移量
        result += f"{i:04x}  "
        # 显示十六进制
        hex_part = ' '.join(f'{b:02x}' for b in chunk)
        # 补齐空格以对齐ASCII部分
        hex_part = hex_part.ljust(48)
        # 显示ASCII
        ascii_part = ''.join([chr(b) if 32 <= b <= 126 else '.' for b in chunk])
        result += f"{hex_part}  {ascii_part}\n"
    
    return result

def get_packet_protocol_info(packet):
    """
    获取数据包各层协议的详细信息
    
    Args:
        packet: scapy数据包对象
    
    Returns:
        dict: 包含各层协议详细信息的字典
    """
    protocols = {}
    
    # Ethernet层信息
    if scapy.Ether in packet:
        ether = packet[scapy.Ether]
        protocols['Ethernet'] = {
            '源MAC地址': ether.src,
            '目标MAC地址': ether.dst,
            '类型': ether.type
        }
    
    # IP层信息
    if scapy.IP in packet:
        ip = packet[scapy.IP]
        protocols['IP'] = {
            '版本': ip.version,
            '首部长度': ip.ihl,
            '服务类型': ip.tos,
            '总长度': ip.len,
            '标识': ip.id,
            '标志': str(ip.flags),
            '片偏移': ip.frag,
            '生存时间': ip.ttl,
            '协议': ip.proto,
            '首部校验和': ip.chksum,
            '源IP地址': ip.src,
            '目标IP地址': ip.dst
        }
        
        # 根据协议类型进一步分析
        if ip.proto == 6 and scapy.TCP in packet:  # TCP协议
            tcp = packet[scapy.TCP]
            flags = int(tcp.flags)
            flag_desc = []
            if flags & 0x01: flag_desc.append("FIN")
            if flags & 0x02: flag_desc.append("SYN")
            if flags & 0x04: flag_desc.append("RST")
            if flags & 0x08: flag_desc.append("PSH")
            if flags & 0x10: flag_desc.append("ACK")
            if flags & 0x20: flag_desc.append("URG")
            if flags & 0x40: flag_desc.append("ECE")
            if flags & 0x80: flag_desc.append("CWR")
            
            protocols['TCP'] = {
                '源端口': tcp.sport,
                '目标端口': tcp.dport,
                '序号': tcp.seq,
                '确认号': tcp.ack,
                '数据偏移': tcp.dataofs,
                '保留位': tcp.reserved,
                '标志位': str(tcp.flags),
                '标志位描述': ', '.join(flag_desc) if flag_desc else '无',
                '窗口大小': tcp.window,
                '校验和': tcp.chksum,
                '紧急指针': tcp.urgptr,
                '选项': tcp.options
            }
            
        elif ip.proto == 17 and scapy.UDP in packet:  # UDP协议
            udp = packet[scapy.UDP]
            protocols['UDP'] = {
                '源端口': udp.sport,
                '目标端口': udp.dport,
                '长度': udp.len,
                '校验和': udp.chksum
            }
            
        elif ip.proto == 1 and scapy.ICMP in packet:  # ICMP协议
            icmp = packet[scapy.ICMP]
            type_desc = {
                0: "Echo Reply (回显应答)",
                3: "Destination Unreachable (目标不可达)",
                5: "Redirect (重定向)",
                8: "Echo Request (回显请求)"
            }.get(icmp.type, "Other")
            
            protocols['ICMP'] = {
                '类型': f"{icmp.type} ({type_desc})",
                '代码': icmp.code,
                '校验和': icmp.chksum,
                '标识': icmp.id,
                '序号': icmp.seq
            }
    
    # 数据部分
    if scapy.Raw in packet:
        raw = packet[scapy.Raw]
        protocols['Raw Data'] = {
            '长度': len(raw.load),
            '十六进制转储': format_hexdump(raw.load)
        }
    
    return protocols
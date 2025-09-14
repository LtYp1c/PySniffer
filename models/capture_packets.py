import scapy.all as scapy
import threading

def capture_packets(interface, filter, stop_event=None):
    """
    在指定接口上抓取数据包
    
    Args:
        interface (str): 网络接口名称
        filter (str): 抓包过滤条件，默认为None
        stop_event (threading.Event): 停止事件，用于通知停止抓包

    Returns:
        list: 抓取到的数据包列表
    """
    try:
        # 使用scapy抓取数据包
        print(f"开始抓包{interface}&&{filter}")
        
        # 定义停止过滤器函数
        def stop_filter(packet):
            if stop_event:
                return stop_event.is_set()
            return False
            
        # 使用scapy抓取数据包
        packets = scapy.sniff(iface=interface, filter=filter, stop_filter=stop_filter, prn = lambda x: print(x.summary()))
        return packets
    except PermissionError:
        print("权限不足，请以管理员权限运行程序")
        return []
    except Exception as e:
        print(f"抓包过程中出现错误: {e}")
        return []
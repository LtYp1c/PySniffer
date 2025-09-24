import scapy.all as scapy
from PySide6.QtCore import QObject, Signal
import threading
import queue

class PacketCaptureWorker(QObject):
    capture_finished = Signal()
    
    def __init__(self):
        super().__init__()
        self.interface = None
        self.filter = None
        self.stop_event = None
        self.packet_queue = None
        self.packet_buffer = []
        self.buffer_size = 5  # 缓冲区大小
        self.lock = threading.Lock()  # 添加锁属性
    
    def configure(self, interface, filter_str, stop_event, packet_queue):
        """
        配置抓包参数
        """
        self.interface = interface
        self.filter = filter_str if filter_str else None
        self.stop_event = stop_event
        self.packet_queue = packet_queue

    def capture_packets(self):
        """
        在指定接口上抓取数据包
        """
        try:
            filter_str = self.filter
            print(f"capture on:{self.interface} filter:{filter_str}")
            
            # 定义处理每个捕获到的数据包的函数
            def packet_handler(packet):
                if self.stop_event and self.stop_event.is_set():
                    print("收到停止信号，准备停止抓包")
                    return True
                # 添加到缓冲区
                with self.lock:
                    self.packet_buffer.append(packet)
                    for buffered_packet in self.packet_buffer:
                        try:
                            # 将数据包放入队列，如果队列满了就丢弃最旧的数据包
                            self.packet_queue.put_nowait(buffered_packet)
                        except queue.Full:
                            try:
                                # 队列满了，移除最旧的项目并添加新的
                                self.packet_queue.get_nowait()
                                self.packet_queue.put_nowait(buffered_packet)
                            except (queue.Empty, queue.Full):
                                print("队列忽略数据包")
                                pass
                        
                    self.packet_buffer.clear()
            # 抓包函数
            while not (self.stop_event and self.stop_event.is_set()):
                scapy.sniff(
                    iface=self.interface,
                    filter=self.filter, 
                    timeout = 0.5,
                    stop_filter=lambda x: self.stop_event.is_set() if self.stop_event else False,
                    prn = packet_handler
                )    
        except PermissionError:
            print("权限不足，请以管理员权限运行程序")
        except Exception as e:
            print(f"抓包过程中出现错误: {e}")
        finally:
            print("抓包完成，发送完成信号")
            self.capture_finished.emit()
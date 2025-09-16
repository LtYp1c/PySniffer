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
        self.buffer_size = 5  # 减小缓冲区大小，提高实时性
        self.lock = threading.Lock()  # 添加锁属性
        self.max_buffer_size = 50  # 减小最大缓冲区大小
    
    def configure(self, interface, filter_str, stop_event, packet_queue):
        """
        配置抓包参数

        参数:
        interface (str): 指定要监听的网络接口
        filter_str (str): 抓包过滤规则（BPF语法格式），若为空字符串则不使用过滤规则
        stop_event (threading.Event): 停止抓包的事件信号
        packet_queue (queue.Queue): 用于传递捕获到的数据包的队列
        """
        self.interface = interface
        self.filter = filter_str if filter_str else None  # 如果过滤器为空字符串，则设为None
        self.stop_event = stop_event
        self.packet_queue = packet_queue

    def capture_packets(self):
        """
        在指定接口上抓取数据包
        """
        try:
            filter_str = self.filter if self.filter else ""
            print(f"开始抓包{self.interface}&&{filter_str}")
            
            # 定义处理每个捕获到的数据包的函数
            def packet_handler(packet):
                # 检查是否需要停止
                if self.stop_event and self.stop_event.is_set():
                    print("收到停止信号，准备停止抓包")
                    return True  # 返回True以停止抓包
                
                # 添加到缓冲区
                with self.lock:
                    self.packet_buffer.append(packet)
                    
                    # 如果缓冲区满了，将数据包放入队列
                    if len(self.packet_buffer) >= self.buffer_size:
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
                                    # 如果还是失败就忽略这个数据包
                                    pass
                        
                        self.packet_buffer.clear()
                    
                    # 防止缓冲区过大
                    if len(self.packet_buffer) > self.max_buffer_size:
                        # 如果缓冲区过大，只保留最新的数据包
                        self.packet_buffer = self.packet_buffer[-self.max_buffer_size:]
                
                return False  # 返回False继续抓包
                
            # 使用scapy抓取数据包
            # 只有当filter不为None且不为空时才使用filter参数
            if self.filter:
                scapy.sniff(iface=self.interface, filter=self.filter, 
                           stop_filter=lambda x: self.stop_event.is_set() if self.stop_event else False,
                           prn=packet_handler)
            else:
                scapy.sniff(iface=self.interface, 
                           stop_filter=lambda x: self.stop_event.is_set() if self.stop_event else False,
                           prn=packet_handler)
            
            # 发送剩余的数据包
            with self.lock:
                if self.packet_buffer:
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
                                # 如果还是失败就忽略这个数据包
                                pass
                    
                    self.packet_buffer.clear()
                    
        except PermissionError:
            print("权限不足，请以管理员权限运行程序")
        except Exception as e:
            print(f"抓包过程中出现错误: {e}")
        finally:
            print("抓包完成，发送完成信号")
            self.capture_finished.emit()
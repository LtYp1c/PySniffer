from PySide6.QtCore import QThread
from models.capture_packets import PacketCaptureWorker
import threading

class PacketCaptureThreadManager:
    def __init__(self):
        self._thread = None
        self._worker = None
        self._internal_stop_event = None

    def start_capture_thread(self, interface, capture_filter, packet_queue):
        """
        启动抓包线程
        """
        # 创建停止事件
        self._internal_stop_event = threading.Event()

        # 创建线程和工作对象
        self._thread = QThread()
        self._worker = PacketCaptureWorker()
        self._worker.configure(interface, capture_filter, self._internal_stop_event, packet_queue)

        # 将工作对象移动到线程
        self._worker.moveToThread(self._thread)

        # 连接信号和槽
        self._thread.started.connect(self._worker.capture_packets)
        self._worker.capture_finished.connect(self._thread.quit)
        self._worker.capture_finished.connect(self._worker.deleteLater)
        self._thread.finished.connect(self._thread.deleteLater)

        # if on_thread_finished:
        #     print("连接线程完成信号...")
        #     self._thread.finished.connect(on_thread_finished)

        # 启动线程
        self._thread.start()

    def stop_capture_thread(self):
        """
        停止抓包线程
        """
        try:
            if self._thread and self._thread.isRunning():
                print("发送停止抓包线程信号...")
                # 设置停止事件
                if self._internal_stop_event:
                    print("已设置事件")
                    self._internal_stop_event.set()
                
                self._thread.quit()
                self._thread.wait()
            else:
                print("没有运行中的抓包线程")
        except RuntimeError:
            print("RuntimeError")
        finally:
            self._thread = None
            self._worker = None
            self._internal_stop_event = None
        return True
        
    # 属性方法 管理线程停止事件
    @property
    def _stop_event(self):
        return self._internal_stop_event

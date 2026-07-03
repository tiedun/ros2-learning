import rclpy
from rclpy.node import Node
import requests
from std_msgs.msg import String
from queue import Queue
import threading

class NovelPubNode (Node):
    def __init__(self, node_name, url):
        super().__init__(node_name)
        self.url = url
        self.novels_queue_ = Queue()
        self.novel_publisher_ = self.create_publisher(String, "novel", 10)
        self.timer_ = self.create_timer(0.1, self.timer_callback)
        self.stop_event = threading.Event()
        
        self.last_modified = None
        self.last_text = None

        self.download_thread = threading.Thread(
            target = self.down_loop,
            daemon = True
        )
        self.download_thread.start()

    def down_loop(self):
        while not self.stop_event.is_set():
            self.download_novel(self.url)

            self.stop_event.wait(1)
            
    def download_novel(self, url):
        headers = {}

        if self.last_modified:
            headers['If-Modified-Since'] = self.last_modified

        response = requests.get(url, headers=headers)
        if response.status_code == 304:
            self.get_logger().info("code 304 文件没有变化")
            return
        
        response.encoding = 'utf-8'
        novel_text = response.text
        if novel_text == self.last_text:
            self.get_logger().info("比对文件内容 文件没有变化")
            return 
        update_text = novel_text[len(self.last_text):] if self.last_text else novel_text
        self.last_text = novel_text
        self.last_modified = response.headers.get(
            'Last-Modified'
        )
        
        self.get_logger().info(f"下载完成：{url}")
        for line in update_text.splitlines():
            self.novels_queue_.put(line)
    
    def timer_callback(self):
        if self.novels_queue_.qsize() > 0:
            msg = String()
            msg.data = self.novels_queue_.get()
            self.novel_publisher_.publish(msg)
            self.get_logger().info(f"发布了一行小说: {msg.data}")

    def destroy_node(self):
        self.stop_event.set()

        super().destroy_node()
    
def main():
    rclpy.init()
    node = NovelPubNode('novel_pub', 'http://localhost:8000/tmp1.txt')
    rclpy.spin(node)
    rclpy.shutdown()
